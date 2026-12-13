from django.db import models
from submissions.models import ManuscriptSubmission


class Volume(models.Model):
    volume_number = models.PositiveIntegerField(unique=True)
    year = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-volume_number']

    def __str__(self):
        return f"Volume {self.volume_number} ({self.year})"


class Issue(models.Model):
    volume = models.ForeignKey(Volume, on_delete=models.CASCADE, related_name='issues')
    issue_number = models.PositiveIntegerField()
    month_name = models.CharField(max_length=20)
    is_current = models.BooleanField(default=False)
    published_date = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ['-volume__volume_number', '-issue_number']
        unique_together = ('volume', 'issue_number')

    def save(self, *args, **kwargs):
        if self.is_current:
            Issue.objects.filter(is_current=True).exclude(pk=self.pk).update(is_current=False)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Vol. {self.volume.volume_number}, Issue {self.issue_number} ({self.month_name} {self.volume.year})"


class PublishedArticle(models.Model):
    DISCIPLINE_CHOICES = (
        ('science', 'Science'),
        ('engineering', 'Engineering'),
        ('management', 'Management'),
    )

    submission = models.OneToOneField(
        ManuscriptSubmission,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='published_record'
    )
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE, related_name='articles')
    title = models.CharField(max_length=350)
    authors = models.CharField(max_length=300)
    affiliation = models.CharField(max_length=300, blank=True)
    discipline = models.CharField(max_length=30, choices=DISCIPLINE_CHOICES, default='science')
    abstract = models.TextField()
    keywords = models.CharField(max_length=250)
    doi = models.CharField(max_length=120, unique=True, blank=True, null=True)
    page_numbers = models.CharField(max_length=30, blank=True)
    pdf_file = models.FileField(upload_to='published_articles/%Y/%m/')
    published_date = models.DateField(auto_now_add=True)
    is_deleted = models.BooleanField(default=False)

    class Meta:
        ordering = ['-id']

    def save(self, *args, **kwargs):
        if self.doi is not None and self.doi.strip() == '':
            self.doi = None
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title