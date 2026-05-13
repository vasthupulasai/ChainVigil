from django.shortcuts import render, redirect
from .models import Case, IncidentType, EvidenceGuide, TimelineEvent, Finding, Artifact, ChainOfCustody, MitreTechnique
import requests

def case_list(request):
    cases = Case.objects.all()
    return render(request, 'cases/case_list.html', {'cases': cases})


def create_case(request):
    incident_types = IncidentType.objects.all()

    if request.method == "POST":
        case_name = request.POST['case_name']
        description = request.POST['description']
        incident_type = IncidentType.objects.get(id=request.POST['incident_type'])

        Case.objects.create(
            case_name=case_name,
            description=description,
            incident_type=incident_type,
            investigator=request.user
        )

        return redirect('/cases/')

    return render(request, 'cases/create_case.html', {'incident_types': incident_types})

def evidence_guidance(request, case_id):
    case = Case.objects.get(id=case_id)
    guides = EvidenceGuide.objects.filter(incident_type=case.incident_type)

    return render(request, 'cases/evidence.html', {
        'case': case,
        'guides': guides
    })

def timeline_view(request, case_id):
    case = Case.objects.get(id=case_id)
    events = TimelineEvent.objects.filter(case=case).order_by('timestamp')

    graph = "graph TD;\n"

    for i, event in enumerate(events):
        graph += f"E{i}[{event.title}] --> "

    graph = graph.rstrip("--> ")

    return render(request, 'cases/timeline.html', {
        'case': case,
        'events': events,
        'graph': graph
    })

def findings_view(request, case_id):
    case = Case.objects.get(id=case_id)
    techniques = MitreTechnique.objects.all()

    if request.method == "POST":
        finding_text = request.POST['finding']
        root_cause = request.POST['root_cause']
        technique_id = request.POST.get('mitre')

        mitre = None
        if technique_id:
            mitre = MitreTechnique.objects.get(id=technique_id)

        Finding.objects.create(
            case=case,
            finding_text=finding_text,
            root_cause=root_cause,
            mitre_technique=mitre
        )

        return redirect('/cases/')

    findings = Finding.objects.filter(case=case)

    return render(request, 'cases/findings.html', {
        'case': case,
        'findings': findings,
        'techniques': techniques
    })

    

def report_view(request, case_id):
    case = Case.objects.get(id=case_id)

    evidence = EvidenceGuide.objects.filter(incident_type=case.incident_type)
    timeline = TimelineEvent.objects.filter(case=case).order_by('timestamp')
    findings = Finding.objects.filter(case=case)

    return render(request, 'cases/report.html', {
        'case': case,
        'evidence': evidence,
        'timeline': timeline,
        'findings': findings
    })

VT_API_KEY = "92f6853a84fbe2d22e7c4a44f911ccd6adc84440c2f1885b0c5a568111b30f93"

def get_vt_report(file_hash):
    url = f"https://www.virustotal.com/api/v3/files/{file_hash}"
    headers = {
        "x-apikey": VT_API_KEY
    }

    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()
    else:
        return None
    
def upload_artifact(request, case_id):
    case = Case.objects.get(id=case_id)

    if request.method == "POST":
        uploaded_file = request.FILES.get('file')
        hash_value = request.POST.get('hash_value')

        artifact = Artifact(case=case)

        # OPTION 1: File Upload
        if uploaded_file:
            artifact.file = uploaded_file
            artifact.save()

        # OPTION 2: Hash Input
        elif hash_value:
            artifact.md5_hash = hash_value
            artifact.sha256_hash = hash_value
            artifact.save()

        else:
            return HttpResponse("No file or hash provided")

        # Chain of custody
        ChainOfCustody.objects.create(
            artifact=artifact,
            user=request.user,
            action="Uploaded"
        )

        # VirusTotal Integration
        if artifact.sha256_hash:
            vt_data = get_vt_report(artifact.sha256_hash)
            artifact.vt_result = vt_data
            artifact.save()

        return redirect(f'/cases/artifact/{case.id}/')

    return render(request, 'cases/upload_artifact.html', {'case': case})

def artifact_view(request, case_id):
    artifacts = Artifact.objects.filter(case_id=case_id)

    return render(request, 'cases/artifact.html', {
        'artifacts': artifacts
    })

import hashlib

import hashlib

def verify_integrity(request, artifact_id):
    artifact = Artifact.objects.get(id=artifact_id)

    # CASE 1: File exists
    if artifact.file:
        md5 = hashlib.md5()
        sha256 = hashlib.sha256()

        for chunk in artifact.file.chunks():
            md5.update(chunk)
            sha256.update(chunk)

        current_sha256 = sha256.hexdigest()

        return render(request, 'cases/integrity.html', {
            'artifact': artifact,
            'new_hash': current_sha256,
            'status': "VERIFIED" if current_sha256 == artifact.sha256_hash else "TAMPERED"
        })

    # CASE 2: Hash-only
    else:
        return render(request, 'cases/integrity.html', {
            'artifact': artifact,
            'new_hash': "N/A",
            'status': "HASH_ONLY"
        })

def case_dashboard(request, case_id):
    case = Case.objects.get(id=case_id)

    artifact_count = Artifact.objects.filter(case=case).count()
    timeline_count = TimelineEvent.objects.filter(case=case).count()
    findings_count = Finding.objects.filter(case=case).count()

    return render(request, 'cases/dashboard.html', {
        'case': case,
        'artifact_count': artifact_count,
        'timeline_count': timeline_count,
        'findings_count': findings_count
    })

def custody_view(request, case_id):
    logs = ChainOfCustody.objects.filter(artifact__case_id=case_id)

    return render(request, 'cases/custody.html', {
        'logs': logs
    })

from django.template.loader import get_template
from xhtml2pdf import pisa
from django.http import HttpResponse

def generate_pdf(request, case_id):
    case = Case.objects.get(id=case_id)

    evidence = EvidenceGuide.objects.filter(incident_type=case.incident_type)
    timeline = TimelineEvent.objects.filter(case=case)
    findings = Finding.objects.filter(case=case)

    template = get_template('cases/report_pdf.html')

    html = template.render({
        'case': case,
        'evidence': evidence,
        'timeline': timeline,
        'findings': findings
    })

    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="report.pdf"'

    pisa.CreatePDF(html, dest=response)

    return response

def mitre_matrix(request, case_id):
    case = Case.objects.get(id=case_id)
    findings = Finding.objects.filter(case=case)

    # Get used MITRE technique IDs
    used_techniques = [
        f.mitre_technique.technique_id
        for f in findings
        if f.mitre_technique
    ]

    return render(request, 'cases/mitre_matrix.html', {
        'case': case,
        'used_techniques': used_techniques
    })