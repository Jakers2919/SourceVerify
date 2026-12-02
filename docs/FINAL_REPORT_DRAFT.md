
# SourceVerify
## Final Solution Design and Implementation Report

**Course:** CEN4010 — Principles of Software Engineering  
**University:** Florida Atlantic University  
**Student:** Jake Vandergrift  
**Date:** December 2026  
**GitHub Repository:** https://github.com/Jakers2919/SourceVerify

---

## 1. Executive Summary

SourceVerify is a Python-based software prototype designed to help law-office intake staff identify inconsistent, missing, and uncertain information across case-related documents.

The project addresses a specific problem: information recorded in separate intake documents may disagree, and those discrepancies may be overlooked during manual review.

SourceVerify demonstrates a structured approach to identifying these issues while preserving the original evidence and requiring human judgment.

The implemented system reads structured text documents, extracts labeled facts, compares corresponding information, identifies discrepancies, and presents flagged fields to a human reviewer. The reviewer records a decision and explanation, and the application exports a structured JSON report.

An optional AI review assistant can also suggest neutral follow-up questions for flagged discrepancies. The AI feature does not determine which source is correct or replace human review.

The prototype was validated using synthetic documents and Python's unittest framework. All 45 automated tests passed. In the end-to-end demonstration, the system analyzed six fields, flagged three for review, recorded three human decisions, and generated a JSON report.

The project demonstrates modular software design, requirements traceability, explainable analysis, AI-assisted development, automated testing, and human oversight.

## 2. Problem Definition

### 2.1 Problem Background

Law-office intake workflows may involve collecting information from multiple documents, including client intake forms and incident reports.

Information in these documents may be inconsistent or incomplete.

For example, a client intake form might record an incident date as May 12, 2026, while a separate incident report records May 14, 2026.

Without a systematic comparison process, staff may need to locate and compare information manually.

An overlooked discrepancy could require additional follow-up or contribute to inaccurate case records.

### 2.2 Specific Problem Addressed

SourceVerify focuses on identifying contradictions, missing information, and uncertain values across structured case-intake documents.

The prototype is intended to support document review, not automate legal judgment.

Its central question is:

**Can a lightweight software tool identify discrepancies between intake documents, preserve the supporting evidence, and help a human reviewer document the appropriate next step?**

### 2.3 Intended Stakeholders

The primary intended users are law-office intake specialists and legal assistants responsible for reviewing incoming case information.

Secondary intended users are attorneys who may need to understand unresolved discrepancies and examine recorded review decisions.

These are proposed users, not confirmed participants in a pilot study.

### 2.4 Research and Evidence

The project used publicly available secondary research to understand relevant legal-industry workflows.

Holland & Knight LLP's litigation practice provides an example of a legal environment involving complex case-related documentation.

The publicly documented professional background of litigation partner James P. Chivilo provides additional context involving litigation, claims, and document management.

These sources establish relevant professional context. They do not demonstrate that Holland & Knight, James P. Chivilo, or another law firm requested, endorsed, or evaluated SourceVerify.

No direct stakeholder interview, formal law-office partnership, or real-world pilot was conducted.

Accordingly, the project demonstrates technical feasibility within a synthetic test environment rather than verified market demand or measured operational improvement.

### 2.5 Project Objectives

SourceVerify was designed to:

1. Extract labeled information from structured text documents.
2. Identify conflicting, missing, and uncertain values.
3. Preserve source filenames and original line numbers.
4. Present flagged information for human review.
5. Require reviewer identification and explanations.
6. Store review decisions and export structured results.
7. Provide an optional AI-generated follow-up question without automating legal decisions.
8. Validate implemented behavior through automated tests and a reproducible demonstration.

## 3. Software Requirements

### 3.1 Requirements Engineering Approach

SourceVerify's requirements were derived from the identified legal-intake discrepancy problem, the intended reviewer workflow, and the capabilities selected for the academic prototype.

The requirements prioritize explainability, source traceability, human oversight, and testability.

Because no direct stakeholder interview or pilot was conducted, these requirements represent a proposed solution design rather than formally validated stakeholder requirements.

### 3.2 Functional Requirements

