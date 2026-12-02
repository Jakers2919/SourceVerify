
# SourceVerify — AI-Assisted Development Log

## 1. Project Overview

**Project:** SourceVerify  
**Course:** CEN4010 — Principles of Software Engineering  
**Developer:** Jake Vandergrift  
**Repository:** https://github.com/Jakers2919/SourceVerify

SourceVerify is a Python-based academic prototype designed to identify and organize discrepancies between structured legal intake documents.

The application compares source information, identifies conflicts, preserves evidence references, supports human review, and exports structured reports.

AI assistance was used throughout the software development process to support planning, implementation, debugging, testing, and documentation.

The developer remained responsible for reviewing the proposed implementation, executing tests, evaluating results, and maintaining the project repository.

## 2. AI Tools and Their Roles

### ChatGPT

ChatGPT was used to assist with:

- Project planning and scope definition
- Software requirements
- Architecture design
- Python implementation
- Debugging and troubleshooting
- Automated test development
- Git and GitHub workflow guidance
- Documentation and report preparation
- Identifying limitations and future improvements

AI-generated suggestions were treated as development candidates rather than independently verified results.

### Optional OpenAI API Integration

SourceVerify also includes an optional AI assistant within the prototype.

The assistant can suggest follow-up questions for discrepancies identified by the deterministic comparison system.

This functionality is disabled by default.

The integration was tested using mocked API responses.

No live API evaluation or measured AI accuracy is claimed.

## 3. Development Process

### Phase 1 — Problem Definition

The project began with a proposed legal intake workflow involving inconsistent information across multiple documents.

AI assistance helped refine the problem statement, identify intended stakeholders, and define a focused prototype.

The resulting scope emphasized discrepancy detection and human review rather than automatic legal decision-making.

Publicly available industry information was used as secondary context.

No direct stakeholder interviews or law-office pilots were completed.

### Phase 2 — Requirements and Architecture

AI assistance supported the development of functional requirements, nonfunctional requirements, and a modular architecture.

The architecture separated:

- Document reading
- Discrepancy detection
- Report generation
- Human review
- Review history
- JSON exporting
- Optional AI assistance

The modular structure was selected to support maintainability, testing, and traceability.

### Phase 3 — Core Implementation

AI-assisted development supported the creation and revision of Python modules for processing structured text documents.

The implementation extracts labeled information, preserves source references, and compares corresponding fields.

The comparison system uses deterministic rules rather than relying on an AI model to decide which source is correct.

The supported classifications are:

- CONFLICT
- MISSING INFORMATION
- UNCERTAIN
- CONSISTENT
- SINGLE SOURCE

### Phase 4 — Human Review Workflow

AI assistance supported implementation of the interactive review workflow.

The application allows a reviewer to inspect flagged information and record one of three decisions:

- APPROVED
- NEEDS FOLLOW-UP
- REJECTED

Reviewer names and explanations are required.

Approved decisions also require an approved value.

These controls help distinguish automatically detected discrepancies from human decisions.

### Phase 5 — Persistence and Reporting

The implementation was extended to support local JSON-based review history and report exporting.

The exported report includes analysis results, source evidence, and human review information.

Generated review files are excluded from Git version control.

The persistence approach is appropriate for a local academic demonstration but is not intended for production legal records.

### Phase 6 — Optional AI Assistant

An optional AI assistant was added to suggest follow-up questions for flagged information.

The integration uses the OpenAI Responses API when enabled and configured.

The feature is disabled by default.

The core review workflow remains functional without API access.

The integration was tested using mocked responses to avoid unnecessary API requests and charges.

The assistant does not automatically resolve discrepancies or approve information.

### Phase 7 — Automated Testing

AI assistance supported the development and refinement of automated tests using Python's unittest framework.

The tests cover:

- Document reading
- Discrepancy detection
- Classification behavior
- Source traceability
- Report generation
- Reviewer input validation
- Review history
- JSON exporting
- Optional AI behavior
- Workbench integration

Tests were executed locally to verify the implementation.

### Phase 8 — Documentation and Repository Preparation

AI assistance supported preparation and revision of:

