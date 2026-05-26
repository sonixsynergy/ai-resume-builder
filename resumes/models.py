from django.db import models


TEMPLATE_CHOICES = [
    # Without photo - ₹50
    ('minimal', 'Minimal'),
    ('corporate', 'Corporate'),
    ('developer', 'Developer Style'),
    ('classic', 'Classic Professional'),
    ('modern', 'Modern Clean'),
    # With photo - ₹100
    ('creative_sidebar', 'Creative Sidebar'),
    ('executive', 'Executive Pro'),
    ('bold', 'Bold Creative'),
    ('timeline', 'Timeline'),
    ('elegant', 'Elegant'),
]

TEMPLATE_PRICES = {
    'minimal': 50, 'corporate': 50, 'developer': 50, 'classic': 50, 'modern': 50,
    'creative_sidebar': 100, 'executive': 100, 'bold': 100, 'timeline': 100, 'elegant': 100,
}

PHOTO_TEMPLATES = ['creative_sidebar', 'executive', 'bold', 'timeline', 'elegant']


class UserResume(models.Model):
    # Personal Info
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField(blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    photo = models.ImageField(upload_to='photos/', null=True, blank=True)

    # Education
    degree = models.CharField(max_length=200, blank=True)
    college = models.CharField(max_length=200, blank=True)
    graduation_year = models.CharField(max_length=10, blank=True)

    # Skills
    technical_skills = models.TextField(blank=True, help_text='Comma-separated')
    soft_skills = models.TextField(blank=True, help_text='Comma-separated')

    # Experience
    job_title = models.CharField(max_length=200, blank=True)
    company_name = models.CharField(max_length=200, blank=True)
    work_description = models.TextField(blank=True)

    # Projects
    project_name = models.CharField(max_length=200, blank=True)
    project_description = models.TextField(blank=True)

    # Additional
    certifications = models.TextField(blank=True)
    languages = models.TextField(blank=True)
    hobbies = models.TextField(blank=True)

    # AI Generated
    ai_generated_data = models.JSONField(null=True, blank=True)

    # Template Selection
    selected_template = models.CharField(max_length=50, choices=TEMPLATE_CHOICES, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def get_template_price(self):
        return TEMPLATE_PRICES.get(self.selected_template, 50)

    def has_photo_template(self):
        return self.selected_template in PHOTO_TEMPLATES

    def is_paid(self):
        try:
            return self.payment.payment_status == 'approved'
        except Exception:
            return False

    def __str__(self):
        return f"{self.name} - {self.email}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'User Resume'
        verbose_name_plural = 'User Resumes'
