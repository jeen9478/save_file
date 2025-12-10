from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Document(models.Model):
    DIRECTION_CHOICES = [('in','รับเข้า'),('out','ส่งออก')]
    direction = models.CharField(max_length=3, choices=DIRECTION_CHOICES)
    doc_number = models.CharField(max_length=200)
    date = models.DateField()
    sender = models.CharField(max_length=200, blank=True, null=True)
    recipient = models.CharField(max_length=200, blank=True, null=True)
    subject = models.CharField(max_length=500)
    category = models.CharField(max_length=100, blank=True, null=True)
    file = models.FileField(upload_to='documents/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='docs_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.doc_number} - {self.subject}"

class AuditLog(models.Model):
    ACTION_CHOICES = [
        ('login','Login'),
        ('logout','Logout'),
        ('create','Create'),
        ('update','Update'),
        ('delete','Delete'),
        ('download','Download'),
    ]
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=20, choices=ACTION_CHOICES)
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    object_repr = models.CharField(max_length=500, blank=True)  # e.g., Document id/subject
    extra = models.TextField(blank=True)  # JSON or text details

    def __str__(self):
        return f"{self.timestamp} {self.user} {self.action} {self.object_repr}"