| ID | Requirement |
|---|---|
| FR-01 | Read structured text documents |
| FR-02 | Extract labeled field-value pairs |
| FR-03 | Preserve source filenames and line numbers |
| FR-04 | Detect conflicting values |
| FR-05 | Identify missing and uncertain information |
| FR-06 | Classify consistent and single-source information |
| FR-07 | Generate a structured discrepancy report |
| FR-08 | Display flagged evidence for human review |
| FR-09 | Record human review decisions |
| FR-10 | Require reviewer identification and explanations |
| FR-11 | Save and retrieve review history |
| FR-12 | Export structured analysis and review results to JSON |
| FR-13 | Preserve source evidence in exported reports |
| FR-14 | Provide an optional AI follow-up question assistant |
| FR-15 | Keep the AI assistant disabled by default |
| FR-16 | Continue the core workflow when AI is unavailable |
| FR-17 | Prevent AI suggestions from automatically resolving discrepancies |
| FR-18 | Support automated testing of AI integration using simulated responses |

The detailed requirements and their implementation and verification mappings are documented in `REQUIREMENTS.md`.

### 3.3 Nonfunctional Requirements

**Explainability:** Discrepancy classifications must follow documented deterministic rules.

**Traceability:** Extracted facts must retain source document names and original line numbers.

**Data Integrity:** Conflicting source values must remain available for inspection rather than being silently overwritten.

**Human Oversight:** A reviewer must explicitly decide how flagged information should be handled.

**Testability:** Core components must support automated unit testing.

**Portability:** The prototype must run locally using Python and its standard library.

**Resilience:** Failure of the optional AI assistant must not prevent deterministic analysis or human review.

**Privacy:** Testing must use synthetic information rather than confidential client records.

### 3.4 Project Scope

The implemented prototype includes structured text ingestion, rule-based comparison, evidence traceability, interactive human review, JSON persistence, report export, and optional AI-assisted follow-up questions.

The prototype does not include PDF or Word ingestion, production authentication, secure multiuser storage, a graphical interface, or automated legal determinations.

### 3.5 Acceptance Criteria

The primary acceptance scenario uses two synthetic documents with different incident dates.

The system must classify the dates as conflicting, retain both values and their source references, display the discrepancy to a reviewer, record a human decision, and include the result in the exported report.

Additional acceptance scenarios verify that a mocked AI response can provide a follow-up suggestion and that a missing API key does not prevent the normal review process.

## 4. System Architecture and Design

### 4.1 Architectural Approach

SourceVerify uses a modular Python architecture.

The system separates document ingestion, discrepancy classification, report generation, human review, persistence, and optional AI assistance.

This separation makes components easier to test independently and allows the core workflow to operate without an external AI service.

### 4.2 System Workflow

The primary processing sequence is:

1. Read synthetic intake documents.
2. Extract labeled facts and source references.
3. Compare corresponding fields using deterministic rules.
4. Generate classifications and identify flagged information.
5. Present flagged evidence to the human review workbench.
6. Optionally request an AI-generated follow-up question.
7. Collect reviewer decisions and explanations.
8. Save review history.
9. Export the completed case report as JSON.

The optional AI feature supports the review stage but does not replace any required human decision.

### 4.3 Component Design

| Component | Responsibility |
|---|---|
| `document_reader.py` | Extracts labeled facts and preserves source information |
| `conflict_detector.py` | Classifies matching, conflicting, missing, and uncertain information |
| `review_report.py` | Organizes analysis results and identifies fields requiring review |
| `human_review.py` | Defines and validates reviewer decisions |
| `review_workbench.py` | Presents evidence and collects human review input |
| `ai_review_assistant.py` | Optionally generates a neutral follow-up question |
| `review_storage.py` | Stores and retrieves review history |
| `report_exporter.py` | Generates structured JSON reports |
| `main.py` | Coordinates the application workflow |

### 4.4 Discrepancy Classification

SourceVerify uses five classification categories.

| Classification | Meaning |
|---|---|
| CONFLICT | Multiple different known values are present |
| MISSING INFORMATION | A required comparison contains an empty value |
| UNCERTAIN | A value indicates uncertainty, such as "Unknown" |
| CONSISTENT | Corresponding known values match |
| SINGLE SOURCE | Information is available from only one source |

The classifications identify conditions requiring attention. They do not independently establish which facts are true.

### 4.5 Source Traceability

Each extracted fact retains its field name, value, source filename, and original line number.

Source references remain associated with the evidence through discrepancy analysis and report generation.

This allows reviewers to inspect the underlying information rather than relying exclusively on a summary.

### 4.6 Human Review Design

The review workbench displays flagged information and asks the reviewer to choose one of three decisions:

- APPROVED
- NEEDS FOLLOW-UP
- REJECTED

The application requires reviewer identification and an explanation.

An approved decision also requires an approved value.

