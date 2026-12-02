
# SourceVerify

**A Document Inconsistency Review Prototype for Legal Intake Workflows**

SourceVerify is a Python-based academic prototype designed to identify conflicting, missing, and uncertain information across structured law-office intake documents.

The application preserves original evidence, presents discrepancies for human review, records reviewer decisions, and exports a structured JSON report.

**GitHub Repository:** https://github.com/Jakers2919/SourceVerify

## 1. Problem Statement

Legal intake information may be recorded differently across multiple documents.

For example, an intake form may list an incident date as May 12, 2026, while an incident report lists May 14, 2026.

These discrepancies require attention before information can be treated as confirmed.

SourceVerify demonstrates a structured workflow for identifying and reviewing differences while preserving their original sources.

The project has not been evaluated by a law firm or validated using real client records.

## 2. Project Objectives

SourceVerify aims to:

- Read structured case-intake documents.
- Extract labeled field-value pairs.
- Identify conflicting information.
- Detect missing and uncertain information.
- Preserve source filenames and line numbers.
- Present flagged fields for human review.
- Record reviewer decisions and explanations.
- Save review history.
- Export structured JSON reports.
- Optionally suggest follow-up questions using an AI assistant.

The application does not automatically determine which source contains the correct information.

## 3. Technologies

- Python 3.10 or newer
- Python standard library
- unittest testing framework
- JSON for local data storage
- Git and GitHub
- Visual Studio Code

The core application does not require third-party Python packages.

An optional AI assistant uses the OpenAI Responses API when explicitly enabled and configured.

## 4. Project Structure

```text
SourceVerify/
├── data/
│   ├── intake_form.txt
│   └── incident_report.txt
├── docs/
│   ├── FINAL_REPORT_DRAFT.md
│   └── TEST_RESULTS.md
├── src/
│   ├── ai_review_assistant.py
│   ├── conflict_detector.py
│   ├── document_reader.py
│   ├── human_review.py
│   ├── main.py
│   ├── report_exporter.py
│   ├── review_report.py
│   ├── review_storage.py
│   └── review_workbench.py
├── tests/
├── .gitignore
├── AI_DEVELOPMENT_LOG.md
├── ARCHITECTURE.md
├── LICENSE
├── README.md
├── REQUIREMENTS.md
├── STAKEHOLDER_RESEARCH.md
└── requirements.txt
```

The `tests/` directory contains automated tests covering document processing, discrepancy detection, source traceability, human review, report exporting, and optional AI integration.

## 5. Installation

### Prerequisites

Install Python 3.10 or newer and Git.

### Clone the Repository

```bash
git clone https://github.com/Jakers2919/SourceVerify.git
cd SourceVerify
```

### Verify Python

```bash
python3 --version
```

No additional dependencies are required for the default application workflow.

## 6. Running SourceVerify

From the project root directory, run:

```bash
python3 -m src.main
```

The application reads two synthetic demonstration documents:

- `data/intake_form.txt`
- `data/incident_report.txt`

It compares their fields and displays an analysis summary.

When discrepancies are identified, the human review workbench prompts the reviewer to enter a name and examine the flagged evidence.

The reviewer selects one of three decisions:

1. APPROVED
2. NEEDS FOLLOW-UP
3. REJECTED

Every review requires an explanation.

An APPROVED decision also requires an approved value.

The application saves the review decisions and exports a JSON report.

## 7. Demonstration Results

The final end-to-end demonstration analyzed six fields.

| Measurement | Result |
|---|---:|
| Total fields analyzed | 6 |
| Fields requiring review | 3 |
| Consistent fields | 3 |
| Single-source fields | 0 |
| Human review decisions recorded | 3 |

### Detected Discrepancies

**Incident Date — CONFLICT**

- Intake form: May 12, 2026
- Incident report: May 14, 2026

**Injury Description — MISSING INFORMATION**

- Intake form: Empty
- Incident report: Back pain

**Incident Time — UNCERTAIN**

- Intake form: Unknown
- Incident report: 3:30 PM

The demonstration reviewer marked all three discrepancies as NEEDS FOLLOW-UP and recorded explanations.

These results are based entirely on synthetic data.

## 8. Generated Output

SourceVerify generates:

```text
data/review_history.json
data/case_report.json
```

`review_history.json` stores review decisions across local sessions.

`case_report.json` contains the current analysis, original evidence, human review decisions, and summary statistics.

