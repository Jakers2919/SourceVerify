
# SourceVerify

## AI-Assisted Document Inconsistency Review Prototype

SourceVerify is a Python-based software engineering prototype designed to help law-office intake staff identify conflicting, missing, and uncertain information across case documents.

The application uses deterministic, rule-based comparisons to identify discrepancies, preserves the original source evidence, and requires a human reviewer to make decisions.

An optional AI assistant can suggest neutral follow-up questions about flagged information. AI suggestions are advisory only and never replace human judgment.

**Project:** FAU CEN4010 — Principles of Software Engineering

**GitHub Repository:** https://github.com/Jakers2919/SourceVerify

## Problem Statement

Law-office intake staff may receive multiple documents containing inconsistent or incomplete information.

For example, an intake form may list an incident date of May 12, 2026, while an incident report lists May 14, 2026.

If these differences are overlooked, staff may need additional follow-up or risk carrying inaccurate information into case records.

SourceVerify demonstrates a structured process for identifying discrepancies, preserving evidence, and recording human review decisions.

The intended primary users are legal intake staff. Attorneys are secondary stakeholders who may rely on reviewed information.

The problem is informed by secondary research and requirements analysis. No direct stakeholder interview or law-office pilot has been completed.

## Features

- Reads structured UTF-8 text documents
- Extracts labeled facts from documents
- Compares corresponding information across sources
- Detects conflicting values
- Identifies missing and uncertain information
- Preserves source filenames and line numbers
- Presents flagged fields for human review
- Supports APPROVED, NEEDS FOLLOW-UP, and REJECTED decisions
- Requires reviewer identification and explanations
- Records review decisions and timestamps
- Saves review history in JSON
- Exports a structured case report
- Includes an optional AI-assisted follow-up question feature
- Continues functioning when the AI assistant is unavailable
- Includes 45 automated tests

## How It Works

1. SourceVerify reads two synthetic case documents.
2. The document reader extracts labeled fields and source references.
3. A deterministic detector compares corresponding values.
4. Fields are classified as CONFLICT, MISSING INFORMATION, UNCERTAIN, CONSISTENT, or SINGLE SOURCE.
5. Fields requiring review are displayed with their source filenames, values, and line numbers.
6. If AI is enabled and available, an optional follow-up question may be displayed.
7. A human reviewer selects APPROVED, NEEDS FOLLOW-UP, or REJECTED and provides an explanation.
8. The decision is saved to local review history.
9. A structured JSON report is exported.

AI does not determine whether the underlying facts are correct.

## Technology

- Python 3.10+
- Python standard library
- JSON for review history and report storage
- unittest for automated testing
- Optional OpenAI Responses API integration

No external Python packages are required for the current implementation.

The optional AI integration uses Python's standard-library HTTP functionality.

## Running the Application

### Requirements

- Python 3.10 or newer
- A terminal
- The SourceVerify project files

An OpenAI API key is not required for the standard workflow.

### Standard Demonstration

Open a terminal in the SourceVerify project directory.

Run:

```bash
python3 -m src.main
```

Follow the prompts to review flagged information.

For each flagged field, enter a reviewer name, select a decision, and provide an explanation.

If you select APPROVED, you must also enter an approved value.

The application will save the review decisions and export a JSON report.

### Expected Sample Results

The included synthetic documents produce:

| Measurement | Result |
|---|---:|
| Total fields analyzed | 6 |
| Fields requiring review | 3 |
| Matching fields | 3 |
| Single-source fields | 0 |

The three flagged issues are:

1. Incident date — conflicting dates across documents
2. Injury description — missing information in one document
3. Incident time — an uncertain value in one document

The reviewer must decide how to handle these issues.

## Optional AI Review Assistant

SourceVerify includes an optional AI assistant implemented in:

`src/ai_review_assistant.py`

The assistant is designed to generate one neutral follow-up question about a flagged discrepancy.

It receives the flagged field name, discrepancy status, and source evidence.

The AI assistant does not perform discrepancy classification, approve information, reject information, or make legal decisions.

### AI Disabled by Default

The standard command:

```bash
python3 -m src.main
```

runs without AI suggestions unless AI has been explicitly enabled in the environment.

### Enabling the AI Assistant

To enable the optional integration on macOS or Linux, set the required environment variables in your terminal:

