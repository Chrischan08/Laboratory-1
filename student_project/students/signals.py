from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from .models import Student, StudentActivityLog


@receiver(post_save, sender=Student)
def student_created(sender, instance, created, **kwargs):
    if created:
        StudentActivityLog.objects.create(
            description=f"Created student: {instance.firstname} {instance.lastname} ({instance.course})"
        )
        print("NEW STUDENT REGISTERED!")
        print("Student Name:", instance.firstname, instance.lastname)
        print("Course:", instance.course)
        print("--------------")


@receiver(post_delete, sender=Student)
def student_deleted(sender, instance, **kwargs):
    StudentActivityLog.objects.create(
        description=f"Deleted student: {instance.firstname} {instance.lastname}"
    )
    print("STUDENT RECORD DELETED!")
    print("Deleted Student:", instance.firstname, instance.lastname)
    print("--------------")