Generated review files are excluded from Git version control.

## 9. Automated Testing

Run the complete test suite:

```bash
python3 -m unittest discover -s tests -v
```

### Final Verified Results

```text
Ran 45 tests

OK
```

- Total tests: 45
- Passed: 45
- Failures: 0
- Errors: 0

The tests cover:

- Document reading
- Missing document handling
- Conflict detection
- Missing and uncertain information
- Consistent and single-source fields
- Source filename and line-number preservation
- Report generation
- Human review validation
- Invalid reviewer input
- Review history persistence
- JSON report exporting
- Optional AI assistant behavior
- AI workbench integration

Optional AI tests use mocked responses rather than live API requests.

See `docs/TEST_RESULTS.md` for additional testing documentation.

## 10. Optional AI Assistant

SourceVerify includes an optional AI-assisted feature that can suggest follow-up questions for flagged information.

The AI feature is disabled by default.

To enable it in a configured environment, set:

```bash
export SOURCEVERIFY_ENABLE_AI=1
```

The feature also requires an OpenAI API key:

```bash
export OPENAI_API_KEY="your-api-key"
```

Then run:

```bash
python3 -m src.main
```

The AI assistant uses the OpenAI Responses API with the configured model.

**Important:** Enabling live API requests may incur charges.

The project was validated using mocked AI responses. No live API evaluation is claimed.

The core discrepancy detection, human review, and JSON export workflow do not require AI access.

Do not commit API keys or other credentials to GitHub.

## 11. System Architecture

SourceVerify follows this processing workflow:

```text
Synthetic Case Documents
          |
          v
    Document Reader
          |
          v
     Candidate Facts
          |
          v
    Conflict Detector
          |
          v
      Review Report
          |
          v
     Human Workbench
          |
          v
    Review Decisions
          |
          +---------------------+
          |                     |
          v                     v
    Review History        JSON Case Report
```

The optional AI assistant can provide suggested follow-up questions during human review.

It does not replace deterministic discrepancy classification or reviewer decisions.

See `ARCHITECTURE.md` for detailed component responsibilities and design decisions.

## 12. Human Oversight

SourceVerify does not automatically resolve contradictory information.

The reviewer examines the original candidate values and their source references before recording a decision.

Each review includes:

- Field name
- Reviewer name
- Decision
- Explanation
- Timestamp
- Approved value, when applicable

This approach keeps consequential review decisions under human control.

## 13. Security and Privacy

SourceVerify is an academic prototype and is not intended for production legal use.

The demonstration uses synthetic documents.

The application does not currently provide:

- User authentication
- Role-based access control
- Encrypted record storage
- Production audit-log protections
- Secure database-backed persistence
- Confidential client-data handling infrastructure

Real client information should not be entered into the current prototype.

## 14. Known Limitations

- Document ingestion supports structured UTF-8 text.
- PDF and Word ingestion are not implemented.
- Field extraction depends on labeled input.
- Comparisons use deterministic normalization rather than semantic understanding.
- Matching values are not independently verified facts.
- The AI assistant is optional and was tested using mocked responses.
- No law-office stakeholder pilot has been completed.
- No measured time savings or error reductions are claimed.

## 15. Future Improvements

Potential improvements include:

- PDF and Word document ingestion
- AI-assisted extraction from unstructured documents
- A graphical user interface
- Secure authentication and reviewer permissions
- Database-backed case management
- Additional discrepancy classifications
- Broader synthetic evaluation
- Direct feedback from legal intake professionals
- Evaluation of AI accuracy and source attribution

These are proposed enhancements, not completed features.

## 16. Supporting Documentation

- `REQUIREMENTS.md` — Functional and nonfunctional requirements
- `ARCHITECTURE.md` — System design and module responsibilities
- `AI_DEVELOPMENT_LOG.md` — AI-assisted development process
- `STAKEHOLDER_RESEARCH.md` — Secondary research and evidence limitations
- `docs/TEST_RESULTS.md` — Testing and validation evidence
- `docs/FINAL_REPORT_DRAFT.md` — Final solution design and implementation report

## 17. Academic Project

Developed for CEN4010 — Principles of Software Engineering at Florida Atlantic University.

The project demonstrates requirements-driven development, modular software design, automated testing, evidence traceability, AI-assisted development, and human oversight.

SourceVerify is a bounded academic prototype, not a production legal case-management system.
