from django.contrib import admin
from django.utils.html import format_html
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('resume_name', 'amount', 'payment_status', 'screenshot_preview', 'created_at', 'actions_display')
    list_filter = ('payment_status', 'created_at')
    search_fields = ('resume__name', 'resume__email', 'upi_transaction_id')
    readonly_fields = ('created_at', 'updated_at', 'screenshot_preview_large')
    list_editable = ('payment_status',)
    actions = ['approve_selected', 'reject_selected']

    def resume_name(self, obj):
        return obj.resume.name
    resume_name.short_description = 'Applicant'

    def screenshot_preview(self, obj):
        if obj.payment_screenshot:
            return format_html(
                '<a href="{}" target="_blank"><img src="{}" style="height:50px; border-radius:4px;"/></a>',
                obj.payment_screenshot.url,
                obj.payment_screenshot.url
            )
        return '—'
    screenshot_preview.short_description = 'Screenshot'

    def screenshot_preview_large(self, obj):
        if obj.payment_screenshot:
            return format_html(
                '<a href="{}" target="_blank"><img src="{}" style="max-width:400px; border-radius:8px;"/></a>',
                obj.payment_screenshot.url,
                obj.payment_screenshot.url
            )
        return '—'
    screenshot_preview_large.short_description = 'Payment Screenshot'

    def actions_display(self, obj):
        return format_html(
            '<a href="/payments/admin-panel/action/{}/" style="color:blue;">Manage</a>', obj.id
        )
    actions_display.short_description = 'Actions'

    def approve_selected(self, request, queryset):
        queryset.update(payment_status='approved')
        self.message_user(request, f'{queryset.count()} payments approved.')
    approve_selected.short_description = 'Approve selected payments'

    def reject_selected(self, request, queryset):
        queryset.update(payment_status='rejected')
        self.message_user(request, f'{queryset.count()} payments rejected.')
    reject_selected.short_description = 'Reject selected payments'

    fieldsets = (
        ('Payment Info', {
            'fields': ('resume', 'amount', 'upi_transaction_id', 'payment_status', 'admin_notes')
        }),
        ('Screenshot', {
            'fields': ('payment_screenshot', 'screenshot_preview_large')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
