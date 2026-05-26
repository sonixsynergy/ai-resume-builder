from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponse, Http404
from django.template.loader import render_to_string
from django.conf import settings
import json

from .models import UserResume, TEMPLATE_CHOICES, TEMPLATE_PRICES, PHOTO_TEMPLATES
from .forms import ResumeForm
from .ai_utils import generate_resume_with_ai, generate_cover_letter


# ---------- Landing Page ----------
def home(request):
    templates_preview = [
        {'id': 'minimal', 'name': 'Minimal', 'price': 50, 'has_photo': False, 'category': 'Clean & Simple'},
        {'id': 'corporate', 'name': 'Corporate', 'price': 50, 'has_photo': False, 'category': 'Professional'},
        {'id': 'developer', 'name': 'Developer Style', 'price': 50, 'has_photo': False, 'category': 'Tech'},
        {'id': 'classic', 'name': 'Classic Professional', 'price': 50, 'has_photo': False, 'category': 'Traditional'},
        {'id': 'modern', 'name': 'Modern Clean', 'price': 50, 'has_photo': False, 'category': 'Contemporary'},
        {'id': 'creative_sidebar', 'name': 'Creative Sidebar', 'price': 100, 'has_photo': True, 'category': 'Creative'},
        {'id': 'executive', 'name': 'Executive Pro', 'price': 100, 'has_photo': True, 'category': 'Executive'},
        {'id': 'bold', 'name': 'Bold Creative', 'price': 100, 'has_photo': True, 'category': 'Bold'},
        {'id': 'timeline', 'name': 'Timeline', 'price': 100, 'has_photo': True, 'category': 'Dynamic'},
        {'id': 'elegant', 'name': 'Elegant', 'price': 100, 'has_photo': True, 'category': 'Luxury'},
    ]
    return render(request, 'home.html', {'templates_preview': templates_preview[:4]})