```bash
export SOURCEVERIFY_ENABLE_AI=1
```

```bash
export OPENAI_API_KEY="YOUR_API_KEY"
```

Then run:

```bash
python3 -m src.main
```

Replace `YOUR_API_KEY` with your own valid API key.

Do not commit API keys to GitHub or include them in screenshots, reports, or submitted files.

A live API request may incur usage charges.

The implementation is configured to use the `gpt-4.1-mini` model through the OpenAI Responses API.

### AI Unavailable Demonstration

To demonstrate that SourceVerify continues working without an API key, run:

```bash
SOURCEVERIFY_ENABLE_AI=1 OPENAI_API_KEY= python3 -m src.main
```

The application displays:

```text
AI assistant unavailable: OPENAI_API_KEY is missing.
```

The reviewer can still complete the normal workflow and export the report.

### AI Validation Status

The AI integration has been tested using mocked API responses.

These tests verify:

- AI is disabled by default.
- Missing API credentials are handled.
- Synthetic evidence is included in the API request.
- Simulated successful responses produce suggestions.
- Empty responses are handled.
- Simulated suggestions appear in the review workbench.
- Human review continues without an AI suggestion.

**No live OpenAI API request was performed during the documented validation.**

The tests do not establish the quality or accuracy of real AI-generated suggestions.

## Running the Automated Tests

From the project directory, run:

```bash
python3 -m unittest discover -s tests -v
```

Latest verified result:

```text
Ran 45 tests in 0.025s

OK
```

**45 tests passed, 0 failures.**

The suite covers document reading, discrepancy detection, human review, review storage, report export, source traceability, optional AI behavior, and AI-workbench integration.

Detailed validation evidence is available in:

`docs/TEST_RESULTS.md`

## Sample Documents

The demonstration uses:

- `data/intake_form.txt`
- `data/incident_report.txt`

These files contain synthetic information created for testing and demonstration.

No real client documents were used.

## Generated Files

Running the application produces or updates:

- `data/review_history.json` — locally saved human review decisions
- `data/case_report.json` — exported analysis and review report

These generated files are excluded from Git version control.

Repeated demonstrations may increase the accumulated number of saved review records.

## Project Documentation

Additional project documentation includes:

- `REQUIREMENTS.md` — project requirements
- `ARCHITECTURE.md` — system architecture and components
- `STAKEHOLDER_RESEARCH.md` — stakeholder problem and research
- `AI_DEVELOPMENT_LOG.md` — AI-assisted development documentation
- `docs/TEST_RESULTS.md` — automated and end-to-end validation evidence

## Human Oversight and Safety

SourceVerify is designed as a human-in-the-loop prototype.

The system:

- Preserves evidence from original documents.
- Identifies discrepancies without automatically resolving them.
- Requires a reviewer to enter decisions.
- Treats AI suggestions as advisory.
- Does not provide legal advice.
- Does not independently determine which source is correct.

The optional AI feature should not be used with confidential client information without appropriate authorization, privacy safeguards, and security review.

The implementation has not undergone a production security or privacy audit.

## Limitations

SourceVerify is an academic prototype, not a production legal case-management system.

Current limitations include:

- Supports structured text documents, not arbitrary PDF, Word, or scanned files
- Uses deterministic comparisons rather than semantic AI discrepancy detection
- Does not independently verify whether matching information is true
- Uses local JSON files instead of a secure production database
- Does not provide authentication or role-based access control
- Has not been tested with real client documents
- Has not undergone a law-office pilot or stakeholder usability study
- Has not been evaluated for production security or performance
- Has not validated live AI-generated suggestions
- Is not intended to make legal decisions

## Future Improvements

Potential improvements include:

- PDF and Word document ingestion
- AI-assisted extraction from less-structured documents
- A graphical review interface
- Secure database storage
- Reviewer authentication and permissions
- Expanded synthetic evaluation datasets
- Authorized stakeholder usability testing
- Live AI evaluation with appropriate privacy controls
- More comprehensive security and reliability testing

## Project Purpose

SourceVerify demonstrates requirements-driven software engineering through modular implementation, automated testing, source traceability, optional AI integration, and human oversight.

The prototype is intended to support review decisions, not replace professional judgment.

## License

This project includes an MIT License. See `LICENSE` for details.
