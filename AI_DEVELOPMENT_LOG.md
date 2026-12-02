
# SourceVerify — AI-Assisted Development Log

## 1. Purpose

This document describes how generative AI assisted the development of SourceVerify, the major implementation decisions, problems encountered, and how the resulting software was validated.

It distinguishes between:

1. AI used as a development assistant.
2. The optional AI feature implemented inside SourceVerify.

These are separate uses of artificial intelligence.

## 2. AI Tools Used During Development

ChatGPT was used as a development assistant for:

- Planning incremental implementation steps
- Proposing Python code and module organization
- Generating candidate unit tests
- Explaining programming errors and suggesting corrections
- Designing the optional AI integration
- Drafting technical documentation
- Identifying gaps against assignment requirements
- Preparing testing and validation documentation

The student developer used Visual Studio Code to implement the project, run commands, inspect results, and manage the GitHub repository.

AI-generated suggestions were not treated as proof that the software worked.

## 3. Development Approach

SourceVerify was developed through small implementation iterations rather than generating the entire application in one step.

The development workflow generally followed:

1. Identify the next required capability.
2. Use ChatGPT to propose an implementation.
3. Add or update the proposed code in Visual Studio Code.
4. Run automated tests locally.
5. Inspect the results and identify failures.
6. Apply corrections.
7. Repeat testing until the implementation passes.
8. Commit completed changes to GitHub.

This process allowed individual components to be implemented and validated incrementally.

## 4. Major Implementation Decisions

### 4.1 Deterministic Conflict Detection

SourceVerify uses rule-based comparisons to classify extracted information.

This approach was selected because the prototype requires predictable and explainable discrepancy detection.

The conflict detector identifies:

- CONFLICT
- MISSING INFORMATION
- UNCERTAIN
- CONSISTENT
- SINGLE SOURCE

The detector does not use an external AI model to determine classifications.

This separation makes the core analysis testable without an internet connection or API key.

### 4.2 Human Review

Flagged information requires an explicit human review decision.

Reviewers can select:

- APPROVED
- NEEDS FOLLOW-UP
- REJECTED

The application requires reviewer identification and explanations.

An approved decision also requires an approved value.

The system does not automatically determine which conflicting source is correct.

### 4.3 Source Traceability

SourceVerify preserves source document names and original line numbers.

This allows reviewers to locate the evidence behind each classification.

Source references are retained through the analysis and reporting workflow.

### 4.4 JSON Storage and Reporting

The application saves review decisions in local JSON storage and exports a structured case report.

The exported report contains analysis results, source evidence, and recorded human decisions.

This approach provides a simple persistence mechanism suitable for the academic prototype.

It is not intended to replace secure production database storage.

## 5. Optional AI Review Assistant

An optional AI review assistant was added after the core deterministic workflow had been implemented and tested.

The assistant is implemented in:

`src/ai_review_assistant.py`

It is integrated into:

`src/review_workbench.py`

### Purpose

The assistant can suggest one neutral follow-up question about a flagged discrepancy.

For example, when two documents contain different incident dates, the assistant may suggest a question that helps the reviewer determine what additional evidence should be checked.

The AI assistant does not:

- Classify discrepancies
- Determine which source is correct
- Automatically approve information
- Automatically reject information
- Modify source evidence
- Provide legal advice
- Replace human review decisions

### Configuration

The AI feature is disabled by default.

It requires:

`SOURCEVERIFY_ENABLE_AI=1`

A live request also requires:

`OPENAI_API_KEY`

The implementation uses the OpenAI Responses API with the configured `gpt-4.1-mini` model.

### AI Prompt Design

The request provides the flagged field, discrepancy classification, and source evidence.

Instructions request a short, neutral follow-up question.

The prompt instructs the model not to invent evidence, make legal determinations, or decide which document is correct.

Document content is treated as untrusted input.

These prompt instructions reduce the intended scope of AI behavior but do not guarantee model accuracy or safety.

### Failure Handling

The AI integration was designed so that the core workflow does not depend on the external API.

If AI is disabled, no suggestion is requested.

