
# SourceVerify

## Document Inconsistency Review Prototype

SourceVerify is a Python-based software engineering prototype designed to help law-office intake staff identify conflicting, missing, and uncertain information across case documents.

The system uses deterministic, rule-based comparisons and requires human review before flagged information can be approved.

## Problem Statement

Law offices may receive intake forms and incident reports containing inconsistent information.

For example, an intake form may list an incident date of May 12, 2026, while an incident report lists May 14, 2026.

If these inconsistencies are overlooked, they may lead to additional follow-up work or inaccurate case records.

SourceVerify demonstrates a structured workflow for detecting and reviewing these discrepancies.

## Features

- Reads structured text documents
- Extracts labeled facts
- Compares information across documents
- Detects conflicting values
- Identifies missing and uncertain information
- Preserves source filenames and line numbers
- Supports human review and approval decisions
- Records reviewer explanations and timestamps
- Saves review history in JSON
- Exports a structured case report
- Includes automated unit tests

## How It Works

1. SourceVerify reads two sample case documents.
2. It extracts labeled facts from each document.
3. A rule-based detector compares corresponding fields.
4. Fields are classified as CONFLICT, MISSING INFORMATION, UNCERTAIN, CONSISTENT, or SINGLE SOURCE.
5. Flagged fields are presented to a human reviewer with their source evidence.
6. The reviewer selects APPROVED, NEEDS FOLLOW-UP, or REJECTED.
7. Review decisions are saved to a history file.
8. A JSON report is generated containing the analysis and review decisions.

## Technology

- Python 3.10+
- Python standard library
- JSON for report and review storage
- unittest for automated testing

No external Python packages are required.

## Running the Application

Open a terminal in the SourceVerify project directory.

Run:

```bash
python3 -m src.main
```

Follow the prompts to review flagged information.

## Running the Tests

Run:

```bash
python3 -m unittest discover -s tests -v
```

The current test suite contains 38 automated tests.

## Sample Documents

The demonstration uses:

- data/intake_form.txt
- data/incident_report.txt

These files contain synthetic case information created for demonstration and testing.

## Generated Files

- data/review_history.json — saved human review decisions
- data/case_report.json — exported case analysis and review report

## Limitations

SourceVerify is an academic prototype, not a production legal case-management system.

The current implementation:

- Supports structured UTF-8 text files, not arbitrary PDF or Word documents
- Uses exact normalized field comparisons rather than semantic AI analysis
- Does not independently verify whether matching facts are true
- Uses local JSON storage rather than a database
- Does not provide authentication or role-based access control
- Has not been validated using real client documents

## Future Improvements

Potential extensions include:

- PDF and Word document ingestion
- AI-assisted information extraction
- A graphical review interface
- Secure database storage
- Reviewer authentication and permissions
- Expanded evaluation with synthetic test cases

## Project Purpose

SourceVerify demonstrates requirements-driven software engineering through modular implementation, automated testing, evidence traceability, and human oversight.

The prototype is intended to support review decisions, not replace professional judgment.
