# 🤖 AI Resume Builder

<div align="center">

[![Python Version](https://img.shields.io/badge/python-3.13-blue.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Django Version](https://img.shields.io/badge/django-6.0-green.svg?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Gemini Engine](https://img.shields.io/badge/AI%20Engine-Gemini%201.5-orange.svg?style=for-the-badge&logo=google-gemini&logoColor=white)](https://aistudio.google.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

**Create a professional, ATS-optimized resume in 2 minutes using AI. Answer a few questions, choose from 10 premium templates, pay securely using UPI, and download your resume as a clean PDF.**

[Explore Features](#-features) • [Tech Stack](#-tech-stack) • [Installation](#-installation-steps) • [API Setup](#-api-setup) • [Previews](#-screenshots--previews) • [Security](#-security-notes)

</div>

---

## 🌟 Features

*   **⚡ AI-Powered Content Generation:** Integrates with the latest Google Gemini API (`google-genai` SDK) to dynamically format, enhance, and polish raw user inputs into professional, impact-driven bullet points starting with action verbs.
*   **📊 Integrated ATS Scoring Engine:** Analyzes resume content against industry standards, calculates an ATS match score, and suggests missing keywords to help candidates pass Applicant Tracking Systems.
*   **🎨 10 Premium Hand-Crafted Templates:**
    *   **5 Minimalist/Professional (No photo):** *Minimal, Corporate, Developer, Classic, Modern.*
    *   **5 Creative/Executive (With photo support):** *Creative Sidebar, Executive Pro, Bold, Timeline, Elegant.*
*   **👁️ Live Interactive Previews:** Allows users to preview how their details fit into every template using dummy/mock data before making a purchase.
*   **💳 Manual UPI Payment Gateway:** Secure payment flow where users scan a generated UPI QR code, input transaction details, and upload a payment screenshot for verification.
*   **👑 Admin Verification Dashboard:** A secure, dedicated admin console to view payment screenshots, transaction IDs, and approve/reject resume download access with a single click.
*   **🖨️ Pixel-Perfect PDF Exports:** Uses high-fidelity rendering engines to export resumes into industry-standard, print-ready, A4 size PDF formats.
*   **✉️ AI Cover Letter Generator:** Automatically drafts a matching, customized cover letter tailored to the candidate's skills, experience, and the targeted job role.

---

## 🛠️ Tech Stack

| Component | Technologies Used |
| :--- | :--- |
| **Backend Framework** | Python 3.13+, Django 6.0 |
| **Frontend UI** | HTML5, CSS3 (Vanilla Custom Dark Theme), JavaScript (ES6+), Bootstrap 5 |
| **AI Integration** | Google Gemini API via official `google-genai` SDK |
| **PDF Renderer** | WeasyPrint / Playwright HTML-to-PDF Engine |
| **Database** | SQLite3 (Development) / PostgreSQL (Production-ready) |
| **Environment Control** | `python-dotenv` |

---

## 📁 Directory Structure

```text
AI_Resume_Builder/
├── ai_resume_builder/        # Core Django settings and root configurations
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py           # Configuration (environment variables loaded dynamically)
│   ├── urls.py               # Global routing
│   └── wsgi.py
├── resumes/                  # Core Resume Builder App
│   ├── admin.py              # Models registered for Admin interface
│   ├── apps.py
│   ├── ai_utils.py           # Google Gemini AI prompts, processing, and fallbacks
│   ├── forms.py              # Multistep forms for resume details collection
│   ├── models.py             # UserResume, Template schemas
│   ├── propt.txt             # AI prompt backup configs
│   ├── urls.py               # Resume application routing
│   └── views.py              # Resume generation, preview, PDF rendering, cover letters
├── payments/                 # Manual UPI Payment Gateway App
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py              # Payment verification form
│   ├── models.py             # Payment records schema
│   ├── urls.py               # Payment gateway routing
│   └── views.py              # QR generation, upload screenshots, admin verification UI
├── static/                   # Static assets
│   ├── css/
│   │   └── style.css         # Modern glassmorphism dark theme styles
│   ├── js/
│   │   └── main.js          # Interactive transitions, animations, dynamic toasts
│   └── images/               # Default system assets and background cards
├── templates/                # Global HTML templates categorized cleanly
│   ├── base.html             # Master layout with navigation and footer
│   ├── home.html             # Modern product landing page
│   ├── resumes/              # Resume forms, dashboards, and templates
│   │   ├── create_resume.html
│   │   ├── ats_score.html
│   │   └── pdf_templates/    # 10 separate clean HTML/CSS PDF templates
│   └── payments/             # QR code checkout and verification interfaces
├── .env.example              # Clean template for environment configs
├── .gitignore                # Production-grade git exclusion rules
├── manage.py                 # Django command-line execution utility
└── requirements.txt          # Defined python dependencies
```

---

## 🚀 Installation Steps

### Prerequisites
*   Python 3.13 or higher installed on your system.
*   Pip (Python Package Installer).

### 1. Clone & Navigate
```bash
git clone https://github.com/YOUR_USERNAME/AI_Resume_Builder.git
cd AI_Resume_Builder
```

### 2. Set Up Virtual Environment
Create a clean sandbox environment to isolate project dependencies.
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Core Dependencies
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy the secure environment template to initialize your configuration file:
```bash
# Windows (CMD)
copy .env.example .env

# macOS / Linux / Bash
cp .env.example .env
```
Open the `.env` file and insert your API credentials and configurations (see [API Setup](#-api-setup)).

### 5. Initialize the Database
Run core Django database migrations to set up your local SQLite tables:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin Dashboard Access)
To verify payments, approve transactions, and manage template price lists, create a Django staff account:
```bash
python manage.py createsuperuser
```

### 7. Run Development Server
```bash
python manage.py runserver
```
Open your browser and navigate to `http://127.0.0.1:8000/`.

---

## 🔑 API Setup

### Google Gemini API Integration
This application utilizes Google Gemini models (`gemini-1.5-flash-latest` and `gemini-1.5-flash`) to generate structured summaries, professional work achievements, and cover letters.

1.  Head over to [Google AI Studio](https://aistudio.google.com/app/apikey) and log in with your Google account.
2.  Click **Create API Key**.
3.  Copy your generated key and paste it into your local `.env` file:
    ```env
    GEMINI_API_KEY=AIzaSy...YourActualGeminiKey...
    ```

### UPI Payment Details
To configure the payment system, specify your merchant address:
```env
UPI_ID=yourname@paytm    # The UPI address where payments will be sent
UPI_NAME=John Doe       # Name shown on user bank applications during scan
```

---

## 📸 Screenshots & Previews

<details>
<summary>⚡ View Landing Page Preview</summary>

*Modern Glassmorphic Dark UI featuring resume design showcases, dynamic counters, and interactive step descriptions.*

![Landing Page Mockup](https://raw.githubusercontent.com/YOUR_USERNAME/AI_Resume_Builder/main/static/images/readme_preview_landing.png)
</details>

<details>
<summary>📝 View Multistep Resume Builder Form</summary>

*Intuitive structured interface collecting Personal Info, Work History, Education, Skills, and Projects.*

![Builder Form](https://raw.githubusercontent.com/YOUR_USERNAME/AI_Resume_Builder/main/static/images/readme_preview_form.png)
</details>

<details>
<summary>📊 View ATS Scoring Screen</summary>

*Visual progress indicators mapping structural match, detected ATS keywords, and automated improvement tips.*

![ATS Score Screen](https://raw.githubusercontent.com/YOUR_USERNAME/AI_Resume_Builder/main/static/images/readme_preview_ats.png)
</details>

---

## 🔒 Security Notes

When preparing this project for production or hosting, observe the following rules:
*   **Environment Files:** The `.env` file contains your private API keys and database credentials. It is registered in `.gitignore` and **must never** be committed to public repositories.
*   **Django Debug Mode:** Set `DEBUG=False` in your production environments to prevent traceback exposures.
*   **Secret Key:** Use a unique, randomly-generated cryptographical key for `SECRET_KEY` in production environments. Never deploy using the default development key.
*   **Media Folder:** The `media/` directory stores user-uploaded images and documents. Ensure it is excluded from Git so local test uploads are not committed publicly.

---

## 🌐 Deployment Instructions

### Deploying to Render / Railway / Heroku

1.  **Configure Database:** Replace SQLite with a production PostgreSQL database. Update Django's `DATABASES` settings using `dj-database-url` in production.
2.  **Static Files Management:** Install `WhiteNoise` to efficiently serve static assets directly from Django:
    ```bash
    pip install whitenoise
    ```
    Add white noise middleware to `settings.py`:
    ```python
    MIDDLEWARE = [
        'django.middleware.security.SecurityMiddleware',
        'whitenoise.middleware.WhiteNoiseMiddleware',  # Add here
        ...
    ]
    ```
3.  **Define Environment Variables:** Add your API keys (`GEMINI_API_KEY`, `SECRET_KEY`, `UPI_ID`, `UPI_NAME`) inside the environment console of your hosting platform.
4.  **Procfile:** Create a `Procfile` in the root folder:
    ```text
    web: gunicorn ai_resume_builder.wsgi
    ```

---

## 🔮 Future Improvements

- [ ] **Automated Payment Gateway:** Integrate Razorpay / Stripe for instantaneous transaction processing.
- [ ] **More Output Formats:** Add support for DOCX and JSON Resume standards.
- [ ] **AI-driven Interview Prep:** Auto-generate tailored mock interview questions based on the finalized resume.
- [ ] **Global Templates Library:** Community-submitted resume design schemas with HTML block editors.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 👥 Author

*   **Sahil** - *Lead Creator & Maintainer* - [@YourGithubProfile](https://github.com/YOUR_USERNAME)
*   For inquiries or custom integrations, contact: `youremail@example.com`
