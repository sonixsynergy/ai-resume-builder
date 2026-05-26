from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.http import JsonResponse

from resumes.models import UserResume
from .models import Payment
from .forms import PaymentForm
from django.conf import settings


def payment_page(request, resume_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    price = resume.get_template_price()
    upi_id = settings.UPI_ID
    upi_name = settings.UPI_NAME

    # Check if payment already submitted
    existing_payment = Payment.objects.filter(resume=resume).first()

    if request.method == 'POST':
        if existing_payment:
            messages.info(request, 'Payment already submitted. Please wait for admin approval.')
            return redirect('payment_status', resume_id=resume_id)

        form = PaymentForm(request.POST, request.FILES)
        if form.is_valid():
            payment = form.save(commit=False)
            payment.resume = resume
            payment.amount = price
            payment.save()
            messages.success(request, '✅ Payment screenshot uploaded! Admin will verify and approve within 24 hours.')
            return redirect('payment_status', resume_id=resume_id)
        else:
            messages.error(request, 'Please fix the errors and try again.')
    else:
        form = PaymentForm()

    return render(request, 'payments/payment_page.html', {
        'resume': resume,
        'form': form,
        'price': price,
        'upi_id': upi_id,
        'upi_name': upi_name,
        'existing_payment': existing_payment,
    })


def payment_status(request, resume_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    payment = Payment.objects.filter(resume=resume).first()
    return render(request, 'payments/payment_status.html', {
        'resume': resume,
        'payment': payment,
    })


# ---------- Admin: Payment Management ----------
@staff_member_required
def admin_payments(request):
    payments = Payment.objects.select_related('resume').all()
    return render(request, 'payments/admin_payments.html', {'payments': payments})


@staff_member_required
def approve_payment(request, payment_id):
    payment = get_object_or_404(Payment, id=payment_id)
    if request.method == 'POST':
        action = request.POST.get('action')
        notes = request.POST.get('notes', '')
        payment.admin_notes = notes
        if action == 'approve':
            payment.payment_status = 'approved'
            messages.success(request, f'Payment for {payment.resume.name} approved!')
        elif action == 'reject':
            payment.payment_status = 'rejected'
            messages.warning(request, f'Payment for {payment.resume.name} rejected.')
        payment.save()
    return redirect('admin_payments')
