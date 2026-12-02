
# SourceVerify — Testing and Validation Results

## 1. Testing Overview

SourceVerify is a Python-based prototype designed to help legal intake staff identify conflicting, missing, and uncertain information across documents.

Validation focused on whether the prototype could read structured sample documents, preserve source evidence, identify discrepancies, support human review, optionally display AI-assisted follow-up suggestions, and export results without making automated legal decisions.

All testing used synthetic sample data. No real client information or confidential law-office records were used.

## 2. Automated Unit Testing

**Test command:**

```bash
python3 -m unittest discover -s tests -v
```

**Observed result:**

- Total automated tests: 45
- Tests passed: 45
- Tests failed: 0
- Testing framework: Python unittest
- Latest successful execution: December 2, 2026

The latest recorded test execution completed successfully with:

```text
Ran 45 tests in 0.025s

OK
```

### Tested Components

| Component | Tests | Validation Focus |
|---|---:|---|
| Conflict Detector | 5 | Conflicting, matching, missing, uncertain, and single-source values |
| Document Reader | 5 | Field extraction, document comparison, source preservation, missing-file errors |
| Human Review | 5 | Valid decisions, required reviewer information, approval validation |
| Report Exporter | 5 | JSON export, timestamps, summaries, source evidence, review decisions |
| Review Report | 5 | Review flags, matching fields, totals, source traceability |
| Review Storage | 4 | Saving decisions, timestamps, multiple reviews, empty history |
| Review Workbench | 5 | Approval, follow-up, rejection, invalid input, no-review cases |
| Source Traceability | 4 | Preserving source line numbers through reading, reporting, and exporting |
| AI Review Assistant | 5 | Disabled-by-default behavior, simulated API responses, missing API key, empty responses, synthetic evidence |
| AI Workbench Integration | 2 | Simulated AI suggestion display, human decision authority, continuation without an AI suggestion |
| **Total** | **45** | **All tests passed** |

The seven AI-related tests use mocked responses and do not require a live OpenAI API connection.

## 3. End-to-End Prototype Validation

**Execution command:**

```bash
python3 -m src.main
```

The prototype successfully processed two synthetic documents:

- `data/intake_form.txt`
- `data/incident_report.txt`

### Observed Analysis Results

| Measurement | Result |
|---|---:|
| Total fields analyzed | 6 |
| Fields requiring review | 3 |
| Matching fields | 3 |
| Single-source fields | 0 |
| Human review decisions recorded | 3 |

### Detected Issues

**Incident date — CONFLICT**

- Intake form, line 5: May 12, 2026
- Incident report, line 5: May 14, 2026
- Observed behavior: The conflicting dates were flagged for human review.

**Injury description — MISSING INFORMATION**

- Intake form, line 8: Empty value
- Incident report, line 8: Back pain
- Observed behavior: The missing information was flagged for human review.

**Incident time — UNCERTAIN**

- Intake form, line 9: Unknown
- Incident report, line 9: 3:30 PM
- Observed behavior: The uncertain value was flagged for human review.

The three remaining fields were categorized as consistent.

These results demonstrate that the prototype can identify the predefined discrepancy types in its synthetic test documents.

They do not establish accuracy across arbitrary legal documents.

## 4. Human Review Validation

During the end-to-end demonstration, the reviewer entered the name `Test Reviewer`.

The reviewer selected `NEEDS FOLLOW-UP` for each of the three flagged fields and entered an explanation.

The prototype successfully:

- Presented the conflicting or incomplete evidence.
- Displayed the original document names and line numbers.
- Accepted reviewer decisions and explanations.
- Saved the decisions with timestamps.
- Displayed a final review summary.
- Included the review decisions in the exported case report.

Each demonstrated review session recorded three new decisions.

During the documented demonstrations, the local review-history file eventually contained 18 accumulated review records.

The accumulated record count reflects repeated synthetic review sessions, not 18 separate legal cases.

The reviewer remained responsible for deciding how each discrepancy should be handled.

