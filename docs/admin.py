from django.contrib import admin
from .models import Document, AuditLog

@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('doc_number','subject','direction','date','created_by','created_at')
    search_fields = ('doc_number','subject','sender','recipient')

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ('timestamp','user','action','object_repr','ip_address')
    list_filter = ('action','timestamp','user')
    search_fields = ('object_repr','extra')
