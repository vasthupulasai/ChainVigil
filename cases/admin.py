from django.contrib import admin
from .models import IncidentType, Case, EvidenceGuide, TimelineEvent, Finding, MitreTechnique

admin.site.register(IncidentType)
admin.site.register(Case)
admin.site.register(EvidenceGuide)
admin.site.register(TimelineEvent)
admin.site.register(Finding)
admin.site.register(MitreTechnique)