These controls ensure that the prototype does not automatically resolve contradictory information.

### 4.7 Optional AI Integration

SourceVerify includes an optional AI assistant implemented using the OpenAI Responses API.

The assistant is designed to suggest a short, neutral follow-up question based on a flagged discrepancy and its source evidence.

The feature is disabled by default and requires an explicit configuration setting.

A live request additionally requires an API key.

If the AI assistant is unavailable, the application continues with its deterministic analysis and human review workflow.

The AI assistant does not classify discrepancies, approve evidence, determine legal outcomes, or replace reviewer judgment.

During project validation, AI behavior was tested using mocked responses. No live OpenAI API request was performed.

### 4.8 Design Rationale

The architecture intentionally keeps deterministic analysis separate from generative AI assistance.

This design supports predictable classifications, independent unit testing, and graceful operation when external AI services are unavailable.

It also limits the AI assistant to a supporting role while preserving human authority over review decisions.


## 5. Implementation

### 5.1 Development Environment

SourceVerify was implemented in Python using Visual Studio Code on macOS.

The project uses Python's standard library for document processing, discrepancy detection, local JSON storage, and automated testing.

Git and GitHub were used for version control and source-code management.

The implementation was developed incrementally, with individual components tested before additional functionality was introduced.

### 5.2 Document Processing

The document reader processes structured UTF-8 text files containing labeled field-value pairs.

For each extracted field, the application records the original value, source document, and line number.

The demonstration uses two synthetic files:

- `data/intake_form.txt`
- `data/incident_report.txt`

These documents contain deliberately inconsistent information for testing purposes.

### 5.3 Discrepancy Detection

The conflict detector groups corresponding fields and compares their normalized values.

It identifies conflicting, missing, uncertain, consistent, and single-source information.

The detector does not attempt to determine which conflicting value is factually correct.

Instead, flagged results are forwarded to the human review workbench.

### 5.4 Human Review and Decision Storage

The review workbench presents flagged fields alongside their source evidence.

The reviewer enters a name, selects a decision, and provides an explanation.

Review decisions are validated and saved with timestamps.

The system maintains review history using local JSON storage.

### 5.5 Report Generation

After the review process, SourceVerify generates a structured JSON report.

The exported report contains analysis summaries, field classifications, source references, and recorded human decisions.

The generated report is saved to:

`data/case_report.json`

This output provides a reproducible record of the synthetic case review.

### 5.6 Optional AI Review Assistant

The optional AI assistant is implemented in `src/ai_review_assistant.py`.

It is designed to use the OpenAI Responses API to suggest neutral follow-up questions for flagged discrepancies.

The assistant is disabled by default.

It can be enabled by setting `SOURCEVERIFY_ENABLE_AI=1`, and live requests require an `OPENAI_API_KEY`.

The assistant is not responsible for discrepancy classification or approval decisions.

Its integration includes error handling so that the application can continue if AI assistance is unavailable.

The AI integration was tested using mocked responses rather than live API requests.

### 5.7 Version Control

The project source code and documentation are maintained in a GitHub repository.

Repository:

https://github.com/Jakers2919/SourceVerify

The commit history documents incremental implementation, testing, AI integration, and documentation updates.

## 6. Testing and Validation

### 6.1 Testing Strategy

SourceVerify was validated through automated unit tests and interactive end-to-end execution.

Testing focused on the reliability of document processing, discrepancy classification, source traceability, human review, JSON export, and optional AI integration.

All demonstration data was synthetic.

No confidential legal records were used.

### 6.2 Automated Testing Results

The final recorded automated test run completed successfully.

**Test command:**

`python3 -m unittest discover -s tests -v`

**Observed result:**

- Total tests: 45
- Passed: 45
- Failures: 0
- Errors: 0

The test suite covers document reading, conflict detection, report generation, reviewer input validation, review history, source traceability, AI assistant behavior, and workbench integration.

The optional AI tests use mocked responses to verify expected integration behavior without making live API requests.

### 6.3 End-to-End Demonstration

The prototype was executed using:

`python3 -m src.main`

The application processed two synthetic documents and compared six fields.

| Measurement | Observed Result |
|---|---:|
| Total fields analyzed | 6 |
| Fields requiring review | 3 |
| Consistent fields | 3 |
| Human review decisions | 3 |
| JSON reports generated | 1 |

The three flagged fields represented different discrepancy categories.

### 6.4 Detected Discrepancies

**Incident Date — CONFLICT**

