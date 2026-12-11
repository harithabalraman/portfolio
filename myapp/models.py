from django.core.validators import FileExtensionValidator
from django.db import models


class ResumeDocument(models.Model):
    file = models.FileField(
        upload_to="resumes/",
        validators=[FileExtensionValidator(allowed_extensions=["pdf"])],
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-uploaded_at"]

    def __str__(self):
        return self.file.name.rsplit("/", 1)[-1]
