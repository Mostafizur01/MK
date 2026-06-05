from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', views.home_view, name='home'),
    path('about/', views.about_view, name='about'),
    path('researchProject/', views.researchProject_view, name='researchProject'),
    path('skills/', views.skills_view, name='skills'),
    path('publications/', views.publications_view, name='publications'),
    path('training/', views.Training_view, name='training'),
    path('achievements/', views.Achievements_view, name='achievements'),
    path('gallery/', views.gallery_view, name='gallery'),
    path('contact/', views.contact_view, name='contact'),
    path('contact-submit/', views.contact_form_submit, name='contact_form_submit'),
    path('resume/', views.resume_view, name='resume'),
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)