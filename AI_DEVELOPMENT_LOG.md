
# SourceVerify — AI-Assisted Development Log

## 1. Project Overview

**Project:** SourceVerify  
**Course:** CEN4010 — Principles of Software Engineering  
**Developer:** Jake Vandergrift  
**Repository:** https://github.com/Jakers2919/SourceVerify

SourceVerify is a Python-based academic prototype designed to identify and organize discrepancies across structured legal case-intake documents.

The application compares corresponding information, identifies conflicts and incomplete details, preserves source references, supports human review, and exports structured reports.

AI assistance was used during project planning, implementation, debugging, testing, architecture design, and documentation.

The developer remained responsible for executing the software, reviewing outputs, checking requirements, interpreting test results, and maintaining the repository.

This document distinguishes AI-assisted development activities from the optional AI functionality included within the prototype.

## 2. AI Tools and Their Roles

### 2.1 ChatGPT — Development Assistance

ChatGPT supported:

- Project planning and scope definition.
- Problem and stakeholder analysis.
- Functional and nonfunctional requirements.
- Architecture design and diagrams.
- Python implementation and revisions.
- Debugging and troubleshooting.
- Automated test development.
- Git and GitHub workflow guidance.
- Documentation and final report preparation.
- Identification of limitations and future improvements.

Generated code, diagrams, and documentation were treated as proposed work requiring inspection and verification.

AI-generated descriptions were not accepted as independent evidence that the software worked.

### 2.2 Optional OpenAI API Integration

SourceVerify also includes an optional AI assistant within the application.

Its purpose is to suggest follow-up questions about discrepancies already identified by deterministic comparison rules.

The integration is disabled by default.

When explicitly enabled and configured, it can use the OpenAI Responses API.

The optional assistant does not:

- Determine which source contains the correct information.
- Approve or reject discrepancies.
- Replace the human reviewer.
- Produce authoritative legal conclusions.

Integration testing used mocked responses.

No live API effectiveness evaluation or measured AI accuracy is claimed.

## 3. Development Process

### Phase 1 — Initial Problem Definition

The project began with a proposed legal intake scenario involving inconsistent information across multiple documents.

AI assistance helped refine the problem statement and define a manageable prototype.

The initial scope emphasized:

1. Detecting contradictory or incomplete information.
2. Preserving references to original evidence.
3. Requiring human review.
4. Producing an inspectable report.

Public legal-industry sources provided initial secondary research.

At this stage, the project had not yet completed a direct stakeholder interview.

### Phase 2 — Requirements and Architecture

AI assistance supported the development of functional requirements, nonfunctional requirements, and a modular Python architecture.

The design separated:

- Document ingestion and field extraction.
- Discrepancy detection.
- Review report generation.
- Human review.
- Review history.
- JSON report export.
- Optional AI assistance.

The modular approach was selected to improve testability, maintainability, and traceability.

The final requirements and architecture are documented in:

- `REQUIREMENTS.md`
- `ARCHITECTURE.md`

### Phase 3 — Core Implementation

AI-assisted development supported the creation and revision of Python modules for structured document processing.

The implemented system:

- Reads labeled text documents.
- Extracts field-value pairs.
- Preserves source filenames and line numbers.
- Compares corresponding values.
- Classifies comparison results using defined rules.

Supported classifications:

- `CONFLICT`
- `MISSING INFORMATION`
- `UNCERTAIN`
- `CONSISTENT`
- `SINGLE SOURCE`

A key design choice was to use deterministic comparison rather than ask an AI model to determine whether source facts were correct.

This makes the supported behavior easier to reproduce and test.

### Phase 4 — Human Review Workflow

AI assistance supported development of the interactive review workflow.

The system presents flagged information and allows a reviewer to record one of three decisions:

- `APPROVED`
- `NEEDS FOLLOW-UP`
- `REJECTED`

Reviewer names and explanations are required.

An `APPROVED` decision additionally requires an approved value.

These requirements preserve a distinction between automated findings and human decisions.

### Phase 5 — Persistence and Reporting

The prototype was extended to support:

- Local JSON-based review history.
- Structured JSON report export.
- Source evidence in exported results.
- Human review information in exported results.