If the API key is missing or a supported request error occurs, the application continues without an AI suggestion.

This preserves the human review workflow when the optional service is unavailable.

## 6. Debugging and Corrections

AI-assisted development included testing and correcting errors rather than accepting generated code without verification.

### AI Workbench Integration Test Error

During development, two AI-workbench integration tests initially failed.

The tests attempted to access a `ReviewDecision` object using dictionary-style indexing.

The resulting error was:

```text
TypeError: 'ReviewDecision' object is not subscriptable
```

The problem was in the test code's assumptions about the returned object.

The tests were corrected to use the appropriate object attributes.

After the correction, the complete test suite was rerun successfully.

This example demonstrates why AI-generated code and tests require execution and verification.

## 7. Validation Performed

The prototype was tested using Python's unittest framework and synthetic case documents.

The latest verified test run completed:

- 45 automated tests
- 45 passing tests
- 0 failures
- 0 errors

The verified terminal result was:

```text
Ran 45 tests in 0.025s

OK
```

### Core Workflow Validation

The application was executed interactively using:

```bash
python3 -m src.main
```

Observed demonstration results:

- 6 fields analyzed
- 3 fields requiring human review
- 3 consistent fields
- 3 human review decisions recorded
- JSON report exported successfully

The three flagged fields were:

1. Incident date — CONFLICT
2. Injury description — MISSING INFORMATION
3. Incident time — UNCERTAIN

### Optional AI Validation

Five automated tests cover the AI assistant.

Two additional tests cover AI integration with the human review workbench.

These seven tests use mocked API responses.

The tests verify:

- AI is disabled by default
- Missing API credentials are handled
- Synthetic evidence is included in the request
- Simulated successful responses return suggestions
- Empty responses are handled
- Simulated suggestions appear in the workbench
- Human review continues without an AI suggestion

The application was also tested with AI enabled but no API key.

It displayed:

```text
AI assistant unavailable: OPENAI_API_KEY is missing.
```

The core workflow remained operational.

**No live OpenAI API request was performed during the documented validation.**

Therefore, these tests do not establish the accuracy, quality, or reliability of live model-generated suggestions.

Detailed results are recorded in:

`docs/TEST_RESULTS.md`

## 8. Human Responsibility

AI-generated code and documentation were treated as development suggestions rather than independently verified solutions.

The student developer remains responsible for:

- Understanding the implemented behavior
- Reviewing code and design decisions
- Running and interpreting tests
- Verifying outputs
- Correcting errors
- Maintaining the GitHub repository
- Preparing the final submission

Automated tests support claims about tested behavior but do not establish production readiness.

## 9. Known Limitations

- Document parsing is limited to structured text.
- Field comparisons use deterministic normalization.
- Matching values are not independently verified facts.
- The optional AI feature has not been validated using live API responses.
- AI suggestions may be incomplete, misleading, or inaccurate.
- No real client data was used.
- No real law-office pilot was conducted.
- No direct stakeholder usability study was completed.
- The prototype does not implement production authentication or secure database storage.
- The system has not undergone production security testing.
- The application is not ready for production legal use.

## 10. Future Development

Potential improvements include:

- AI-assisted extraction from unstructured documents
- PDF and Word document support
- Additional source-attribution validation
- Expanded exception and security testing
- Reviewer authentication
- Database-backed persistence
- A graphical review interface
- Live AI response evaluation using appropriate synthetic data
- Evaluation with authorized stakeholders

Any expanded AI functionality would require additional testing for hallucinations, unsupported claims, prompt injection, source attribution, and privacy risks.

## 11. Development Conclusion

Generative AI supported SourceVerify's planning, implementation, debugging, testing, and documentation.

The resulting prototype combines deterministic discrepancy detection with an optional AI-assisted follow-up question feature.

The core workflow remains explainable and operational without external AI services.

The 45 passing automated tests and successful synthetic end-to-end demonstrations provide evidence of functionality within the tested scope.

The project demonstrates an iterative AI-assisted software engineering process in which implementation decisions, validation, and final responsibility remain with the student developer.
