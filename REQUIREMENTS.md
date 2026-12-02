
# SourceVerify — Software Requirements

## 1. Project Purpose

SourceVerify is a Python-based software engineering prototype designed to help law-office intake staff identify conflicting, missing, and uncertain information across structured case documents.

The system supports human review rather than automatically determining which information is correct.

An optional AI assistant can suggest neutral follow-up questions about flagged discrepancies. These suggestions are advisory and do not replace human decisions.

## 2. Problem Statement

Case intake information may be recorded differently across multiple documents.

For example, an intake form may list an incident date of May 12, 2026, while an incident report lists May 14, 2026.

Without a structured comparison process, staff may overlook inconsistencies or spend additional time locating their sources.

SourceVerify demonstrates a workflow for identifying discrepancies, preserving evidence, and recording human review decisions.

The problem is informed by secondary research and requirements analysis. No direct stakeholder interview or law-office pilot has been completed.

## 3. Intended Users

### Primary User: Intake Specialist

The intake specialist reviews flagged information, examines source evidence, considers optional AI-generated follow-up suggestions, and records decisions.

### Secondary User: Supervising Attorney

A supervising attorney may use the exported report to understand unresolved discrepancies and review recorded decisions.

The current prototype does not implement separate user roles or permissions.

## 4. Functional Requirements

| ID | Requirement | Implementation | Verification |
|---|---|---|---|
| FR-01 | Read structured text documents | `document_reader.py` | `test_document_reader.py` |
| FR-02 | Extract labeled field-value pairs | `document_reader.py` | `test_document_reader.py` |
| FR-03 | Preserve source filenames and line numbers | `document_reader.py` | `test_source_traceability.py` |
| FR-04 | Detect conflicting values | `conflict_detector.py` | `test_conflict_detector.py` |
| FR-05 | Identify missing and uncertain values | `conflict_detector.py` | `test_conflict_detector.py` |
| FR-06 | Classify consistent and single-source fields | `conflict_detector.py` | `test_conflict_detector.py` |
| FR-07 | Generate a structured review report | `review_report.py` | `test_review_report.py` |
| FR-08 | Display flagged evidence to a reviewer | `review_workbench.py` | `test_review_workbench.py`, manual demonstration |
| FR-09 | Record human review decisions | `human_review.py` | `test_human_review.py` |
| FR-10 | Require reviewer identity and explanation | `human_review.py` | `test_human_review.py` |
| FR-11 | Save and load review history | `review_storage.py` | `test_review_storage.py` |
| FR-12 | Export analysis and review decisions to JSON | `report_exporter.py` | `test_report_exporter.py` |
| FR-13 | Preserve evidence line numbers in exported reports | `report_exporter.py` | `test_source_traceability.py` |
| FR-14 | Keep AI assistance disabled unless explicitly enabled | `ai_review_assistant.py` | `test_ai_review_assistant.py` |
| FR-15 | Generate an optional neutral follow-up question from flagged evidence | `ai_review_assistant.py` | Mocked API tests in `test_ai_review_assistant.py` |
| FR-16 | Display available AI suggestions in the human review workbench | `review_workbench.py` | `test_ai_workbench_integration.py` |
| FR-17 | Continue human review when AI is unavailable | `ai_review_assistant.py`, `review_workbench.py` | Automated tests and missing-key demonstration |
| FR-18 | Preserve human decision-making authority when AI is enabled | `human_review.py`, `review_workbench.py` | `test_ai_workbench_integration.py`, manual workflow |

### AI Requirement Boundaries

FR-15 and FR-16 have been validated with simulated API responses.

A live AI-generated suggestion has not been evaluated.

The AI assistant must not automatically approve, reject, or change source evidence.

## 5. Nonfunctional Requirements

### NFR-01: Explainability

The system shall use documented deterministic rules for classifying extracted facts.

### NFR-02: Traceability

Each extracted fact shall retain its source document name and original line number.

### NFR-03: Testability

Core processing components shall be independently testable using Python's unittest framework.

The optional AI component shall support mocked testing without requiring live API calls.

### NFR-04: Data Integrity

The system shall preserve original candidate values rather than silently replacing conflicting information.

### NFR-05: Human Oversight

The system shall require an explicit human decision before a flagged value is considered approved.

AI suggestions shall remain advisory.

### NFR-06: Portability

The prototype shall run with Python 3.10 or newer without third-party Python packages.

