from django.db import models
from django.core.validators import FileExtensionValidator

# Create your models here.

class home(models.Model):
    image = models.ImageField(upload_to='images/')
    def __str__(self):
        return self.image


class TypingPhrase(models.Model):
    text = models.CharField(max_length=200)

    def __str__(self):
        return self.text
    
class about_pragraph(models.Model):
    pragraph = models.TextField(max_length=500)
    def __str__(self):
        return self.pragraph[:500]
    
    
class about(models.Model):
    images = models.ImageField(upload_to='images/about/', null=True, blank=True)
    title = models.CharField(max_length=100, default='Title')
    description = models.TextField(max_length=100, default='Description')
    heading = models.CharField(max_length=100, default='Heading')
    content = models.TextField(max_length=100, default='Contentt')
    def __str__(self):
        return self.title
    
class researchProject(models.Model):
    date = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='icons/')
    tittle = models.CharField(max_length=100)
    section = models.TextField(max_length=100)
    discription = models.TextField(max_length=500)
    organization = models.CharField(max_length=100)
    impact = models.TextField(max_length=100)
    tags = models.CharField(max_length=100)
    def get_tags(self):
        if self.tags:
            return [tag.strip() for tag in self.tags.split(',')]
        return []
    def __str__(self):
        return self.tittle

class skills_description(models.Model):
    description = models.TextField(max_length=200)
    def __str__(self):
        return self.description[:200]

class skills(models.Model):
    icon = models.ImageField(upload_to='icons/')
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=300)
    def __str__(self):
        return self.title

class publications_discription(models.Model):
    description = models.TextField(max_length=200)
    def __str__(self):
        return self.description[:200]

class publications(models.Model):
    type = models.CharField(max_length=100)
    date = models.CharField(max_length=100)
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=500)
    def __str__(self):
        return self.title
    
class training_des(models.Model):
    description = models.TextField(max_length=200)
    def __str__(self):
        return self.description[:200]

class training(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=100)
    content = models.TextField(max_length=200)
    link = models.URLField(max_length=200)
    def __str__(self):
        return self.title

class achievements_des(models.Model):
    description = models.TextField(max_length=200)
    def __str__(self):
        return self.description[:200]

class achievements(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(max_length=200)
    def __str__(self):
        return self.title

class gallery_des(models.Model):
    description = models.TextField(max_length=200)
    def __str__(self):
        return self.description[:200]
    
class gallery(models.Model):
    image = models.ImageField(upload_to='images/gallery/')
    caption = models.CharField(max_length=200)
    link = models.URLField(max_length=200, blank=True)
    def __str__(self):
        return self.caption[:200]
    
class contact(models.Model):
    discription = models.TextField(max_length=200)
    email = models.EmailField(max_length=100)
    linkedin = models.URLField(max_length=200)
    facebook = models.URLField(max_length=200)
    github = models.URLField(max_length=200)
    unv = models.URLField(max_length=200)
    researchProfle = models.URLField(max_length=200)
    location = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    def __str__(self):
        return 'contact'
    
class resume(models.Model):
    file = models.FileField(upload_to='resumes/', validators=[FileExtensionValidator(allowed_extensions=['pdf'])])

    def __str__(self):
        return "Mostofa Kamal's Resume"
    