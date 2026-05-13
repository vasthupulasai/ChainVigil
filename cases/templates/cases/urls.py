from django.urls import path
from . import views

urlpatterns = [
    path('', views.case_list, name='case_list'),

    # Create Case
    path('create/', views.create_case, name='create_case'),

    # Evidence
    path('evidence/<int:case_id>/', views.evidence_view, name='evidence'),

    # Timeline
    path('timeline/<int:case_id>/', views.timeline_view, name='timeline'),

    # Findings
    path('findings/<int:case_id>/', views.findings_view, name='findings'),

    # Report
    path('report/<int:case_id>/', views.generate_report, name='generate_report'),
]