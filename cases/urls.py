from django.urls import path
from . import views

urlpatterns = [
    path('', views.case_list, name='case_list'),
    path('create/', views.create_case, name='create_case'),
    path('evidence/<int:case_id>/', views.evidence_guidance, name='evidence'),
    path('timeline/<int:case_id>/', views.timeline_view, name='timeline'),
    path('findings/<int:case_id>/', views.findings_view, name='findings'),
    path('report/<int:case_id>/', views.report_view, name='report'),
    path('upload-artifact/<int:case_id>/', views.upload_artifact),
    path('artifact/<int:case_id>/', views.artifact_view),
    path('verify/<int:artifact_id>/', views.verify_integrity),
    path('dashboard/<int:case_id>/', views.case_dashboard),
    path('custody/<int:case_id>/', views.custody_view),
    path('report-pdf/<int:case_id>/', views.generate_pdf),
    path('mitre/<int:case_id>/', views.mitre_matrix),
]