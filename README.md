
# SourceVerify

**A Document Inconsistency Review Prototype for Legal Intake Workflows**

SourceVerify is a Python command-line prototype that identifies conflicting, missing, and uncertain information across structured legal case-intake documents.

The application preserves source evidence, presents discrepancies for human review, records reviewer decisions, and exports structured JSON reports.

**Project:** CEN4010 — Principles of Software Engineering  
**Institution:** Florida Atlantic University  
**Developer:** Jake Vandergrift  
**Repository:** https://github.com/Jakers2919/SourceVerify

> **Project status:** Working academic prototype. The documented test run passed 45 automated tests. The application has not been deployed or validated for production legal use.

## 1. System Architecture

![SourceVerify system architecture](docs/SourceVerify_Architecture_Diagram.png)

**Figure 1.** SourceVerify's document-processing and human-review architecture. The optional AI assistant suggests follow-up questions but does not determine which information is correct.

The system follows a bounded workflow:

1. Read structured case documents.
2. Extract labeled fields and preserve source references.
3. Compare corresponding values using deterministic rules.
4. Classify conflicting, missing, uncertain, consistent, and single-source information.
5. Present flagged findings for human review.
6. Record reviewer decisions and explanations.
7. Save review history and export a JSON case report.

The optional AI assistant can provide follow-up question suggestions during review. It is disabled by default.

For detailed architecture decisions and component responsibilities, see [ARCHITECTURE.md](ARCHITECTURE.md).

## 2. Problem and Motivation

Legal case-intake information can be recorded differently across forms, incident reports, and other documents.

For example, one document may list an incident date as **May 12, 2026**, while another lists **May 14, 2026**.

A reviewer must recognize the inconsistency, locate the original information, and determine whether clarification is needed.

SourceVerify addresses this problem by organizing discrepancies and preserving the evidence needed for human review.

### Stakeholder Evidence

On December 2, 2026, a phone interview was conducted with an anonymous practicing litigation attorney.

The interview provided qualitative feedback about:

- Inconsistent dates, descriptions, and timelines.
- The need to examine original records.
- The importance of follow-up when information conflicts.
- Accuracy, confidentiality, and false-positive concerns.
- Potential value in a source-traceable review workflow.

This interview supports the relevance of the problem. It was **not** a usability test or endorsement of SourceVerify.

See [STAKEHOLDER_RESEARCH.md](STAKEHOLDER_RESEARCH.md) for the research method, findings, and limitations.

## 3. Project Objectives

SourceVerify is designed to:

- Read supported structured case-intake documents.
- Extract labeled field-value pairs.
- Detect conflicting, missing, and uncertain information.
- Identify consistent and single-source fields.
- Preserve original filenames and line numbers.
- Present findings requiring human review.
- Validate reviewer decisions and explanations.
- Save local review history.
- Export structured JSON reports.
- Optionally suggest follow-up questions using AI.

**SourceVerify does not automatically determine which document contains the correct information.**

## 4. Technologies

| Technology | Purpose |
|---|---|
| Python 3.10+ | Application implementation |
| Python standard library | Core document processing and workflow |
| `unittest` | Automated testing |
| JSON | Local review history and report export |
| Git and GitHub | Version control and repository |
| Visual Studio Code | Development environment |
| OpenAI Responses API | Optional AI-generated follow-up suggestions |

The default workflow does not require third-party Python packages or an API key.

## 5. Project Structure

```text id="i8g55a"
SourceVerify/
├── data/
│   ├── intake_form.txt
│   └── incident_report.txt
├── docs/
│   ├── SourceVerify_Architecture_Diagram.png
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

Generated review files are created locally and excluded from version control.

## 6. Installation and Setup

### Prerequisites

- Python 3.10 or newer.
- Git.
- A terminal.

The project was developed and demonstrated on macOS using Visual Studio Code.

### Clone the Repository

```bash id="f8awsa"
git clone https://github.com/Jakers2919/SourceVerify.git
cd SourceVerify
```

### Verify Python

```bash id="rdslg3"
python3 --version
```

No additional dependencies are required for the default application workflow.

## 7. Run the Prototype

From the project root directory, run:

```bash id="1k3lgn"
python3 -m src.main
```

The application reads the included synthetic documents:

- `data/intake_form.txt`
- `data/incident_report.txt`

It then compares their fields and displays an analysis summary.

When discrepancies are identified, the review workbench prompts the reviewer to enter a name and examine the flagged information.

### Human Review Decisions

The reviewer selects one of three decisions:

| Decision | Meaning |
|---|---|
| `APPROVED` | Record a reviewer-approved value |
| `NEEDS FOLLOW-UP` | Flag information requiring clarification |
| `REJECTED` | Record a rejected finding or value |

Every decision requires a reviewer name and explanation.

An `APPROVED` decision also requires an approved value.

The application saves the review decisions and exports a JSON report.

## 8. Demonstration Results

The documented end-to-end demonstration analyzed six fields across two synthetic documents.

### Analysis Summary

| Measurement | Observed Result |
|---|---:|
| Total fields analyzed | 6 |
| Fields requiring review | 3 |
| Consistent fields | 3 |
| Single-source fields | 0 |
| Human review decisions | 3 |
| Exported case reports | 1 |

### Detected Discrepancies

| Field | Classification | Intake Form | Incident Report |
|---|---|---|---|
| Incident Date | `CONFLICT` | May 12, 2026 | May 14, 2026 |
| Injury Description | `MISSING INFORMATION` | Empty | Back pain |
| Incident Time | `UNCERTAIN` | Unknown | 3:30 PM |

The demonstration reviewer, `Test Reviewer`, recorded three `NEEDS FOLLOW-UP` decisions with explanations.

These results illustrate discrepancy detection and review workflow behavior. They do not establish which source contains the correct facts.

## 9. Generated Output

SourceVerify creates local JSON files:

```text id="gn9aol"
data/review_history.json
data/case_report.json
```

**`review_history.json`** stores completed review records across local sessions.

**`case_report.json`** contains structured analysis results, source evidence, human review information, and summary statistics.

To inspect the exported report, run:

```bash id="ejxb0q"
python3 -m json.tool data/case_report.json
```

Generated output files are excluded from Git version control.

## 10. Automated Testing

Run the full automated test suite from the repository root:

```bash id="6wcykd"
python3 -m unittest discover -s tests -v
```

### Recorded Test Results

```text id="vckh2k"
Ran 45 tests

