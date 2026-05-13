from django.db import models
from django.contrib.auth.models import User
import hashlib


class IncidentType(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField()

    def __str__(self):
        return self.name


class Case(models.Model):
    case_name = models.CharField(max_length=255)
    description = models.TextField()
    incident_type = models.ForeignKey(IncidentType, on_delete=models.CASCADE)
    investigator = models.ForeignKey(User, on_delete=models.CASCADE)
    status = models.CharField(max_length=50, default="Open")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.case_name
    
class EvidenceGuide(models.Model):
    incident_type = models.ForeignKey(IncidentType, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return self.title
    
class TimelineEvent(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    description = models.TextField()
    timestamp = models.DateTimeField()

    def __str__(self):
        return self.title
    
class MitreTechnique(models.Model):
    technique_id = models.CharField(max_length=20)   # e.g., T1059
    name = models.CharField(max_length=255)
    description = models.TextField()

    def __str__(self):
        return f"{self.technique_id} - {self.name}"
    
class Finding(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE)
    finding_text = models.TextField()
    root_cause = models.TextField()

    mitre_technique = models.ForeignKey(
        MitreTechnique,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    def __str__(self):
        return f"Finding for {self.case.case_name}"
    
class Artifact(models.Model):
    case = models.ForeignKey(Case, on_delete=models.CASCADE)

    # IMPORTANT CHANGE HERE 👇
    file = models.FileField(upload_to='artifacts/', blank=True, null=True)

    md5_hash = models.CharField(max_length=32, blank=True)
    sha256_hash = models.CharField(max_length=64, blank=True)

    vt_result = models.JSONField(blank=True, null=True)

    def save(self, *args, **kwargs):
        # Only generate hashes if file exists
        if self.file:
            md5 = hashlib.md5()
            sha256 = hashlib.sha256()

            for chunk in self.file.chunks():
                md5.update(chunk)
                sha256.update(chunk)

            self.md5_hash = md5.hexdigest()
            self.sha256_hash = sha256.hexdigest()

        super().save(*args, **kwargs)

class ChainOfCustody(models.Model):
    artifact = models.ForeignKey(Artifact, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    action = models.CharField(max_length=100)
    timestamp = models.DateTimeField(auto_now_add=True)