Generated review files are excluded from Git version control.

This approach supports a reproducible local demonstration but is not intended for production legal records.

### Phase 6 — Optional AI Assistant

An optional AI assistant was added to suggest follow-up questions for flagged discrepancies.

The integration uses the OpenAI Responses API when enabled and configured.

The feature is disabled by default.

The core workflow remains usable without an API key or live AI service.

The integration was tested using mocked responses rather than live API calls.

This testing verifies supported integration behavior but does not establish the quality of real model-generated suggestions.

### Phase 7 — Automated Testing and Debugging

AI assistance supported the development and refinement of automated tests using Python's `unittest` framework.

The test suite covers:

- Document reading.
- Field extraction.
- Discrepancy detection.
- Classification behavior.
- Source traceability.
- Review report generation.
- Reviewer input validation.
- Review history.
- JSON exporting.
- Optional AI behavior.
- Workbench integration.

Tests were executed locally, and terminal output was used to verify results.

The documented final test run reported 45 passing tests.

### Phase 8 — Documentation and Repository Preparation

AI assistance supported preparation and revision of:

- `README.md`
- `REQUIREMENTS.md`
- `ARCHITECTURE.md`
- `STAKEHOLDER_RESEARCH.md`
- `AI_DEVELOPMENT_LOG.md`
- `docs/TEST_RESULTS.md`
- `docs/FINAL_REPORT_DRAFT.md`

Git was used to record changes, and the repository was published to GitHub.

Documentation was revised to distinguish implemented functionality, test evidence, limitations, and future improvements.

### Phase 9 — Stakeholder Interview and Requirements Refinement

On December 2, 2026, a phone interview was conducted with an anonymous practicing litigation attorney.

The interview took place after the initial prototype had been developed.

The stakeholder discussed:

- Reviewing information across legal documents.
- Identifying inconsistent dates, timelines, and descriptions.
- Checking supporting records and following up when facts disagree.
- Problems caused by overlooked inconsistencies.
- Potential usefulness of discrepancy flagging.
- Concerns involving accuracy, confidentiality, and false positives.
- Possible future improvements such as PDF and Word support.

The feedback was used to refine the project's documentation and explain the rationale for existing design decisions.

The interview did not constitute a formal usability test or live evaluation of the application.

Detailed findings are documented in `STAKEHOLDER_RESEARCH.md`.

### Phase 10 — Architecture Documentation Refinement

Following the stakeholder interview, the requirements and architecture documentation were revised to strengthen traceability.

The updated architecture documentation identifies:

- Major software components.
- The primary data flow.
- Human review responsibilities.
- The limited role of optional AI.
- Security and privacy boundaries.
- Design alternatives and tradeoffs.

An AI-assisted visual architecture diagram was also created and added to:

`docs/SourceVerify_Architecture_Diagram.png`

The diagram is intended to communicate the documented architecture. Its components and connections must be checked against the implementation before final submission.

## 4. Validation Evidence

### 4.1 Automated Tests

The documented test command is:

```bash
python3 -m unittest discover -s tests -v
```

Recorded result:

```text
Ran 45 tests

OK
```

**Recorded outcome:**

- Total tests: 45
- Passed: 45
- Failures: 0
- Errors: 0

The tests cover the supported document-processing, discrepancy-detection, review, persistence, reporting, and optional AI integration behavior.

These results describe the recorded test execution and should be reconfirmed before submission.

They do not establish production readiness.

### 4.2 End-to-End Demonstration

The application was executed using:

```bash
python3 -m src.main
```

The demonstration used two synthetic documents:

- `data/intake_form.txt`
- `data/incident_report.txt`

Six fields were analyzed.

Three fields were consistent, and three required review.

| Field | Classification | Observed Values |
|---|---|---|
| Incident Date | `CONFLICT` | May 12, 2026 versus May 14, 2026 |
| Injury Description | `MISSING INFORMATION` | Empty value versus Back pain |
| Incident Time | `UNCERTAIN` | Unknown versus 3:30 PM |

A human reviewer recorded three `NEEDS FOLLOW-UP` decisions with explanations.

The application saved review history and generated a JSON report.

No real client information was used.