OK
```

| Metric | Result |
|---|---:|
| Tests | 45 |
| Passed | 45 |
| Failures | 0 |
| Errors | 0 |

The tests cover document processing, discrepancy classification, source traceability, review validation, review history, JSON exporting, and optional AI integration.

The optional AI integration tests use mocked responses rather than live API requests.

These are the results of the documented test execution. They should be reconfirmed before final submission.

See [docs/TEST_RESULTS.md](docs/TEST_RESULTS.md) for detailed validation evidence and limitations.

## 11. Optional AI Assistant

SourceVerify includes an optional AI assistant that can suggest follow-up questions for discrepancies identified by the comparison engine.

The feature is **disabled by default**.

To enable it in a configured environment:

```bash id="b04mvb"
export SOURCEVERIFY_ENABLE_AI=1
export OPENAI_API_KEY="your-api-key"
python3 -m src.main
```

The integration uses the OpenAI Responses API.

**Important:**

- Live API requests may incur charges.
- Never commit API keys or credentials to GitHub.
- The core workflow works without AI.
- AI suggestions do not determine classifications or reviewer decisions.
- The integration was tested using mocked API responses.
- No live AI accuracy or performance evaluation is claimed.

## 12. Human Oversight and Source Traceability

SourceVerify separates automated findings from human decisions.

The comparison engine identifies potential discrepancies and preserves original source references.

A reviewer then examines the evidence and records a decision.

Review information includes:

- Field name.
- Reviewer name.
- Decision.
- Explanation.
- Timestamp.
- Approved value, when applicable.

This approach keeps review decisions under human control and makes the results easier to inspect.

## 13. Requirements and Design Decisions

The prototype is documented through:

- **13 functional requirements (FR-01 through FR-13).**
- **9 nonfunctional requirements (NFR-01 through NFR-09).**
- A modular architecture with distinct component responsibilities.
- Automated tests and a reproducible local demonstration.

Major design decisions include:

| Decision | Rationale |
|---|---|
| Deterministic comparison rules | Reproducible, testable classifications |
| Source filename and line-number preservation | Evidence traceability |
| Required human review | Prevent automatic acceptance of conflicting facts |
| Optional AI suggestions | Support follow-up without delegating decisions |
| Local JSON persistence | Simple academic prototype and inspectable output |
| Synthetic demonstration data | Avoid confidential client information |

See [REQUIREMENTS.md](REQUIREMENTS.md) and [ARCHITECTURE.md](ARCHITECTURE.md) for detailed analysis.

## 14. Security, Privacy, and Limitations

SourceVerify is an academic prototype and is not intended for production legal use.

The demonstration uses synthetic documents.

The current application does not implement:

- PDF or Word document ingestion.
- Extraction from arbitrary unstructured documents.
- User authentication or role-based permissions.
- Encrypted record storage.
- Production audit-log protections.
- Secure database-backed case management.
- Production confidential-client-data handling.
- Real-world legal accuracy benchmarking.

The optional AI assistant has not been evaluated using live API calls.

No law-office pilot or measured time savings are claimed.

**Do not enter real confidential client information into the current prototype.**

## 15. Future Improvements

Potential enhancements include:

- PDF and Word ingestion.
- Extraction from unstructured documents.
- A graphical review interface.
- Discrepancy prioritization.
- Secure authentication and reviewer permissions.
- Database-backed case management.
- Additional automated testing.
- Controlled usability studies.
- Broader stakeholder interviews.
- Live AI evaluation with appropriate safeguards.

These are proposed improvements, not implemented features.

## 16. Supporting Documentation

| Document | Purpose |
|---|---|
| [REQUIREMENTS.md](REQUIREMENTS.md) | Functional and nonfunctional requirements |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Architecture and design decisions |
| [STAKEHOLDER_RESEARCH.md](STAKEHOLDER_RESEARCH.md) | Stakeholder interview and supporting research |
| [AI_DEVELOPMENT_LOG.md](AI_DEVELOPMENT_LOG.md) | AI-assisted development and verification |
| [docs/TEST_RESULTS.md](docs/TEST_RESULTS.md) | Automated testing and validation evidence |
| [docs/FINAL_REPORT_DRAFT.md](docs/FINAL_REPORT_DRAFT.md) | Final solution design report draft |

## 17. Academic Project

Developed for CEN4010 — Principles of Software Engineering at Florida Atlantic University.

SourceVerify demonstrates requirements-driven development, modular software design, automated testing, source traceability, responsible AI-assisted development, and human oversight.

The result is a bounded academic prototype rather than a production legal case-management system.
