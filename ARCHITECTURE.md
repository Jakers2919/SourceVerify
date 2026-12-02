
# SourceVerify — System Architecture

## 1. Architecture Overview

SourceVerify is a modular Python prototype designed to detect and review discrepancies between structured legal intake documents.

The system uses deterministic comparison rules to identify potential inconsistencies, preserves source references, and requires human review before a discrepancy is considered resolved.

An optional AI assistant can suggest follow-up questions, but it does not make final review decisions.

The architecture separates document processing, discrepancy detection, review management, data storage, and report generation.

## 2. Architecture Goals

The system was designed to support:

- Clear separation of responsibilities
- Explainable discrepancy detection
- Source traceability
- Human oversight
- Testable components
- Reproducible execution
- Minimal external dependencies
- Future extensibility

The implementation prioritizes a reliable, bounded prototype rather than a production-ready legal platform.

## 3. System Architecture Diagram

```text
                  SOURCEVERIFY
                       |
                       v
              Synthetic Documents
                       |
                       v
                Document Reader
                       |
                       v
                 Extracted Facts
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
              +--------+--------+
              |                 |
              v                 v
       Human Decisions     Optional AI
              |            Suggestions
              |                 |
              +--------+--------+
                       |
                       v
                 Review Storage
                       |
                       v
                  JSON Export
```

The optional AI assistant supports the reviewer by suggesting follow-up questions.

It does not change discrepancy classifications or automatically approve information.

## 4. Component Responsibilities

### 4.1 Document Reader

**File:** `src/document_reader.py`

Responsibilities:

- Read structured text documents.
- Extract labeled field-value pairs.
- Preserve original source filenames.
- Preserve line numbers.
- Handle missing documents and invalid input conditions.

The document reader provides the evidence used by downstream components.

### 4.2 Conflict Detector

**File:** `src/conflict_detector.py`

Responsibilities:

- Compare extracted values across documents.
- Normalize values where appropriate.
- Identify discrepancies.
- Assign deterministic classifications.

Supported classifications:

- CONFLICT
- MISSING INFORMATION
- UNCERTAIN
- CONSISTENT
- SINGLE SOURCE

The conflict detector does not independently verify which document contains the correct information.

### 4.3 Review Report

**File:** `src/review_report.py`

Responsibilities:

- Organize comparison results.
- Group information requiring attention.
- Preserve supporting evidence.
- Generate structured summaries for review.

This component connects discrepancy detection with the human review workflow.

### 4.4 Human Review

**File:** `src/human_review.py`

Responsibilities:

- Validate reviewer information.
- Record reviewer decisions.
- Require explanations.
- Validate approved values when applicable.
- Preserve review timestamps.

Supported decisions:

- APPROVED
- NEEDS FOLLOW-UP
- REJECTED

Human decisions remain separate from automatically generated discrepancy classifications.

### 4.5 Review Workbench

**File:** `src/review_workbench.py`

Responsibilities:

- Present flagged information to the reviewer.
- Display source evidence.
- Collect reviewer input.
- Coordinate the review process.
- Integrate optional AI suggestions.

The workbench provides the main human interaction layer.

### 4.6 Optional AI Assistant

**File:** `src/ai_review_assistant.py`

Responsibilities:

- Receive structured discrepancy context.
- Request follow-up suggestions when enabled.
- Return suggested questions for reviewer consideration.
- Handle missing or unavailable AI configuration.

The assistant is disabled by default.

The integration uses the OpenAI Responses API with a configured model.

Testing used mocked AI responses rather than live API calls.

The AI assistant is advisory and does not replace human review.

### 4.7 Review Storage

**File:** `src/review_storage.py`

Responsibilities:

- Save human review records.
- Load existing review history.
- Maintain local JSON-based persistence.
- Support review history retrieval.

The storage implementation is suitable for a local academic demonstration.

It is not a secure production database.

### 4.8 Report Exporter

**File:** `src/report_exporter.py`

Responsibilities:

- Export analysis results.
- Include discrepancy evidence.
- Include human review decisions.
- Generate structured JSON output.

The exported report supports inspection of the demonstrated workflow.

