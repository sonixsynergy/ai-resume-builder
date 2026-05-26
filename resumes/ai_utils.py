try:
    from google import genai
    HAS_GENAI = True
except Exception as e:
    HAS_GENAI = False
    print(f"Warning: google.genai not installed or broken. Features will use fallback. Error: {e}")

import json
import re
from django.conf import settings


def generate_resume_with_ai(resume_data: dict) -> dict:
    """
    Sends resume data to Gemini AI and returns structured resume content.
    Falls back to a formatted version of user data if AI call fails.
    """
    api_key = settings.GEMINI_API_KEY
    if not HAS_GENAI or not api_key:
        return _fallback_resume(resume_data)

    try:
        client = genai.Client(api_key=api_key)

        prompt = f"""
Your task is to convert raw user input into a clean, ATS-friendly, professional resume.

Follow these strict rules:
1. Use formal, concise, and impactful language
2. Add action verbs (e.g., Developed, Managed, Implemented, Optimized)
3. Improve grammar and clarity
4. Expand short points into professional bullet points (minimum 4 per job)
5. Do NOT invent fake experience or achievements — only expand on what is given
6. Make the resume ATS-friendly with proper sections and keywords
7. Keep formatting clean and modern
8. Highlight skills and achievements clearly
9. Use bullet points for experience and projects
10. Keep the resume content concise and within 1 page

INPUT DATA:

Personal Information:
- Name: {resume_data.get('name')}
- Email: {resume_data.get('email')}
- Phone: {resume_data.get('phone')}
- Date of Birth: {resume_data.get('date_of_birth')}
- Address: {resume_data.get('address')}

Education:
- Degree: {resume_data.get('degree')}
- Year: {resume_data.get('graduation_year')}
- College: {resume_data.get('college')}

Skills:
- Technical Skills: {resume_data.get('technical_skills')}
- Soft Skills: {resume_data.get('soft_skills')}

Work Experience:
- Job Title: {resume_data.get('job_title')}
- Company: {resume_data.get('company_name')}
- Description: {resume_data.get('work_description')}

Projects:
- Project Name: {resume_data.get('project_name')}
- Description: {resume_data.get('project_description')}

Additional Information:
- Certifications: {resume_data.get('certifications')}
- Languages: {resume_data.get('languages')}
- Hobbies: {resume_data.get('hobbies')}

IMPORTANT:
- Enhance content but stay truthful — do NOT invent metrics (e.g., "Improved efficiency by 20%") unless clearly implied
- If data is missing, skip that section
- Make the resume sound confident and professional
- Expand short or broken English into clear, polished, professional sentences
- Add relevant technical skills inferred from their role and project if not listed
- Write a strong 3-4 sentence professional summary that highlights their background, skills, and goal

Return a JSON object with EXACTLY these keys (no extra keys, no markdown):
{{
  "professional_summary": "3-4 sentence polished professional summary",
  "technical_skills": ["skill1", "skill2", "skill3"],
  "soft_skills": ["skill1", "skill2", "skill3"],
  "experience": [
    {{
      "title": "Job Title",
      "company": "Company Name",
      "duration": "Start Date – End Date or Present",
      "bullets": [
        "Bullet point 1 starting with action verb",
        "Bullet point 2 starting with action verb",
        "Bullet point 3 starting with action verb",
        "Bullet point 4 starting with action verb"
      ]
    }}
  ],
  "projects": [
    {{
      "name": "Project Name",
      "description": "2-sentence professional description of what the project does and its purpose",
      "technologies": ["tech1", "tech2", "tech3"],
      "highlights": ["Key technical achievement", "Impact or outcome"]
    }}
  ],
  "education": [
    {{
      "degree": "Full Degree Name",
      "institution": "College/University Name",
      "year": "Graduation Year",
      "gpa": ""
    }}
  ],
  "certifications": ["Full Certification Name (Issuing Body)"],
  "languages": ["Language1", "Language2"],
  "hobbies": ["Hobby1", "Hobby2"],
  "ats_keywords": ["keyword1", "keyword2", "keyword3"],
  "ats_score": 90
}}

Return ONLY the JSON. No markdown, no extra explanation, no code fences.
"""
        response = client.models.generate_content(model='gemini-1.5-flash-latest', contents=prompt)
        text = response.text.strip()
        # Remove markdown code fences if present
        text = re.sub(r'^```json\s*', '', text)
        text = re.sub(r'^```\s*', '', text)
        text = re.sub(r'\s*```$', '', text)

        data = json.loads(text)
        return data

    except Exception as e:
        print(f"AI generation error: {e}")
        return _fallback_resume(resume_data)