### NFR-07: AI Availability

The core document review workflow shall remain functional when the optional AI assistant is disabled or unavailable.

### NFR-08: AI Configuration

The AI feature shall require explicit activation using `SOURCEVERIFY_ENABLE_AI=1`.

When enabled, it shall require an `OPENAI_API_KEY` to make live API requests.

### NFR-09: Privacy Awareness

The prototype shall use synthetic demonstration data.

The optional AI request shall use `store: false`, while recognizing that this setting alone does not establish complete confidentiality or production privacy compliance.

### NFR-10: Maintainability

Document reading, discrepancy detection, AI assistance, human review, persistence, and reporting shall remain separate modules.

## 6. Example Acceptance Scenarios

### Scenario A: Conflicting Incident Dates

**Given:**

- An intake form containing "Incident Date: May 12, 2026"
- An incident report containing "Incident Date: May 14, 2026"

**When:**

- SourceVerify reads and analyzes both documents

**Then:**

1. The incident date is classified as CONFLICT.
2. Both candidate values are retained.
3. Each value is associated with its source document and line number.
4. The discrepancy appears in the human review workbench.
5. A reviewer can record a decision and explanation.
6. The final JSON report includes the evidence and recorded decision.

**Status:** Validated using synthetic documents and automated tests.

### Scenario B: Optional AI Follow-Up Suggestion

**Given:**

- A flagged discrepancy
- AI assistance enabled
- A simulated successful API response

**When:**

- The human review workbench requests an AI suggestion

**Then:**

1. The assistant receives the flagged field and source evidence.
2. A neutral follow-up question is returned.
3. The question appears in the review workbench.
4. The reviewer retains control of the final decision.

**Status:** Validated using mocked API responses.

Live model behavior has not been evaluated.

### Scenario C: AI Unavailable

**Given:**

- AI assistance enabled
- No valid API key available

**When:**

- SourceVerify attempts to request an AI suggestion

**Then:**

1. The application displays an AI-unavailable message.
2. No AI suggestion is returned.
3. The reviewer can continue reviewing flagged evidence.
4. The application can complete the workflow and export its report.

**Status:** Validated through automated tests and a manual missing-key demonstration.

## 7. Verification Evidence

The prototype has successfully demonstrated:

- Six analyzed fields
- Three fields requiring human review
- Three consistent fields
- Three recorded review decisions during the demonstrated session
- Source-document and line-number traceability
- Successful JSON report generation
- 45 passing automated tests
- Five AI assistant tests using mocked responses
- Two AI-workbench integration tests using mocked responses
- Graceful continuation when the AI API key is missing

The latest verified automated test execution reported:

```text id="ej6s4x"
Ran 45 tests in 0.025s

OK
```

All tests used synthetic data.

No live OpenAI API request was performed during the documented validation.

Additional validation details are available in `docs/TEST_RESULTS.md`.

## 8. Scope and Constraints

### Included

- Structured text ingestion
- Rule-based discrepancy comparison
- Classification of conflicts, missing information, and uncertainty
- Source traceability
- Human review and decision recording
- JSON persistence
- Structured report export
- Optional AI-assisted follow-up questions
- AI failure handling
- Automated testing

### Excluded

- Real client documents
- PDF and Word document parsing
- AI-based document extraction
- AI-based discrepancy classification
- Automatic legal determinations
- User authentication
- Role-based authorization
- Secure production storage
- Production deployment
- Stakeholder usability testing
- Live AI quality evaluation

The optional AI assistant generates follow-up suggestions only. It does not replace deterministic discrepancy detection.

## 9. Future Requirements

Potential future enhancements include:

- Support for PDF, Word, and scanned documents
- AI-assisted extraction from unstructured documents
- Secure user authentication
- Database-backed case records
- Role-based reviewer permissions
- A graphical user interface
- Larger-scale evaluation using synthetic cases
- Authorized stakeholder usability testing
- Live AI response quality and reliability evaluation
- Security and privacy assessment before any real-client deployment

These are proposed enhancements, not implemented features.

## 10. Requirements Validation Conclusion

SourceVerify implements the core requirements for document comparison, source traceability, human review, and report export.

The optional AI assistant extends the workflow by providing advisory follow-up suggestions without changing the deterministic classification process.

The 45 passing automated tests and end-to-end demonstrations support the prototype's behavior within its tested scope.

Further evaluation is necessary before the system could be considered suitable for real law-office use.
