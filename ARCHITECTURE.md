
# SourceVerify — System Architecture

## 1. Overview

SourceVerify is a modular Python prototype that identifies
inconsistent information across structured law-office intake
documents and supports human review.

The system uses deterministic rules rather than artificial
intelligence to classify extracted facts.

## 2. Architecture

SourceVerify follows a sequential processing workflow:

1. Document ingestion
2. Fact extraction
3. Conflict detection
4. Review report generation
5. Human review
6. Review history storage
7. JSON report export

## 3. System Workflow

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
          +--------------------+
          |                    |
          v                    v
    Review History        JSON Case Report
```

## 4. Component Responsibilities

### document_reader.py

- Reads structured UTF-8 text documents
- Extracts field-value pairs
- Preserves source document names
- Records original line numbers

### conflict_detector.py

- Groups candidate facts by field
- Normalizes values for comparison
- Detects conflicts, missing information, and uncertainty
- Classifies matching and single-source information

### review_report.py

- Organizes classification results
- Separates flagged and non-flagged fields
- Preserves evidence traceability

### human_review.py

- Defines human review decisions
- Validates reviewer input
- Records explanations and timestamps

### review_workbench.py

- Displays flagged fields and their evidence
- Collects human review decisions
- Requires explanations
- Saves completed reviews

### review_storage.py

- Stores review decisions in JSON
- Loads existing review history

### report_exporter.py

- Combines analysis results and review decisions
- Generates summary statistics
- Exports a structured JSON report

### main.py

- Coordinates the complete application workflow

## 5. Data Flow

The document reader creates CandidateFact records containing:

- Field name
- Extracted value
- Source document
- Source line number

The conflict detector compares records with matching field names.

The report generator organizes the results for human review.

The review workbench collects decisions, which are stored
and included in the exported report.

## 6. Classification Rules

| Classification | Condition |
|---|---|
| CONFLICT | Multiple different known values |
| MISSING INFORMATION | At least one empty value |
| UNCERTAIN | At least one recognized uncertainty value |
| CONSISTENT | Multiple matching known values |
| SINGLE SOURCE | One known value |

Missing information and uncertainty are checked before
ordinary value conflicts.

## 7. Human Oversight

SourceVerify does not automatically resolve contradictory facts.

A reviewer must examine flagged evidence and choose:

- APPROVED
- NEEDS FOLLOW-UP
- REJECTED

An approved decision requires an approved value.

Every decision requires a reviewer name and explanation.

## 8. Testing Strategy

The project uses Python's unittest framework.

The current test suite contains 38 tests covering:

- Conflict classification
- Document parsing
- Source traceability
- Report generation
- Human review validation
- Review history storage
- Interactive review
- JSON report export

## 9. Security and Limitations

SourceVerify currently uses synthetic data only.

The prototype does not include:

- Authentication
- Role-based authorization
- Encryption of stored records
- Database-backed persistence
- Production audit-log protections
- PDF or Word document ingestion

These capabilities would require additional engineering
before use with real client information.

## 10. Design Rationale

The modular architecture separates document ingestion,
analysis, human review, persistence, and reporting.

This makes individual components easier to test,
maintain, and extend.

The system prioritizes explainable rules, source
traceability, and human oversight.