def _fallback_resume(resume_data: dict) -> dict:
    """
    Creates a structured, professional resume from user data without AI.
    Used when Gemini API is unavailable or quota is exceeded.
    """
    tech_skills = [s.strip() for s in resume_data.get('technical_skills', '').split(',') if s.strip()]
    soft_skills = [s.strip() for s in resume_data.get('soft_skills', '').split(',') if s.strip()]
    certs = [c.strip() for c in resume_data.get('certifications', '').split('\n') if c.strip()]
    languages = [l.strip() for l in resume_data.get('languages', '').split(',') if l.strip()]
    hobbies = [h.strip() for h in resume_data.get('hobbies', '').split(',') if h.strip()]

    name = resume_data.get('name', 'Professional')
    job_title = resume_data.get('job_title', 'Professional')
    company = resume_data.get('company_name', '')
    degree = resume_data.get('degree', '')
    college = resume_data.get('college', '')
    proj_name = resume_data.get('project_name', '')
    proj_desc = resume_data.get('project_description', '')

    # Add inferred skills if missing
    if not soft_skills:
        soft_skills = ['Communication', 'Problem Solving', 'Teamwork', 'Adaptability']
    if not tech_skills:
        tech_skills = ['Microsoft Office', 'Internet Research']

    # Build professional summary
    skills_str = ', '.join(tech_skills[:3])
    soft_str = ', '.join(soft_skills[:2])
    edu_str = f' Holds a {degree} from {college}.' if degree and college else ''
    summary = (
        f"Results-driven {job_title} professional with hands-on experience in {skills_str}."
        f"{edu_str} Demonstrates strong {soft_str} skills with a proven ability to deliver"
        f" high-quality results in fast-paced environments."
        f" Committed to continuous learning and contributing meaningfully to team and organizational success."
    )

    # Build professional experience bullets from raw description
    experience = []
    if resume_data.get('job_title'):
        desc = resume_data.get('work_description', '').strip()

        # Generate professional bullets based on the role
        job_lower = job_title.lower()
        if any(k in job_lower for k in ['bpo', 'b.p.o', 'call center', 'callcenter', 'customer']):
            bullets = [
                f"Managed high-volume inbound and outbound customer interactions via phone and digital channels at {company}.",
                "Resolved customer queries, complaints, and escalations with professionalism and minimal handling time.",
                "Maintained accurate records of customer interactions using CRM tools and internal ticketing systems.",
                "Consistently met and exceeded customer satisfaction (CSAT) and first-call resolution (FCR) targets.",
                "Collaborated with team leads to identify process gaps and implement improvements for better service delivery.",
            ]
        else:
            bullets = [
                f"Executed core {job_title} responsibilities at {company} with professionalism and efficiency.",
                "Collaborated with cross-functional teams to deliver key projects on time and within scope.",
                "Applied technical expertise to develop solutions and implement process improvements.",
                "Maintained thorough documentation and ensured quality standards across all deliverables.",
                "Contributed to a positive and productive team environment through clear communication and collaboration.",
            ]
        # Prepend the user's actual description as a bullet if provided
        if desc:
            raw = f"Responsible for: {desc.capitalize()}" if not desc[0].isupper() else desc
            bullets.insert(0, raw)
            bullets = bullets[:5]

        experience.append({
            'title': resume_data.get('job_title', ''),
            'company': resume_data.get('company_name', ''),
            'duration': 'Present',
            'bullets': bullets[:4]
        })

    projects = []
    if resume_data.get('project_name'):
        project_desc = resume_data.get('project_description', '')
        highlights = [l.strip().lstrip('-•').strip() for l in project_desc.split('\n') if l.strip()]
        projects.append({
            'name': resume_data.get('project_name', ''),
            'description': project_desc[:200] if project_desc else '',
            'technologies': tech_skills[:4],
            'highlights': highlights[:3] if highlights else [project_desc[:100]]
        })

    education = []
    if resume_data.get('degree'):
        education.append({
            'degree': resume_data.get('degree', ''),
            'institution': resume_data.get('college', ''),
            'year': resume_data.get('graduation_year', ''),
            'gpa': ''
        })

    return {
        'professional_summary': summary,
        'technical_skills': tech_skills,
        'soft_skills': soft_skills,
        'experience': experience,
        'projects': projects,
        'education': education,
        'certifications': certs,
        'languages': languages,
        'hobbies': hobbies,
        'job_title': job_title,
        'ats_keywords': tech_skills[:8],
        'ats_score': 75
    }


def generate_cover_letter(resume_data: dict, job_description: str = '') -> str:
    """Generate an AI cover letter."""
    api_key = settings.GEMINI_API_KEY
    if not HAS_GENAI or not api_key:
        return _fallback_cover_letter(resume_data)
    try:
        client = genai.Client(api_key=api_key)
        prompt = f"""
Write a professional, compelling cover letter for this candidate:
Name: {resume_data.get('name')}
Role: {resume_data.get('job_title')}
Skills: {resume_data.get('technical_skills')}
Experience: {resume_data.get('work_description')}
Job Description: {job_description if job_description else 'Not specified'}

Write 3 paragraphs. Professional tone. ATS optimized. Return only the cover letter text.
"""
        response = client.models.generate_content(model='gemini-1.5-flash', contents=prompt)
        return response.text.strip()
    except Exception:
        return _fallback_cover_letter(resume_data)


def _fallback_cover_letter(resume_data: dict) -> str:
    return f"""Dear Hiring Manager,

I am writing to express my strong interest in the {resume_data.get('job_title', 'position')} role at your organization. With my background in {resume_data.get('technical_skills', 'technology')} and a degree in {resume_data.get('degree', 'relevant field')} from {resume_data.get('college', 'a reputed institution')}, I am confident in my ability to contribute effectively to your team.

Throughout my career, I have developed expertise in {resume_data.get('technical_skills', 'various technologies')} and have successfully delivered multiple projects including {resume_data.get('project_name', 'various projects')}. I am a quick learner with strong problem-solving skills and a passion for delivering high-quality solutions.

I would welcome the opportunity to discuss how my skills and experience align with your needs. Thank you for considering my application.

Sincerely,
{resume_data.get('name', '')}
{resume_data.get('email', '')}
{resume_data.get('phone', '')}"""
