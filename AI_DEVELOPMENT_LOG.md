
# SourceVerify — AI-Assisted Development Log

## 1. Purpose

This document describes how generative AI assisted the
development of SourceVerify and how the resulting
implementation was validated.

## 2. AI Tools Used

ChatGPT was used as a development assistant for:

- Planning incremental implementation steps
- Proposing Python code and module organization
- Generating candidate unit tests
- Explaining errors and potential corrections
- Drafting technical documentation
- Identifying gaps against the assignment requirements

## 3. Development Approach

SourceVerify was developed through small implementation
iterations rather than generating the entire application
in one step.

The workflow generally followed:

1. Identify the next required capability.
2. Use ChatGPT to propose an implementation.
3. Add the proposed code in Visual Studio Code.
4. Run automated tests locally.
5. Inspect test results and address failures.
6. Continue after the current capability works.

## 4. Implementation Decisions

### Deterministic Conflict Detection

The prototype uses rule-based comparisons instead of
an external language model.

This approach was selected for the bounded prototype
because classification behavior is predictable,
explainable, and straightforward to test.

The system does not claim to perform semantic analysis
or independently verify the truth of extracted facts.

### Human Review

Flagged information requires an explicit human review
decision.

The application does not automatically choose which
conflicting source value is correct.

### Source Traceability

The implementation preserves source document names and
line numbers for extracted facts.

This allows reviewers to locate the original evidence
rather than relying only on extracted values.

## 5. Validation Performed

The prototype was tested using Python's unittest
framework and synthetic case documents.

The most recent verified test run completed:

- 38 automated tests
- 0 test failures
- 0 reported errors

The application was also executed interactively.

Observed demonstration results:

- 6 fields analyzed
- 3 fields requiring review
- 3 consistent fields
- 3 human review decisions recorded
- JSON report exported successfully

## 6. Human Responsibility

AI-generated code and documentation were treated as
development suggestions rather than independently
verified solutions.

The student developer remains responsible for:

- Understanding the implemented behavior
- Reviewing code and design decisions
- Running and interpreting tests
- Verifying outputs
- Correcting errors
- Preparing the final submission

Automated tests support correctness claims but do not
establish production readiness.

## 7. Known Limitations

- No production AI model is integrated into SourceVerify.
- Document parsing is limited to structured text.
- Field comparisons use deterministic normalization.
- Matching values are not independently verified facts.
- No real client data was used.
- No real law-office pilot was conducted.
- The system is not ready for production legal use.

## 8. Future Development

Potential improvements include:

- AI-assisted extraction from unstructured documents
- Additional source-attribution validation
- Expanded exception and security testing
- Reviewer authentication
- Database-backed persistence
- Evaluation with authorized stakeholders

Any AI-enabled extraction would require additional
testing for hallucinations, unsupported claims,
source attribution, and privacy risks.