## 5. Error Handling and Exception Testing

Automated tests covered important exception and invalid-input scenarios.

| Scenario | Expected Behavior | Observed Test Result |
|---|---|---|
| Missing document | Raise an error rather than silently continuing | Passed |
| Invalid review choice | Reject invalid selection and prompt again | Passed |
| Missing reviewer name | Require reviewer identification | Passed |
| Missing explanation | Require an explanation before saving | Passed |
| Approval without required value | Reject incomplete approval | Passed |
| No fields requiring review | Exit review workflow without requesting decisions | Passed |
| Empty review history | Handle absence of prior decisions | Passed |
| AI disabled | Continue the normal workflow without AI suggestions | Passed |
| Missing AI API key | Return no suggestion without stopping the review | Passed |
| Empty simulated AI response | Return no suggestion rather than displaying empty text | Passed |
| AI suggestion unavailable | Allow the human reviewer to continue | Passed |

These results are based on automated tests and the documented prototype demonstrations.

They do not establish production-level reliability, security, or compatibility with every possible input.

## 6. Export and Source Traceability

SourceVerify generated:

`data/case_report.json`

The exported report contained:

- Report type and export timestamp.
- Analysis summary and field classifications.
- Original document names.
- Source values and line numbers.
- Reviewer names, decisions, explanations, and timestamps.
- Final counts of reviewed and matching fields.

The JSON report was inspected using:

```bash
python3 -m json.tool data/case_report.json
```

The inspection confirmed that source references and reviewer decisions were preserved.

Source traceability is an important requirement because intake staff must be able to identify which document contributed each conflicting or incomplete value.

The prototype does not automatically determine which source is legally correct.

Generated review-history and case-report files are excluded from Git version control to avoid publishing local review records.

## 7. Optional AI Assistant Validation

SourceVerify includes an optional AI-assisted review component implemented in:

`src/ai_review_assistant.py`

The assistant is designed to suggest neutral follow-up questions for information already flagged by the deterministic discrepancy detection system.

The AI assistant does not perform the underlying discrepancy classification.

It does not approve, reject, modify, or resolve case information.

AI suggestions are advisory only, and the human reviewer retains final decision-making authority.

### 7.1 AI Assistant Design

The optional assistant is designed to:

1. Receive a flagged field, its discrepancy status, and associated source evidence.
2. Prepare a request containing the relevant document names, values, and line numbers.
3. Request one neutral follow-up question from an OpenAI model when the feature is enabled and a valid API key is available.
4. Display the suggestion in the human review workbench.
5. Allow the reviewer to independently approve, reject, or request follow-up.

The assistant is disabled unless the environment variable `SOURCEVERIFY_ENABLE_AI` is set to `1`.

When enabled, the implementation uses the OpenAI Responses API and the `gpt-4.1-mini` model.

The request instructs the model not to provide legal advice, invent evidence, decide which source is correct, or make approval decisions.

These are application-level instructions rather than a guarantee that model output will always comply.

### 7.2 Automated AI Assistant Testing

Five unit tests validated the optional AI assistant.

| Test | Validation | Result |
|---|---|---|
| AI disabled by default | No suggestion is generated when AI is not enabled | Passed |
| Synthetic evidence request | Request construction includes the supplied synthetic source evidence | Passed |
| Empty AI response | An empty response produces no suggestion | Passed |
| Missing API key | The assistant returns no suggestion when the key is unavailable | Passed |
| Successful simulated response | A mocked response produces a follow-up suggestion | Passed |

The tests used Python mocks to simulate API behavior.

No live OpenAI API requests were made during these tests.

### 7.3 AI Workbench Integration Testing

Two additional integration tests validated the interaction between the optional AI assistant and the human review workbench.

**Test 1 — Simulated AI suggestion appears**

A mocked AI response supplied the following follow-up question:

> Which incident date can be verified against the original record?

The test confirmed that:

