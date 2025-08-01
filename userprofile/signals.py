from django.contrib.auth.models import Group
from .models import UserProfile
from django.dispatch import receiver
from django.db.models.signals import post_save

@receiver(post_save, sender=UserProfile)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        # Automatically add the user to a default group when their profile is created
        try:
            student_group = Group.objects.get(name='Estudiante')
        except Group.DoesNotExist:
            student_group = Group.objects.create(name='Administrativo')
            student_group = Group.objects.create(name='Docente')
            student_group = Group.objects.create(name='Estudiante')
            
        # default_group, created = Group.objects.get_or_create(name='Estudiante')
        instance.user.groups.add(student_group)
        instance.user.save()
