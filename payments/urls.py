from django.urls import path
from . import views

urlpatterns = [
    path('pay/<int:resume_id>/', views.payment_page, name='payment_page'),
    path('status/<int:resume_id>/', views.payment_status, name='payment_status'),
    path('admin-panel/', views.admin_payments, name='admin_payments'),
    path('admin-panel/action/<int:payment_id>/', views.approve_payment, name='approve_payment'),
]