- The workbench displayed the optional AI suggestion.
- The suggestion appeared alongside the flagged evidence.
- The workbench stated that the human reviewer must make the final decision.
- The reviewer could record a `NEEDS FOLLOW-UP` decision.
- The review was passed to the persistence function.

**Result: Passed**

**Test 2 — Review continues without an AI suggestion**

The mocked AI assistant returned `None`.

The test confirmed that:

- No optional AI suggestion section appeared.
- The reviewer could still record a `NEEDS FOLLOW-UP` decision.
- The review was passed to the persistence function.

**Result: Passed**

These tests validate the application integration using simulated AI output, not the quality of live model-generated suggestions.

### 7.4 Missing API Key Demonstration

The following command was executed:

```bash
SOURCEVERIFY_ENABLE_AI=1 OPENAI_API_KEY= python3 -m src.main
```

The application displayed:

```text
AI assistant unavailable: OPENAI_API_KEY is missing.
```

Despite the unavailable AI assistant, the prototype successfully:

- Processed both synthetic documents.
- Identified three fields requiring review.
- Allowed the human reviewer to enter decisions.
- Saved three review decisions.
- Exported the final JSON case report.
- Completed the review session.

This demonstrates that the optional AI feature is not required for the core discrepancy review workflow.

### 7.5 AI Safety and Human Oversight

The implementation follows several bounded design principles:

- AI is optional and disabled by default.
- Deterministic rules identify discrepancies independently of AI.
- AI is restricted by its prompt to suggesting neutral follow-up questions.
- The reviewer sees the underlying source evidence.
- The reviewer makes the final decision.
- The application can continue without an AI response.
- The API request specifies `store: false`.

The `store: false` request setting does not independently establish complete confidentiality or compliance with law-office data-handling requirements.

The prototype has not undergone a privacy or security audit.

No confidential client information was used during validation.

### 7.6 AI Testing Limitations

No live OpenAI API request was performed during validation.

The AI-related tests demonstrate request construction, simulated response handling, workbench integration, and missing-key behavior.

They do not establish:

- Accuracy or reliability of live AI-generated questions.
- Protection against all prompt-injection attempts.
- Suitability for confidential client information.
- Production API availability or latency.
- Legal or professional compliance.
- The usefulness of AI suggestions to actual intake staff.

Further validation would be required before using the AI feature in a real law-office environment.

## 8. Limitations

The prototype currently has several important limitations:

1. It processes structured plain-text documents rather than arbitrary PDF, Word, or scanned documents.
2. Discrepancy detection uses deterministic rules rather than a deployed AI classification model.
3. The optional AI assistant has been tested with simulated responses, not live model-generated suggestions.
4. The demonstration uses two synthetic documents and a small set of predefined fields.
5. The prototype has not been evaluated using real law-office records.
6. No direct stakeholder interview, law-office pilot, or usability study has been completed.
7. The prototype has not undergone production security testing, load testing, or deployment validation.
8. The current implementation does not provide a production-ready authentication or access-control system.
9. Passing unit tests does not prove that every possible document format or discrepancy will be handled correctly.
10. The system has not been validated for legal decision-making and must not be treated as legal advice.

The system is intended as a bounded proof of concept, not a production-ready legal application.

## 9. Validation Conclusion

The observed testing demonstrates that SourceVerify can complete its intended prototype workflow on the supplied synthetic examples:

**Document reading → discrepancy detection → source traceability → optional AI follow-up suggestion → human review → decision storage → JSON export**

The optional AI suggestion step was validated through mocked integration tests, not a live AI-enabled end-to-end session.

All 45 automated tests passed.

The end-to-end demonstration successfully identified three fields requiring review, recorded human decisions, and exported a structured case report.

The missing-key demonstration confirmed that the core workflow remains functional when the optional AI assistant is unavailable.

These results support the technical feasibility of the prototype within its tested scope.

Additional stakeholder validation, broader document support, live AI evaluation, privacy safeguards, and further testing would be necessary before real-world deployment.