# ---------- Resume Form ----------
def resume_form(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            resume = form.save()
            # Generate AI resume
            resume_data = {
                'name': resume.name,
                'email': resume.email,
                'phone': resume.phone,
                'address': resume.address,
                'date_of_birth': str(resume.date_of_birth) if resume.date_of_birth else '',
                'degree': resume.degree,
                'college': resume.college,
                'graduation_year': resume.graduation_year,
                'technical_skills': resume.technical_skills,
                'soft_skills': resume.soft_skills,
                'job_title': resume.job_title,
                'company_name': resume.company_name,
                'work_description': resume.work_description,
                'project_name': resume.project_name,
                'project_description': resume.project_description,
                'certifications': resume.certifications,
                'languages': resume.languages,
                'hobbies': resume.hobbies,
            }
            ai_data = generate_resume_with_ai(resume_data)
            resume.ai_generated_data = ai_data
            resume.save()
            messages.success(request, 'Resume generated successfully! Now select a template.')
            return redirect('template_selection', resume_id=resume.id)
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = ResumeForm()
    return render(request, 'resumes/resume_form.html', {'form': form})


# ---------- Template Selection ----------
def template_selection(request, resume_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    templates = [
        {'id': 'minimal', 'name': 'Minimal', 'price': 50, 'has_photo': False,
         'category': 'Clean & Simple', 'desc': 'A clean, distraction-free layout perfect for any industry.'},
        {'id': 'corporate', 'name': 'Corporate', 'price': 50, 'has_photo': False,
         'category': 'Professional', 'desc': 'Bold and structured for business professionals.'},
        {'id': 'developer', 'name': 'Developer Style', 'price': 50, 'has_photo': False,
         'category': 'Tech', 'desc': 'Designed for software engineers with a tech-focused layout.'},
        {'id': 'classic', 'name': 'Classic Professional', 'price': 50, 'has_photo': False,
         'category': 'Traditional', 'desc': 'Timeless traditional layout trusted by recruiters.'},
        {'id': 'modern', 'name': 'Modern Clean', 'price': 50, 'has_photo': False,
         'category': 'Contemporary', 'desc': 'Fresh modern design with elegant typography.'},
        {'id': 'creative_sidebar', 'name': 'Creative Sidebar', 'price': 100, 'has_photo': True,
         'category': 'Creative', 'desc': 'Eye-catching sidebar design with profile photo.'},
        {'id': 'executive', 'name': 'Executive Pro', 'price': 100, 'has_photo': True,
         'category': 'Executive', 'desc': 'Premium executive-grade resume for senior professionals.'},
        {'id': 'bold', 'name': 'Bold Creative', 'price': 100, 'has_photo': True,
         'category': 'Bold', 'desc': 'Stand out with bold colors and modern accents.'},
        {'id': 'timeline', 'name': 'Timeline', 'price': 100, 'has_photo': True,
         'category': 'Dynamic', 'desc': 'Visual timeline layout highlighting your career journey.'},
        {'id': 'elegant', 'name': 'Elegant', 'price': 100, 'has_photo': True,
         'category': 'Luxury', 'desc': 'Sophisticated, gold-accented luxury resume design.'},
    ]
    return render(request, 'resumes/template_selection.html', {
        'resume': resume,
        'templates': templates
    })


def select_template(request, resume_id, template_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    valid_ids = [t[0] for t in TEMPLATE_CHOICES]
    if template_id not in valid_ids:
        raise Http404("Template not found")
    resume.selected_template = template_id
    resume.save()
    return redirect('resume_preview', resume_id=resume_id)


# ---------- Resume Preview (with fake/blurred data) ----------
FAKE_RESUME_DATA = {
    'name': 'Rahul Sharma',
    'email': 'rahul.sharma@email.com',
    'phone': '+91 98765 43210',
    'address': 'Mumbai, Maharashtra, India',
    'photo_url': None,
    'professional_summary': 'Dynamic Software Engineer with 3+ years of experience in full-stack development. Proven track record in building scalable web applications using Python and React. Strong problem-solver with excellent communication skills seeking to drive innovation.',
    'technical_skills': ['Python', 'Django', 'React.js', 'SQL', 'Git', 'Docker', 'AWS', 'REST APIs'],
    'soft_skills': ['Leadership', 'Communication', 'Problem Solving', 'Team Collaboration'],
    'job_title': 'Software Engineer',
    'experience': [{
        'title': 'Software Engineer',
        'company': 'Tech Solutions Pvt Ltd',
        'duration': 'June 2021 – Present',
        'bullets': [
            'Developed and maintained 5+ RESTful APIs serving 10,000+ daily users',
            'Reduced application load time by 40% through query optimization',
            'Led a team of 3 developers to deliver project 2 weeks ahead of schedule',
        ]
    }],
    'projects': [{
        'name': 'E-Commerce Platform',
        'description': 'Full-stack e-commerce platform with payment integration',
        'technologies': ['Django', 'React', 'PostgreSQL', 'Stripe'],
        'highlights': ['Handled 500+ concurrent users', 'Integrated 3 payment gateways']
    }],
    'education': [{
        'degree': 'B.Tech in Computer Science',
        'institution': 'Mumbai University',
        'year': '2021',
        'gpa': '8.5/10'
    }],
    'certifications': ['AWS Certified Developer', 'Google Cloud Associate'],
    'languages': ['English', 'Hindi', 'Marathi'],
    'hobbies': ['Open Source Contribution', 'Photography', 'Chess'],
    'ats_score': 87
}


def get_resume_context(resume, is_pdf_export=False, request=None):
    """
    Helper to build a consistent context for both preview and PDF generation.
    """
    ai_data = resume.ai_generated_data or {}
    
    # Base personal info
    ctx = {
        'resume': resume,
        'name': ai_data.get('name', resume.name),
        'email': ai_data.get('email', resume.email),
        'phone': ai_data.get('phone', resume.phone),
        'address': ai_data.get('address', resume.address),
        'job_title': ai_data.get('job_title', resume.job_title),
        'photo_url': request.build_absolute_uri(resume.photo.url) if (resume.photo and request) else None,
        'professional_summary': ai_data.get('professional_summary', ''),
        'ats_score': ai_data.get('ats_score', 0),
        'template_id': resume.selected_template or 'minimal',
        'price': TEMPLATE_PRICES.get(resume.selected_template or 'minimal', 50),
        'needs_photo': (resume.selected_template or 'minimal') in PHOTO_TEMPLATES,
        'preview': not is_pdf_export,
    }

    # Helper to ensure skills are lists
    def to_list(val):
        if isinstance(val, list): return val
        if isinstance(val, str): return [s.strip() for s in val.split(',') if s.strip()]
        return []

    ctx['technical_skills'] = to_list(ai_data.get('technical_skills') or resume.technical_skills)
    ctx['soft_skills'] = to_list(ai_data.get('soft_skills') or resume.soft_skills)
    ctx['certifications'] = to_list(ai_data.get('certifications') or resume.certifications)
    ctx['languages'] = to_list(ai_data.get('languages') or resume.languages)
    ctx['hobbies'] = to_list(ai_data.get('hobbies') or resume.hobbies)

    # Complex sections
    ctx['experience'] = ai_data.get('experience', [])
    if not ctx['experience'] and resume.job_title:
        # Fallback to model data if AI is missing/empty
        ctx['experience'] = [{
            'title': resume.job_title,
            'company': resume.company_name,
            'duration': 'Present',
            'bullets': [b.strip() for b in resume.work_description.split('\n') if b.strip()]
        }]

    ctx['projects'] = ai_data.get('projects', [])
    if not ctx['projects'] and resume.project_name:
        ctx['projects'] = [{
            'name': resume.project_name,
            'description': resume.project_description,
            'technologies': ctx['technical_skills'][:3],
            'highlights': []
        }]

    ctx['education'] = ai_data.get('education', [])
    if not ctx['education'] and resume.degree:
        ctx['education'] = [{
            'degree': resume.degree,
            'institution': resume.college,
            'year': resume.graduation_year,
            'gpa': ''
        }]

    # Add 'd' and 'data' aliases for template compatibility
    ctx['d'] = ctx
    ctx['data'] = ctx
    
    return ctx


def resume_preview(request, resume_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    is_pdf_export = request.GET.get('pdf_export') == 'true'
    
    if is_pdf_export:
        context = get_resume_context(resume, is_pdf_export=True, request=request)
    else:
        # For non-export preview, we show demo data
        context = {
            'resume': resume,
            'fake_data': dict(FAKE_RESUME_DATA),
            'data': dict(FAKE_RESUME_DATA),
            'd': dict(FAKE_RESUME_DATA),
            'template_id': resume.selected_template or 'minimal',
            'price': TEMPLATE_PRICES.get(resume.selected_template or 'minimal', 50),
            'needs_photo': (resume.selected_template or 'minimal') in PHOTO_TEMPLATES,
            'preview': True,
        }
        context.update(FAKE_RESUME_DATA)

    return render(request, 'resumes/resume_preview.html', context)


# ---------- ATS Score ----------
def ats_score(request, resume_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    ai_data = resume.ai_generated_data or {}
    score = ai_data.get('ats_score', 0)
    keywords = ai_data.get('ats_keywords', [])
    return render(request, 'resumes/ats_score.html', {
        'resume': resume,
        'score': score,
        'keywords': keywords,
        'ai_data': ai_data
    })


# ---------- Cover Letter ----------
def cover_letter(request, resume_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    cover_text = ''
    job_desc = ''
    if request.method == 'POST':
        job_desc = request.POST.get('job_description', '')
        resume_data = {
            'name': resume.name,
            'job_title': resume.job_title,
            'technical_skills': resume.technical_skills,
            'work_description': resume.work_description,
            'degree': resume.degree,
            'college': resume.college,
            'email': resume.email,
            'phone': resume.phone,
        }
        cover_text = generate_cover_letter(resume_data, job_desc)
    return render(request, 'resumes/cover_letter.html', {
        'resume': resume,
        'cover_text': cover_text,
        'job_desc': job_desc
    })


# ---------- Download PDF ----------
def download_pdf(request, resume_id):
    resume = get_object_or_404(UserResume, id=resume_id)
    ctx = get_resume_context(resume, is_pdf_export=True, request=request)
    template_name = f'resumes/pdf_templates/{ctx["template_id"]}.html'
    html_string = render_to_string(template_name, ctx)

    try:
        from playwright.sync_api import sync_playwright
        import tempfile
        import os

        # Get the absolute URL of the preview page (we pass a special flag so it doesn't show buttons)
        preview_url = request.build_absolute_uri(f"/preview/{resume.id}/?pdf_export=true")
        
        with sync_playwright() as p:
            # Launch headless chromium
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            
            # Use raw HTML with dynamic content directly instead of visiting the URL
            # Setting base_url helps any absolute paths inside the template resolve.
            base_url = request.build_absolute_uri('/')
            page.set_content(html_string, wait_until="networkidle")
            
            # Force print media CSS
            page.emulate_media(media="screen")
            
            # Generate the PDF into a memory buffer
            pdf_bytes = page.pdf(
                format="A4",
                print_background=True,
                prefer_css_page_size=True,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                page_ranges="1"
            )
            browser.close()

        # Build the proper file response
        from django.http import FileResponse
        from io import BytesIO
        
        response = FileResponse(BytesIO(pdf_bytes), as_attachment=True, 
                              filename=f'resume_{resume.name.replace(" ", "_")}.pdf')
        return response
        
    except Exception as e:
        messages.error(request, f'PDF generation failed: {e}')
        return redirect('resume_preview', resume_id=resume_id)
