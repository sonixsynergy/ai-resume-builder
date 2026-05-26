from django.contrib import admin
from .models import UserResume


@admin.register(UserResume)
class UserResumeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'selected_template', 'created_at', 'payment_status_display')
    list_filter = ('selected_template', 'created_at')
    search_fields = ('name', 'email', 'phone')
    readonly_fields = ('ai_generated_data', 'created_at', 'updated_at')
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'email', 'phone', 'address', 'date_of_birth', 'photo')
        }),
        ('Education', {
            'fields': ('degree', 'college', 'graduation_year')
        }),
        ('Skills', {
            'fields': ('technical_skills', 'soft_skills')
        }),
        ('Experience', {
            'fields': ('job_title', 'company_name', 'work_description')
        }),
        ('Projects', {
            'fields': ('project_name', 'project_description')
        }),
        ('Additional', {
            'fields': ('certifications', 'languages', 'hobbies')
        }),
        ('AI & Template', {
            'fields': ('ai_generated_data', 'selected_template')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def payment_status_display(self, obj):
        try:
            status = obj.payment.payment_status
            colors = {'approved': 'green', 'pending': 'orange', 'rejected': 'red'}
            color = colors.get(status, 'gray')
            return f'<span style="color:{color}; font-weight:bold;">{status.upper()}</span>'
        except Exception:
            return '<span style="color:gray;">No Payment</span>'
    payment_status_display.short_description = 'Payment Status'
    payment_status_display.allow_tags = True
