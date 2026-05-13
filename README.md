````markdown
# ChainVigil

## Structured Digital Forensic Investigation System for Software Supply Chain Incidents

ChainVigil is a PG-level cybersecurity and digital forensics project designed to support structured investigation of software supply chain incidents. The system helps investigators organize evidence, analyze artifacts, reconstruct timelines, map attacker techniques using MITRE ATT&CK, and generate forensic reports.

---

## Project Overview

Software supply chain attacks are becoming increasingly complex and difficult to investigate due to distributed evidence, unstructured workflows, and lack of proper documentation. ChainVigil addresses this challenge by providing a centralized investigation platform for DFIR (Digital Forensics and Incident Response) workflows.

The project focuses on investigation and forensic analysis rather than real-time detection.

---

## Key Features

- Case Management
- Evidence Guidance
- Artifact Upload and Analysis
- MD5 & SHA256 Hash Generation
- Integrity Verification
- VirusTotal API Integration
- Timeline Reconstruction using Mermaid.js
- MITRE ATT&CK Technique Mapping
- Chain of Custody Tracking
- Dashboard Summary
- PDF Report Generation
- Search and Filter Functionality
- SOC-style Dark UI

---

## Technology Stack

| Component | Technology |
|----------|-------------|
| Backend | Django |
| Database | PostgreSQL |
| Frontend | HTML, CSS |
| Threat Intelligence | VirusTotal API |
| Timeline Visualization | Mermaid.js |

---

## System Workflow

```text
Case Creation
      ↓
Evidence Collection
      ↓
Artifact Upload & Hashing
      ↓
Threat Intelligence Enrichment
      ↓
Timeline Reconstruction
      ↓
MITRE ATT&CK Mapping
      ↓
Findings & Root Cause Analysis
      ↓
Report Generation
````

---

## Modules

### 1. Case Management

Allows investigators to create and manage investigation cases.

### 2. Evidence Guidance

Provides structured evidence collection guidance based on incident type.

### 3. Artifact Analysis

Supports file upload and hash-based artifact analysis with integrity verification.

### 4. Timeline Reconstruction

Visualizes investigation events in chronological order.

### 5. MITRE ATT&CK Mapping

Maps findings to known attacker techniques.

### 6. Report Generation

Generates structured forensic investigation reports in PDF format.

---

## Real-World Relevance

ChainVigil can support:

* DFIR Teams
* SOC Analysts
* Incident Response Teams
* Software Security Investigations
* Supply Chain Attack Analysis

Examples of relevant attacks:

* SolarWinds Attack
* Codecov Attack
* CCleaner Attack
* npm Dependency Attacks

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/ChainVigil.git
cd ChainVigil
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

### Install Requirements

```bash
pip install -r requirements.txt
```

### Configure Database

Update PostgreSQL credentials in:

```text
chainvigil/settings.py
```

### Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Start Server

```bash
python manage.py runserver
```

---

## Future Enhancements

* SIEM Integration
* Automated Evidence Collection
* AI-based Investigation Assistance
* Real-time Alert Handling
* Advanced Correlation Engine
* Multi-source Log Integration

---

## Limitations

* No real-time threat detection
* Manual investigation workflow
* Limited automation
* Dependent on external API availability

---

## Academic Information

**Project Title:**
ChainVigil: A Structured Digital Forensic Investigation System for Software Supply Chain Incidents

**Domain:**
Cybersecurity / Digital Forensics / DFIR

**Project Type:**
PG-Level Academic Project

---

## License

This project is licensed under the MIT License.

---

## Author

Purnasai
M.Sc Digital Forensics and Information Security

```
```
