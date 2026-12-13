import os
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


def validate_manuscript_file(value):
    ext = os.path.splitext(value.name)[1].lower()
    valid_extensions = ['.pdf', '.doc', '.docx']
    if ext not in valid_extensions:
        raise ValidationError('Only PDF, DOC, and DOCX files are allowed.')
    if value.size > 15 * 1024 * 1024:
        raise ValidationError('File size must be under 15 MB.')


class ManuscriptSubmission(models.Model):
    STATUS_CHOICES = (
        ('submitted', 'Submitted'),
        ('under_review', 'Under Review (Sent via WhatsApp)'),
        ('revision_required', 'Revision Required'),
        ('accepted', 'Accepted'),
        ('published', 'Published'),
        ('rejected', 'Rejected'),
    )

    DISCIPLINE_CHOICES = (
        ('science', 'Science (Chemistry, Physics, Maths, Biology, Biotech, Agriculture)'),
        ('engineering', 'Engineering & Technology'),
        ('management', 'Management & Allied Studies'),
    )

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions')
    title = models.CharField(max_length=300)
    abstract = models.TextField()
    keywords = models.CharField(max_length=250)
    discipline = models.CharField(max_length=30, choices=DISCIPLINE_CHOICES, default='science')
    co_authors = models.CharField(max_length=300, blank=True)
    manuscript_file = models.FileField(upload_to='manuscripts/%Y/%m/', validators=[validate_manuscript_file])
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, default='submitted')
    assigned_expert_note = models.CharField(max_length=200, blank=True)
    editor_remarks = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_deleted = models.BooleanField(default=False)

    class Meta:
        ordering = ['-submitted_at']

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"