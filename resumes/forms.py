from django import forms
from .models import UserResume


class ResumeForm(forms.ModelForm):
    date_of_birth = forms.DateField(
        required=False,
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'})
    )

    class Meta:
        model = UserResume
        fields = [
            'name', 'email', 'phone', 'address', 'date_of_birth', 'photo',
            'degree', 'college', 'graduation_year',
            'technical_skills', 'soft_skills',
            'job_title', 'company_name', 'work_description',
            'project_name', 'project_description',
            'certifications', 'languages', 'hobbies',
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Full Name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@email.com'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+91 XXXXX XXXXX'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'City, State, Country'}),
            'photo': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'degree': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'B.Tech in Computer Science'}),
            'college': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'University / College Name'}),
            'graduation_year': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '2024'}),
            'technical_skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 3,
                                                       'placeholder': 'Python, Django, React, SQL, Git...'}),
            'soft_skills': forms.Textarea(attrs={'class': 'form-control', 'rows': 2,
                                                  'placeholder': 'Communication, Leadership, Problem Solving...'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Software Engineer'}),
            'company_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ABC Technologies Pvt Ltd'}),
            'work_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4,
                                                       'placeholder': 'Describe your work responsibilities and achievements...'}),
            'project_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'E-Commerce Web App'}),
            'project_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4,
                                                          'placeholder': 'Describe your project, technologies used, impact...'}),
            'certifications': forms.Textarea(attrs={'class': 'form-control', 'rows': 2,
                                                     'placeholder': 'AWS Certified Developer, Google Cloud Associate...'}),
            'languages': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'English, Hindi, Marathi'}),
            'hobbies': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Reading, Coding, Photography...'}),
        }

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo:
            if photo.size > 5 * 1024 * 1024:  # 5MB
                raise forms.ValidationError("Photo size must be less than 5 MB.")
            valid_types = ['image/jpeg', 'image/png', 'image/jpg', 'image/webp']
            if photo.content_type not in valid_types:
                raise forms.ValidationError("Only JPG, PNG, or WebP images are allowed.")
        return photo