The intake form recorded May 12, 2026, while the incident report recorded May 14, 2026.

The application identified the conflicting dates and preserved their source references.

**Injury Description — MISSING INFORMATION**

The intake form contained an empty injury description, while the incident report recorded "Back pain."

The application identified the missing information and flagged it for review.

**Incident Time — UNCERTAIN**

The intake form recorded "Unknown," while the incident report recorded "3:30 PM."

The application classified the information as uncertain and requested human review.

The remaining three fields were classified as consistent.

### 6.5 Human Review Results

During the demonstration, the reviewer used the name `Test Reviewer`.

Each flagged field received a `NEEDS FOLLOW-UP` decision and an accompanying explanation.

The application successfully saved the review decisions and included them in the exported JSON report.

The review history also accumulated records from repeated local test sessions. These records do not represent separate real-world legal cases.

### 6.6 Error Handling

Automated testing verified important exception scenarios, including:

- Missing source documents
- Invalid reviewer selections
- Missing reviewer names
- Missing explanations
- Incomplete approval information
- Empty review history
- Cases without fields requiring review
- Missing AI configuration
- Empty or unavailable AI suggestions

The application also demonstrated that a missing API key does not prevent the core review workflow from completing.

### 6.7 AI Integration Validation

The AI assistant was evaluated using mocked API responses.

The tests verified that the assistant could process synthetic discrepancy evidence and return a follow-up suggestion through the integration interface.

Additional tests verified that the review workbench continues to function when no AI suggestion is available.

A live OpenAI API request was not performed.

Therefore, the testing supports the correctness of the implemented integration under simulated conditions, but it does not establish the quality or reliability of live model-generated suggestions.

### 6.8 Validation Conclusion

The observed results demonstrate that SourceVerify successfully completes its intended prototype workflow using the supplied synthetic documents.

The system identifies discrepancies, preserves evidence, requires human review, stores decisions, and exports structured results.

All 45 automated tests passed.

These results support technical feasibility within the tested scope but do not establish production readiness or real-world effectiveness.


## 7. Limitations and Risk Assessment

### 7.1 Technical Limitations

SourceVerify is an academic proof of concept rather than a production-ready legal application.

The current implementation has several limitations.

First, document processing is restricted to structured plain-text files. The prototype cannot directly extract information from arbitrary PDF, Word, or scanned documents.

Second, discrepancy detection relies on deterministic comparisons. It does not perform semantic reasoning or independently verify whether extracted information is factually correct.

Third, the prototype uses local JSON files rather than a production database.

Fourth, the application does not implement authentication, role-based permissions, encrypted record storage, or production-grade audit controls.

Finally, the prototype has been tested with a limited set of synthetic examples rather than a large collection of varied legal documents.

### 7.2 AI Limitations

The optional AI assistant is designed to suggest neutral follow-up questions.

Its integration has been tested using mocked responses, but no live OpenAI API request was performed during validation.

Consequently, the project does not establish the accuracy, consistency, or usefulness of suggestions generated by a live model.

Generative AI may produce incorrect, irrelevant, or unsupported suggestions.

For this reason, AI suggestions remain optional and do not determine discrepancy classifications or human review decisions.

### 7.3 Stakeholder Validation Limitations

The project used publicly available secondary research to establish relevant legal-industry context.

No direct stakeholder interview, formal law-office evaluation, or pilot study was conducted.

Therefore, the project does not claim verified demand, measured time savings, reduced error rates, or professional endorsement.

### 7.4 Privacy and Security Risks

Legal intake documents may contain confidential or personally identifiable information.

Before real-world deployment, SourceVerify would require additional privacy and security controls.

These would include access restrictions, secure storage, appropriate data-retention policies, audit logging, and careful review of any information transmitted to external AI services.

No real client records were used during development or testing.

## 8. AI-Assisted Development and Responsible Use

### 8.1 Development Assistance

ChatGPT was used as a development assistant during the creation of SourceVerify.

Its contributions included implementation planning, candidate Python code, test suggestions, debugging assistance, architecture explanations, and technical documentation drafting.

The application was developed incrementally in Visual Studio Code.

Code changes were followed by local testing, inspection of results, and revisions where necessary.

The complete development approach is described in `AI_DEVELOPMENT_LOG.md`.

### 8.2 Debugging and Validation

AI-assisted development did not eliminate the need for debugging.

For example, integration tests initially attempted to access a `ReviewDecision` object using dictionary-style indexing.

This produced a `TypeError` because the returned object was not subscriptable.

