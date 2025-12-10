from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.signals import user_logged_in, user_logged_out
from .models import Document, AuditLog
from django.forms.models import model_to_dict

@receiver(post_save, sender=Document)
def log_document_update(sender, instance, created, **kwargs):
    # ถ้า created อยู่แล้วจะถูกบันทึกจาก view create; แต่เราจำเป็นบันทึก update ที่ไม่ได้ผ่าน view (เช่น admin)
    if not created:
        # คุณอาจอยากรู้ user ที่แก้ ผ่าน request — ใน signal เราไม่มี request ง่าย ๆ ดังนั้นบันทึกเป็น generic
        AuditLog.objects.create(
            user=None,
            action='update',
            object_repr=f"Document:{instance.id} {instance.subject}",
            extra=str(model_to_dict(instance))
        )

@receiver(user_logged_in)
def log_user_login(sender, user, request, **kwargs):
    AuditLog.objects.create(user=user, action='login', ip_address=request.META.get('REMOTE_ADDR'), object_repr=str(user))

@receiver(user_logged_out)
def log_user_logout(sender, user, request, **kwargs):
    AuditLog.objects.create(user=user, action='logout', ip_address=request.META.get('REMOTE_ADDR'), object_repr=str(user))
