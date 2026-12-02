
# SourceVerify — Testing and Validation Results

## 1. Testing Overview

SourceVerify is a Python-based prototype designed to help legal intake staff identify conflicting, missing, and uncertain information across documents.

Validation focused on whether the prototype could read structured sample documents, preserve source evidence, identify discrepancies, support human review, and export results without making automated legal decisions.

All testing used synthetic sample data. No real client information or confidential law-office records were used.

## 2. Automated Unit Testing

**Test command:**

```bash
python3 -m unittest discover -s tests -v
```

**Observed result:**

- Total automated tests: 38
- Tests passed: 38
- Tests failed: 0
- Testing framework: Python unittest

The latest recorded test execution completed successfully with:

```text
Ran 38 tests in 0.030s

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
| **Total** | **38** | **All tests passed** |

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

The demonstration recorded three new decisions. The local review-history file contained 12 accumulated records after the session.

The accumulated record count reflects repeated test sessions, not 12 separate legal cases.

## 5. Error Handling and Exception Testing

Automated tests also covered important exception and invalid-input scenarios.

| Scenario | Expected Behavior | Observed Test Result |
|---|---|---|
| Missing document | Raise an error rather than silently continuing | Passed |
| Invalid review choice | Reject invalid selection and prompt again | Passed |
| Missing reviewer name | Require reviewer identification | Passed |
| Missing explanation | Require an explanation before saving | Passed |
| Approval without required value | Reject incomplete approval | Passed |
| No fields requiring review | Exit review workflow without requesting decisions | Passed |
| Empty review history | Handle absence of prior decisions | Passed |

These results are based on automated tests. They do not establish production-level reliability or security.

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

Generated review-history and case-report files are excluded from Git version control to avoid publishing local review records.

## 7. Limitations

The prototype currently has several important limitations:

1. It processes structured plain-text documents rather than arbitrary PDF, Word, or scanned documents.
2. Discrepancy detection uses deterministic rules rather than a deployed AI model.
3. The demonstration uses two synthetic documents and a small set of predefined fields.
4. The prototype has not been evaluated using real law-office records.
5. No direct stakeholder interview, law-office pilot, or usability study has been completed.
6. The prototype has not undergone production security testing, load testing, or deployment validation.
7. Passing unit tests does not prove that every possible document format or discrepancy will be handled correctly.

The system is intended as a bounded proof of concept, not a production-ready legal application.

## 8. Validation Conclusion

The observed testing demonstrates that SourceVerify can complete its intended prototype workflow on the supplied synthetic examples:

**Document reading → discrepancy detection → source traceability → human review → decision storage → JSON export**

All 38 automated tests passed, and the end-to-end demonstration successfully identified three fields requiring review.

These results support the technical feasibility of the prototype within its tested scope. Additional stakeholder validation, broader document support, and further testing would be necessary before real-world deployment.
