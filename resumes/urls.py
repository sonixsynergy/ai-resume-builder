from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.resume_form, name='resume_form'),
    path('templates/<int:resume_id>/', views.template_selection, name='template_selection'),
    path('templates/<int:resume_id>/select/<str:template_id>/', views.select_template, name='select_template'),
    path('preview/<int:resume_id>/', views.resume_preview, name='resume_preview'),
    path('ats-score/<int:resume_id>/', views.ats_score, name='ats_score'),
    path('cover-letter/<int:resume_id>/', views.cover_letter, name='cover_letter'),
    path('download/<int:resume_id>/', views.download_pdf, name='download_pdf'),
]

# Triggering reload 2