### 4.9 Main Application

**File:** `src/main.py`

Responsibilities:

- Coordinate application execution.
- Load the demonstration documents.
- Run discrepancy detection.
- Present the review workflow.
- Save review decisions.
- Export the final report.

Run the application using:

```bash
python3 -m src.main
```

## 5. End-to-End Data Flow

The application follows these stages:

1. Read the two structured source documents.
2. Extract labeled information and source references.
3. Compare corresponding field values.
4. Classify the comparison results.
5. Identify fields requiring review.
6. Display evidence to the reviewer.
7. Optionally provide AI-generated follow-up suggestions.
8. Record human review decisions and explanations.
9. Save review history.
10. Export a JSON report.

This workflow preserves the distinction between automated detection and human judgment.

## 6. Demonstrated Behavior

The final demonstration processed two synthetic case documents.

Six fields were analyzed.

Three fields were consistent.

Three fields required human review:

| Field | Classification | Reason |
|---|---|---|
| Incident Date | CONFLICT | Different dates |
| Injury Description | MISSING INFORMATION | One source lacked a value |
| Incident Time | UNCERTAIN | One source recorded an unknown time |

The reviewer marked all three discrepancies as NEEDS FOLLOW-UP and provided explanations.

The system saved the review decisions and exported a JSON report.

No real client information was used.

## 7. Design Decisions and Rationale

### Deterministic Discrepancy Detection

The core comparison process uses defined rules rather than relying on an AI model to decide whether values match.

This makes the results reproducible and easier to validate.

### Human Authority

The system does not automatically resolve discrepancies.

A reviewer must examine the evidence and record a decision.

This design is intended to reduce the risk of treating uncertain information as confirmed.

### Source Traceability

The application preserves source filenames and line numbers.

This allows reviewers to inspect where the compared information originated.

### Modular Components

Document processing, comparison, review, storage, and exporting are implemented in separate modules.

This supports independent testing and future maintenance.

### Optional AI Assistance

AI-generated follow-up questions are supplementary.

The application remains functional when AI is disabled or unavailable.

### JSON-Based Storage

JSON provides a simple, inspectable output format for the academic prototype.

A production deployment would require stronger persistence and security controls.

## 8. Testing and Validation

The project was validated through automated unit tests and interactive end-to-end execution.

Final verified test command:

```bash
python3 -m unittest discover -s tests -v
```

Final observed result:

```text
Ran 45 tests

OK
```

- Tests passed: 45
- Failures: 0
- Errors: 0

Testing covered document reading, discrepancy detection, report generation, source traceability, human review, persistence, exporting, and optional AI integration.

The AI integration was tested with mocked responses.

The successful automated tests do not establish production readiness or real-world legal accuracy.

## 9. Security and Privacy Boundaries

The prototype uses synthetic documents and local execution.

It does not currently implement:

- Authentication
- Role-based authorization
- Encryption for stored case records
- Production-grade audit logging
- Secure multiuser access
- Confidential client-data management

Real legal records should not be processed using the current prototype.

API credentials must not be stored in the repository.

## 10. Known Limitations

- Only structured text documents are supported.
- Field extraction depends on predefined labels.
- The comparison engine does not perform semantic fact verification.
- AI integration has not been validated with live API responses.
- The system has not been piloted with legal professionals.
- Local JSON persistence is not designed for production use.
- The application does not replace legal judgment.

## 11. Future Architecture Improvements

Potential improvements include:

- PDF and Word document ingestion
- More flexible information extraction
- A graphical user interface
- Secure authentication and access controls
- Database-backed persistence
- Improved audit logging
- Broader test datasets
- Stakeholder evaluation
- Formal security and privacy review

These capabilities remain outside the current implemented scope.

## 12. Architecture Conclusion

SourceVerify demonstrates a modular, human-centered discrepancy review workflow.

The architecture connects document ingestion, deterministic comparison, source evidence, human review, persistence, and reporting.

Its design emphasizes explainability, traceability, testability, and clear boundaries between automated assistance and human decision-making.

The implementation represents a bounded academic prototype rather than a production legal system.
