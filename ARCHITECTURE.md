
# SourceVerify — System Architecture

## 1. Architecture Overview

SourceVerify is a modular Python command-line prototype that identifies potential inconsistencies across structured legal case-intake documents and presents the findings for human review.

The architecture separates five major responsibilities:

1. Document ingestion and field extraction.
2. Deterministic discrepancy detection.
3. Evidence organization and presentation.
4. Human review and decision recording.
5. Local persistence and report export.

An optional AI assistant may suggest follow-up questions. It does not classify discrepancies, approve information, or make legal decisions.

The prototype uses synthetic documents and is not intended for production legal use.

## 2. Architecture Goals

The design prioritizes:

- Explainable, reproducible discrepancy detection.
- Traceability to original document filenames and line numbers.
- Explicit human authority over review decisions.
- Separation of responsibilities across Python modules.
- Independent automated testing.
- Reliable execution without an AI service.
- Minimal external dependencies for the default workflow.
- Clear boundaries between implemented features and future capabilities.

These priorities align with the problem described in `REQUIREMENTS.md` and the stakeholder feedback documented in `STAKEHOLDER_RESEARCH.md`.

## 3. High-Level Architecture Diagram

```mermaid
flowchart TD
    A["Synthetic Structured Text Documents"]
    B["Document Reader<br/>src/document_reader.py"]
    C["Extracted Fields<br/>Values + Source References"]
    D["Conflict Detector<br/>src/conflict_detector.py"]
    E["Review Report<br/>src/review_report.py"]
    F["Human Review Workbench<br/>src/review_workbench.py"]
    G["Human Reviewer"]
    H["Review Validation<br/>src/human_review.py"]
    I["Review Storage<br/>src/review_storage.py"]
    J["JSON Report Export<br/>src/report_exporter.py"]
    K["Optional AI Assistant<br/>src/ai_review_assistant.py"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
    G --> H
    H --> I
    H --> J
    E -. "Flagged context" .-> K
    K -. "Suggested questions only" .-> F
```

**Diagram interpretation:** Solid arrows represent the primary review workflow. Dashed arrows represent optional AI assistance.

The reviewer, not the AI assistant, determines whether a discrepancy is approved, rejected, or requires follow-up.

`src/main.py` coordinates execution across the components.

## 4. Component Responsibilities

| Component | Python Module | Primary Responsibility |
|---|---|---|
| Document Reader | `src/document_reader.py` | Read structured documents and extract labeled facts |
| Conflict Detector | `src/conflict_detector.py` | Compare values and classify discrepancies |
| Review Report | `src/review_report.py` | Organize findings and supporting evidence |
| Human Review | `src/human_review.py` | Validate and record reviewer decisions |
| Review Workbench | `src/review_workbench.py` | Present findings and collect reviewer input |
| Optional AI Assistant | `src/ai_review_assistant.py` | Suggest follow-up questions when enabled |
| Review Storage | `src/review_storage.py` | Persist local review history |
| Report Exporter | `src/report_exporter.py` | Produce structured JSON output |
| Main Application | `src/main.py` | Coordinate the end-to-end workflow |

### 4.1 Document Reader

**Module:** `src/document_reader.py`

The document reader:

- Reads supported structured UTF-8 text documents.
- Extracts labeled field-value pairs.
- Preserves source filenames and line numbers.
- Handles representative missing-file and invalid-input conditions.

The output provides structured evidence for downstream comparison.

**Related requirements:** FR-01, FR-02, FR-03.

### 4.2 Conflict Detector

**Module:** `src/conflict_detector.py`

The conflict detector compares corresponding fields across documents using deterministic rules.

Supported classifications:

| Classification | Meaning |
|---|---|
| `CONSISTENT` | Corresponding values agree under the supported comparison rules |
| `CONFLICT` | Corresponding known values disagree |
| `MISSING INFORMATION` | A relevant value is absent |
| `UNCERTAIN` | A value explicitly indicates uncertainty |
| `SINGLE SOURCE` | A field is available from only one source |

The detector does not determine which conflicting value is factually correct.

**Related requirements:** FR-04, FR-05.

### 4.3 Review Report

**Module:** `src/review_report.py`

This component:

- Organizes comparison results.
- Identifies findings requiring attention.
- Preserves source evidence.
- Produces structured summaries for the review workflow.

It separates automated detection from the reviewer-facing presentation.

**Related requirement:** FR-06.

### 4.4 Human Review

**Module:** `src/human_review.py`

This component validates review decisions and their supporting information.

Supported decisions:

- `APPROVED`
- `NEEDS FOLLOW-UP`
- `REJECTED`