- README.md
- REQUIREMENTS.md
- ARCHITECTURE.md
- STAKEHOLDER_RESEARCH.md
- docs/TEST_RESULTS.md
- docs/FINAL_REPORT_DRAFT.md

Git was used to maintain the project repository and record implementation and documentation changes.

The repository was published to GitHub.

## 4. Validation Evidence

### Automated Tests

The final verified test command was:

```bash
python3 -m unittest discover -s tests -v
```

Observed result:

```text
Ran 45 tests

OK
```

**Results:**

- Total tests: 45
- Passed: 45
- Failures: 0
- Errors: 0

These results demonstrate that the implemented behaviors passed the available automated tests.

They do not establish production readiness.

### End-to-End Demonstration

The application was executed using:

```bash
python3 -m src.main
```

The demonstration used two synthetic documents.

Six fields were analyzed.

Three fields were consistent, and three required review.

The identified discrepancies were:

| Field | Classification | Evidence |
|---|---|---|
| Incident Date | CONFLICT | May 12, 2026 versus May 14, 2026 |
| Injury Description | MISSING INFORMATION | Empty value versus Back pain |
| Incident Time | UNCERTAIN | Unknown versus 3:30 PM |

The reviewer recorded three NEEDS FOLLOW-UP decisions with explanations.

The application saved review history and generated a JSON report.

### AI Integration Testing

The optional AI assistant was tested using mocked API responses.

Testing included AI configuration handling, response processing, and integration with the human review workflow.

No live API performance, reliability, or accuracy claims are made.

## 5. Human Review of AI-Assisted Work

The development process included reviewing AI-generated suggestions against the intended requirements and observed application behavior.

Validation activities included:

- Running automated tests
- Checking terminal output
- Correcting implementation and execution issues
- Verifying source traceability
- Testing reviewer input validation
- Inspecting exported JSON reports
- Confirming Git repository synchronization
- Revising documentation to reflect the implemented prototype

AI-generated content was not treated as proof of correctness.

Observed application behavior and test results were used as the basis for validation claims.

## 6. Responsible AI Use

Several safeguards were incorporated into the project.

### Human Authority

The system does not automatically determine which document is correct.

Reviewers remain responsible for decisions about flagged information.

### Explainability

The core discrepancy detection process uses defined comparison rules.

### Source Traceability

The application preserves source filenames and line numbers so reviewers can inspect original evidence.

### Privacy

The demonstration uses synthetic case documents rather than confidential client records.

### Optional AI Functionality

The AI assistant is disabled by default.

The primary workflow does not depend on AI-generated output.

### Honest Validation Claims

The project distinguishes between:

- Implemented functionality
- Automated test results
- Mocked AI integration tests
- Proposed future improvements
- Unvalidated real-world use

## 7. Known Limitations

The current prototype has several limitations:

- Structured text documents are required.
- PDF and Word ingestion are not implemented.
- Field extraction relies on labeled information.
- The comparison engine does not independently verify factual accuracy.
- The optional AI assistant has not been evaluated through live API calls.
- No real-law-office pilot has been completed.
- No measured time savings or error reductions are claimed.
- Production authentication, encryption, and database controls are not implemented.

These limitations are documented rather than presented as completed capabilities.

## 8. Future Development

Potential future improvements include:

- PDF and Word ingestion
- Unstructured document extraction
- A graphical review interface
- Secure authentication and access controls
- Database-backed case management
- Expanded automated testing
- Real stakeholder interviews
- Controlled usability evaluations
- Live AI evaluation with appropriate safeguards

These improvements are outside the implemented prototype.

## 9. Final Reflection

AI assistance helped accelerate the development of SourceVerify by supporting implementation planning, code generation, testing, debugging, and documentation.

The project also demonstrated why AI-generated suggestions require verification.

A working prototype must be evaluated through actual execution, automated tests, inspection of outputs, and clear documentation of limitations.

SourceVerify combines deterministic discrepancy detection with human review and optional AI-assisted follow-up suggestions.

The final result is a bounded academic prototype with 45 passing automated tests and a demonstrated end-to-end workflow.

The developer remains responsible for the implementation, evidence, and submitted project materials.