### 4.3 Optional AI Integration Testing

The optional AI assistant was tested using mocked API responses.

Testing covered configuration handling, response processing, and integration with the human review workflow.

No live API performance, reliability, or accuracy claims are made.

### 4.4 Stakeholder Evidence

The December 2, 2026 phone interview provided qualitative feedback about the underlying legal document review problem.

It supports the relevance of source traceability, human oversight, and attention to accuracy and confidentiality.

It does not verify the software's technical performance.

Stakeholder evidence and software test evidence are therefore reported separately.

## 5. Human Evaluation of AI-Assisted Work

AI-assisted outputs were evaluated using the available project requirements and observed application behavior.

The development process included:

1. Reviewing proposed implementation changes.
2. Running automated tests.
3. Inspecting terminal output.
4. Troubleshooting implementation and execution problems.
5. Checking source references in comparison results.
6. Testing reviewer input validation.
7. Inspecting exported JSON reports.
8. Checking Git status and repository synchronization.
9. Revising documentation to reflect implemented behavior.

The purpose of these activities was to determine whether AI-assisted suggestions produced usable, verifiable project results.

Passing tests and successful demonstrations were treated as evidence for specific implemented behaviors, not as proof that the entire system was correct.

### Examples of Design Decisions

| Decision | Reason | Verification or Limitation |
|---|---|---|
| Use deterministic discrepancy detection | Easier to explain and reproduce | Covered by comparison and classification tests |
| Require human review | Preserve professional decision authority | Review input validation tests |
| Preserve filenames and line numbers | Enable source investigation | Source traceability tests |
| Keep AI optional | Avoid dependence on an external model | AI-disabled and missing-configuration tests |
| Use synthetic documents | Avoid confidential client data during demonstration | Demonstration uses synthetic files |
| Use local JSON persistence | Keep the prototype simple and inspectable | Storage and export tests; not production-grade |

These decisions describe the implemented design. They are not claims that a production legal workflow has been validated.

## 6. Responsible AI Use

### 6.1 Human Authority

SourceVerify does not automatically determine which document is correct.

A human reviewer remains responsible for decisions about flagged information.

### 6.2 Explainability

Core discrepancy detection uses defined comparison rules.

The optional AI assistant does not control the classifications.

### 6.3 Source Traceability

The system preserves source filenames and line numbers so reviewers can locate the original evidence.

### 6.4 Privacy

The demonstration uses synthetic case documents rather than confidential client records.

Production privacy and security controls are not implemented.

### 6.5 Optional AI Functionality

The AI assistant is disabled by default.

The primary workflow does not depend on AI-generated output.

### 6.6 Verification of Generated Material

AI-assisted code, diagrams, and documentation require review before submission.

A diagram or written explanation must match the implemented system.

Generated text must not be used to invent stakeholder responses, test results, or completed features.

### 6.7 Honest Evidence Reporting

The project distinguishes:

- Implemented functionality.
- Automated test results.
- Mocked AI integration tests.
- Stakeholder interview feedback.
- Proposed future improvements.
- Unvalidated real-world use.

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
- The stakeholder interview involved one legal professional and was not a software usability study.

These limitations are documented rather than presented as completed capabilities.

## 8. Future Development

Potential future improvements include:

- PDF and Word ingestion.
- Unstructured document extraction.
- Discrepancy prioritization.
- A graphical review interface.
- Secure authentication and access controls.
- Database-backed case management.
- Expanded automated testing.
- Additional stakeholder interviews.
- Controlled usability evaluations.
- Live AI evaluation with appropriate safeguards.

These improvements are outside the implemented prototype.

## 9. Final Reflection

AI assistance supported SourceVerify's development through planning, code generation, debugging, testing, architecture design, and documentation.

The project demonstrates why AI-generated suggestions require verification through execution, testing, and inspection.

A direct stakeholder interview provided additional context for evaluating the problem and explaining the design.

SourceVerify combines deterministic discrepancy detection, source traceability, human review, and optional AI-generated follow-up suggestions.

The documented result is a bounded academic prototype with 45 passing automated tests and a demonstrated end-to-end workflow.

The developer remains responsible for the implementation, evidence, and submitted project materials.