A reviewer name and explanation are required.

An `APPROVED` decision additionally requires an approved value.

The decision record remains distinct from the automated discrepancy classification.

**Related requirements:** FR-07, FR-08.

### 4.5 Review Workbench

**Module:** `src/review_workbench.py`

The workbench:

- Presents flagged information.
- Displays available source evidence.
- Collects reviewer input.
- Coordinates review actions.
- Displays optional AI-generated follow-up suggestions when available.

It is the primary human interaction layer in the command-line prototype.

**Related requirements:** FR-07, FR-13.

### 4.6 Optional AI Assistant

**Module:** `src/ai_review_assistant.py`

The AI assistant:

- Receives structured discrepancy context.
- Requests follow-up suggestions when enabled and configured.
- Returns suggested questions for reviewer consideration.
- Handles unavailable or missing AI configuration.

The integration uses the OpenAI Responses API.

The AI feature is disabled by default.

It does not:

- Determine whether a discrepancy is legally significant.
- Select the correct source value.
- Approve or reject findings.
- Override reviewer decisions.

Automated AI integration tests used mocked responses. Live model effectiveness has not been established.

**Related requirements:** FR-12, FR-13.

### 4.7 Review Storage

**Module:** `src/review_storage.py`

This component:

- Saves review records.
- Loads existing review history.
- Maintains local JSON-based persistence.

Local JSON storage is suitable for the academic demonstration but is not a secure production database or tamper-resistant audit system.

**Related requirement:** FR-09.

### 4.8 Report Exporter

**Module:** `src/report_exporter.py`

This component exports structured JSON containing:

- Comparison results.
- Discrepancy classifications.
- Available source evidence.
- Human review information.

The output provides an inspectable record of the demonstrated workflow.

**Related requirement:** FR-10.

### 4.9 Main Application

**Module:** `src/main.py`

The main application coordinates:

1. Loading demonstration documents.
2. Extracting and comparing fields.
3. Generating the review report.
4. Presenting the human review workflow.
5. Saving review decisions.
6. Exporting the final report.

Run the prototype with:

```bash
python3 -m src.main
```

**Related requirement:** FR-11.

## 5. End-to-End Data Flow

```mermaid
flowchart TD
    A["Start Application"]
    B["Read Structured Documents"]
    C["Extract Fields and Source References"]
    D["Compare Corresponding Values"]
    E["Classify Results"]
    F{"Finding Requires Review?"}
    G["Present Finding and Evidence"]
    H["Human Reviewer Selects Decision"]
    I{"Decision Input Valid?"}
    J["Request Corrected Input"]
    K["Record Review Decision"]
    L["Save Review History"]
    M["Export JSON Report"]
    N["Complete"]

    A --> B
    B --> C
    C --> D
    D --> E
    E --> F
    F -->|Yes| G
    F -->|No| M
    G --> H
    H --> I
    I -->|No| J
    J --> H
    I -->|Yes| K
    K --> L
    L --> M
    M --> N
```

This diagram illustrates the logical workflow. The command-line implementation processes the supported findings and records review decisions before completing the report.

The core workflow remains operational without AI assistance.

## 6. AI and Human Decision Boundaries

SourceVerify uses a deliberately limited AI-assisted architecture.

| Activity | Responsible Component | AI Authority |
|---|---|---|
| Read structured documents | Document Reader | None |
| Extract labeled facts | Document Reader | None |
| Compare values | Conflict Detector | None |
| Classify discrepancies | Conflict Detector | None |
| Organize evidence | Review Report | None |
| Suggest follow-up questions | Optional AI Assistant | Advisory only |
| Evaluate a flagged finding | Human Reviewer | None |
| Approve, reject, or request follow-up | Human Reviewer | None |
| Validate review input | Human Review Component | None |
| Store decisions | Review Storage | None |
| Export results | Report Exporter | None |

The AI assistant is not an autonomous legal agent.

Its bounded responsibility is generating optional follow-up suggestions for a reviewer.

This design reduces dependence on model-generated judgments and supports explainable, testable behavior.

## 7. Stakeholder Feedback and Architecture Decisions

A phone interview with an anonymous practicing litigation attorney was conducted on December 2, 2026.

The stakeholder described challenges involving inconsistent facts across legal documents and identified accuracy, confidentiality, and false positives as important concerns.

The interview supports the following architectural choices:

| Stakeholder Finding | Architecture Decision |
|---|---|
| Documents may contain conflicting information | Deterministic discrepancy detection |
| Reviewers need to locate original facts | Filename and line-number traceability |
| Inconsistencies require professional judgment | Explicit human review workflow |
| Accuracy and false positives matter | Explainable classifications and review validation |
| Confidentiality is important | Synthetic demonstration data and documented security boundaries |
| Reviewers may need additional questions | Optional advisory AI suggestions |
| Real documents use varied formats | Future PDF and Word ingestion |
| Some discrepancies deserve priority | Future discrepancy prioritization |

These connections explain design rationale. The interview does not constitute a formal evaluation of the implemented software.

## 8. Demonstrated Behavior

The documented end-to-end demonstration used two synthetic files:

- `data/intake_form.txt`
- `data/incident_report.txt`

Six fields were compared.

Three fields were consistent.

Three fields required review:

| Field | Classification | Reason |
|---|---|---|
| Incident Date | `CONFLICT` | Different dates appeared in the documents |
| Injury Description | `MISSING INFORMATION` | One source lacked a value |
| Incident Time | `UNCERTAIN` | One source recorded an unknown time |

A human reviewer recorded three `NEEDS FOLLOW-UP` decisions with explanations.

The application saved the review records and exported a JSON report.

No confidential client documents were used.

## 9. Testing and Validation

The documented automated test command is:

```bash
python3 -m unittest discover -s tests -v
```

The recorded result was:

```text
Ran 45 tests

OK
```

**Recorded outcome:**

- Tests passed: 45
- Failures: 0
- Errors: 0

Testing covered document reading, discrepancy detection, reporting, source traceability, human review, persistence, exporting, and optional AI integration.

AI integration tests used mocked responses rather than live API calls.

These results demonstrate tested prototype behavior. They do not establish production readiness or real-world legal accuracy.

## 10. Security and Privacy Boundaries

The prototype uses synthetic documents and local execution.

It does not currently provide:

- Authentication.
- Role-based access control.
- Encryption for stored case records.
- Production-grade audit logging.
- Secure multiuser access.
- Confidential client-data management.

Real legal records should not be processed using the current prototype.

API credentials must not be committed to the repository.

The optional AI feature should remain disabled when appropriate safeguards and authorization are unavailable.

## 11. Design Alternatives and Tradeoffs

### 11.1 Deterministic Rules vs. AI-Based Classification

**Chosen approach:** Deterministic field comparison.

**Reason:** The supported input is structured, and rule-based comparison is easier to reproduce, explain, and test.

**Tradeoff:** The system cannot reliably interpret arbitrary natural-language contradictions.

### 11.2 Command-Line Interface vs. Web Application

**Chosen approach:** Python command-line interface.

**Reason:** It enables a complete, testable academic workflow without introducing deployment and interface complexity.

**Tradeoff:** It is less accessible to nontechnical legal staff.

### 11.3 Local JSON vs. Database Storage

**Chosen approach:** Local JSON files.

**Reason:** They are easy to inspect and sufficient for demonstrating review history and report export.

**Tradeoff:** They lack the access controls, concurrency support, and integrity guarantees required in production.

### 11.4 Optional AI vs. Required AI

**Chosen approach:** AI-generated suggestions are optional.

**Reason:** The essential workflow must remain usable and verifiable without external AI availability.

**Tradeoff:** The prototype demonstrates only a narrow AI-assisted capability rather than advanced semantic analysis.

## 12. Known Limitations

- Only structured text documents are supported.
- Field extraction depends on labeled input.
- The comparison engine does not independently verify facts.
- Semantic contradictions in arbitrary prose are outside the implemented scope.
- AI integration has not been validated using live model responses.
- The system has not been piloted in a law-office environment.
- Local JSON persistence is not production-grade.
- No formal usability study has been conducted.
- The system does not replace legal judgment.

## 13. Future Architecture Improvements

Potential improvements include:

1. PDF and Word document ingestion.
2. More flexible information extraction.
3. Discrepancy prioritization.
4. A graphical reviewer interface.
5. Authentication and role-based permissions.
6. Secure database-backed persistence.
7. Stronger audit logging.
8. Broader validation datasets.
9. Controlled stakeholder usability testing.
10. Formal security and privacy assessment.

These capabilities remain outside the implemented prototype.

## 14. Architecture Conclusion

SourceVerify demonstrates a modular, human-centered discrepancy review workflow.

Its architecture connects document ingestion, deterministic comparison, source evidence, human review, local persistence, and JSON reporting.

The optional AI assistant is deliberately restricted to advisory follow-up suggestions.

The architecture emphasizes explainability, traceability, testability, and clear boundaries between automated assistance and human judgment.

The implementation is a bounded academic prototype rather than a production legal system.
