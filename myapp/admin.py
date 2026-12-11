from django.contrib import admin

from .models import ResumeDocument


@admin.register(ResumeDocument)
class ResumeDocumentAdmin(admin.ModelAdmin):
    list_display = ("file", "uploaded_at")
    ordering = ("-uploaded_at",)