The tests were corrected to use the appropriate object attributes.

After the correction, the complete suite of 45 automated tests passed.

This example demonstrates why generated code and test suggestions must be executed and verified rather than accepted without inspection.

### 8.3 Distinction Between Development AI and Application AI

SourceVerify uses AI in two distinct ways.

The first is AI-assisted software development, where ChatGPT supported planning, coding, debugging, and documentation.

The second is the optional AI review assistant implemented within the application.

The application-level AI feature is designed to suggest follow-up questions but is disabled by default and was tested using mocked responses.

These two uses should not be confused.

The project does not claim that live generative AI successfully analyzed legal documents during the demonstration.

### 8.4 Human Responsibility

The student developer remains responsible for the submitted implementation, its behavior, testing, documentation, and limitations.

Within the application, human reviewers remain responsible for deciding how flagged information should be handled.

SourceVerify does not provide legal advice or independently determine which conflicting source is correct.

## 9. Future Development

Several improvements could extend SourceVerify beyond its current academic scope.

### 9.1 Expanded Document Support

Future versions could support PDF and Word documents, as well as scanned records using optical character recognition.

This would allow the system to process a wider variety of intake materials.

### 9.2 Improved Information Extraction

Additional AI-assisted extraction could help identify relevant facts in unstructured documents.

Such functionality would require careful validation of extracted values and their original source references.

### 9.3 User Interface

A graphical interface could make the review workflow more accessible to nontechnical users.

Potential features include document upload, side-by-side evidence comparison, review queues, and export controls.

### 9.4 Security and Storage

A future implementation could introduce authenticated accounts, role-based permissions, secure database storage, and stronger audit controls.

These capabilities would be necessary before considering the use of real confidential case information.

### 9.5 Stakeholder Evaluation

Future research should involve authorized legal intake professionals.

Interviews and usability testing could examine existing discrepancy-review practices, workflow difficulties, and whether SourceVerify provides practical value.

Any evaluation should use synthetic or explicitly authorized records.

### 9.6 Expanded Testing

Additional tests could evaluate larger document collections, more complex discrepancies, malformed inputs, performance, security, and the quality of live AI suggestions.

These improvements would provide stronger evidence of reliability and usefulness.

## 10. Conclusion

SourceVerify demonstrates a requirements-driven approach to a specific legal-intake document review problem.

The project combines structured document processing, deterministic discrepancy detection, source traceability, human review, local persistence, and JSON reporting.

An optional AI assistant extends the design by providing a mechanism for suggesting neutral follow-up questions without replacing human judgment.

The completed prototype successfully processed two synthetic documents, analyzed six fields, identified three discrepancies requiring review, recorded three human decisions, and exported a structured report.

All 45 automated tests passed.

The project also demonstrates the importance of validating AI-assisted code, preserving evidence, documenting limitations, and keeping consequential decisions under human control.

Although SourceVerify is not ready for production deployment, its implementation establishes a working foundation for further development and stakeholder evaluation.

## 11. References and Project Evidence

### 11.1 Industry Sources

Holland & Knight LLP. Litigation and Dispute Resolution.

https://www.hklaw.com/en/services/practices/litigation-and-dispute-resolution/litigation-and-dispute-resolution

Holland & Knight LLP. James P. Chivilo — Professional Profile.

https://www.hklaw.com/en/professionals/c/chivilo-james-p

These sources provide professional context only. They do not represent endorsements or evaluations of SourceVerify.

### 11.2 Project Repository

Vandergrift, J. (2026). SourceVerify — GitHub Repository.

https://github.com/Jakers2919/SourceVerify

### 11.3 Supporting Project Documentation

The following files provide additional implementation and validation evidence:

- `README.md` — Project overview and execution instructions
- `REQUIREMENTS.md` — Functional and nonfunctional requirements
- `ARCHITECTURE.md` — Component design and system workflow
- `STAKEHOLDER_RESEARCH.md` — Secondary research and evidence limitations
- `AI_DEVELOPMENT_LOG.md` — AI-assisted development disclosure
- `docs/TEST_RESULTS.md` — Testing and validation evidence
- `tests/` — Automated Python test suite
- `src/` — Application source code

### 11.4 Reproduction Instructions

From the SourceVerify project directory, execute the application using:

`python3 -m src.main`

Run the automated test suite using:

`python3 -m unittest discover -s tests -v`

The default workflow does not require an API key or external AI service.

The supplied synthetic documents allow the discrepancy review process to be reproduced locally.
