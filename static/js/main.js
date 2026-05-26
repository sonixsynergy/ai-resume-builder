// AI Resume Builder - Main JavaScript

document.addEventListener('DOMContentLoaded', function () {

    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const href = this.getAttribute('href');
            if (href === '#') return;
            const target = document.querySelector(href);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // Navbar scroll effect
    const nav = document.getElementById('mainNav');
    if (nav) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                nav.style.boxShadow = '0 4px 30px rgba(0,0,0,0.4)';
            } else {
                nav.style.boxShadow = 'none';
            }
        });
    }

    // Animate elements on scroll
    const observerOptions = { threshold: 0.1, rootMargin: '0px 0px -50px 0px' };
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    document.querySelectorAll('.feature-card, .step-card, .template-preview-card, .pricing-card').forEach(el => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(30px)';
        el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
        observer.observe(el);
    });

    // Auto-dismiss alerts after 5 seconds
    document.querySelectorAll('.alert.alert-dismissible').forEach(alert => {
        setTimeout(() => {
            const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 5000);
    });

    // Price Calculator in template selection
    const templateCards = document.querySelectorAll('.template-select-card');
    templateCards.forEach(card => {
        card.addEventListener('mouseenter', function () {
            this.style.borderColor = 'rgba(108,99,255,0.6)';
        });
        card.addEventListener('mouseleave', function () {
            this.style.borderColor = '';
        });
    });

    // Countdown / Progress bar animation
    const progressBars = document.querySelectorAll('.progress-bar');
    progressBars.forEach(bar => {
        const width = bar.style.width;
        bar.style.width = '0%';
        setTimeout(() => {
            bar.style.transition = 'width 1s ease';
            bar.style.width = width;
        }, 300);
    });

    // ATS Score Circle Animation
    const scoreCircle = document.querySelector('.score-circle');
    if (scoreCircle) {
        scoreCircle.style.transform = 'scale(0.8)';
        scoreCircle.style.transition = 'transform 0.6s ease, opacity 0.6s ease';
        scoreCircle.style.opacity = '0';
        setTimeout(() => {
            scoreCircle.style.transform = 'scale(1)';
            scoreCircle.style.opacity = '1';
        }, 400);
    }

    // Copy functionality
    window.copyToClipboard = function (text, message) {
        navigator.clipboard.writeText(text).then(() => {
            showToast(message || 'Copied to clipboard!', 'success');
        }).catch(() => {
            // Fallback
            const textArea = document.createElement('textarea');
            textArea.value = text;
            document.body.appendChild(textArea);
            textArea.select();
            document.execCommand('copy');
            document.body.removeChild(textArea);
            showToast(message || 'Copied!', 'success');
        });
    };

    // Toast notification
    window.showToast = function (message, type = 'info') {
        const existing = document.querySelector('.toast-notification');
        if (existing) existing.remove();

        const toast = document.createElement('div');
        toast.className = 'toast-notification';
        toast.innerHTML = `
      <div class="alert alert-${type} d-flex align-items-center gap-2 shadow" style="position:fixed;bottom:20px;right:20px;z-index:9999;min-width:250px;border-radius:12px;">
        <i class="bi bi-check-circle-fill"></i>
        <span>${message}</span>
      </div>
    `;
        document.body.appendChild(toast);
        setTimeout(() => toast.remove(), 3000);
    };

    // Drag and drop for file uploads
    document.querySelectorAll('.photo-upload-area, .screenshot-upload-area').forEach(area => {
        area.addEventListener('dragover', (e) => {
            e.preventDefault();
            area.style.borderColor = 'var(--primary)';
            area.style.background = 'rgba(108,99,255,0.1)';
        });
        area.addEventListener('dragleave', () => {
            area.style.borderColor = '';
            area.style.background = '';
        });
        area.addEventListener('drop', (e) => {
            e.preventDefault();
            area.style.borderColor = '';
            area.style.background = '';
            const input = area.querySelector('input[type="file"]');
            if (input && e.dataTransfer.files.length) {
                input.files = e.dataTransfer.files;
                input.dispatchEvent(new Event('change', { bubbles: true }));
            }
        });
    });

    // Refresh payment status periodically
    if (document.querySelector('.status-pending')) {
        // Auto refresh after 60 seconds if still pending
        setTimeout(() => {
            if (document.querySelector('.status-pending')) {
                location.reload();
            }
        }, 60000);
    }

});
