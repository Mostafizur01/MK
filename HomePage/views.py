from django.shortcuts import render, redirect
from .models import home as HomeEntry, TypingPhrase
from .models import *
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings


def home_view(request):
    hero = HomeEntry.objects.first()
    phrases = list(TypingPhrase.objects.all().values_list('text', flat=True))
    return render(request, 'index.html', {
        'home': hero,
        'phrases': phrases,
    })

def about_view(request):
    about_text = about_pragraph.objects.first()
    about_data = about.objects.all().order_by('-id')
    context = {
        'about': about_data,
        'about_text': about_text,
    }
    return render(request, 'about.html', context)

def researchProject_view(request):
    research_Project = researchProject.objects.all().order_by('-id')
    context = {
        'researchProject' : research_Project,
    }
    return render(request, 'researchProjects.html', context)

def skills_view(request):
    skill_data = skills.objects.all().order_by('-id')
    skill_text = skills_description.objects.first()
    context = {
        'skills': skill_data,
        'skill_text': skill_text,
    }
    return render(request, 'skills&Expertise.html', context)

def publications_view(request):
    publications_des = publications_discription.objects.first()
    publications_data = publications.objects.all().order_by('-id')
    context = {
        'publications': publications_data,
        'publications_des': publications_des,
    }
    return render(request, 'publications&Reports.html', context)

def Training_view(request):
    training_data = training.objects.all().order_by('-id')
    training_text = training_des.objects.first()
    context = {
        'training': training_data,
        'training_text': training_text,
    }
    return render(request, 'training&Certifications.html', context)

def Achievements_view(request):
    achievements_data = achievements.objects.all().order_by('-id')
    achievements_text = achievements_des.objects.first()
    context = {
        'achievements': achievements_data,
        'achievements_text': achievements_text,
    }
    return render(request, 'achievements.html', context)

def gallery_view(request):
    gallery_text = gallery_des.objects.first()
    gallery_data = gallery.objects.all().order_by('-id')
    context = {
        'gallery': gallery_data,
        'gallery_text': gallery_text,
    }
    return render(request, 'gallery.html', context)

def resume_view(request):
    resume_data = resume.objects.first()
    print("Resume Data:", resume_data) 
    if resume_data:
        print("File URL:", resume_data.file.url)
    
    context = {'resume': resume_data}
    return render(request, 'index.html', context)

def contact_view(request):
    contact_data = contact.objects.first()
    return render(request, 'contact.html', {'contact': contact_data})

def contact_form_submit(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        full_message = f"Message from: {name} <{email}>\n\nSubject: {subject}\n\nMessage:\n{message}"
        
        try:
            send_mail(
                subject=f"New Website Inquiry: {subject}",
                message=full_message,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=['mkorpon.cu@gmail.com.com'],
                fail_silently=False,
            )
            messages.success(request, "Your message has been sent successfully!")
        except Exception as e:
            messages.error(request, "Something went wrong. Please try again.")
        
        return redirect('contact')
    
    return redirect('contact')