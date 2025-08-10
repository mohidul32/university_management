from django.db.models.signals import post_save
from django.dispatch import receiver
from django.conf import settings
from .models import TeacherProfile
from students.models import StudentProfile

@receiver(post_save, sender=settings.AUTH_USER_MODEL)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        if instance.role == 'student':
            StudentProfile.objects.create(
                user=instance,
                roll_number=f"R{instance.id:04}"
            )
        elif instance.role == 'teacher':
            TeacherProfile.objects.create(
                user=instance,
                employee_id=f"T{instance.id:04}"
            )
