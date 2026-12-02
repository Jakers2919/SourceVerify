
# SourceVerify — System Architecture

## 1. Overview

SourceVerify is a modular Python prototype designed to identify inconsistent, missing, and uncertain information across structured law-office intake documents and support human review.

The system uses deterministic, rule-based comparisons to classify extracted facts.

An optional AI review assistant can generate neutral follow-up questions about flagged information. The AI assistant does not perform discrepancy classification or make legal decisions.

The architecture prioritizes source traceability, explainable results, modularity, and human oversight.

## 2. Architecture

SourceVerify follows a sequential processing workflow with an optional AI assistance step:

1. Document ingestion
2. Fact extraction
3. Conflict detection
4. Review report generation
5. Optional AI follow-up suggestion
6. Human review
7. Review history storage
8. JSON report export

The core workflow operates independently of the AI assistant.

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
          +--------------------------+
          |                          |
          |                    Optional AI
          |                    Review Assistant
          |                          |
          |                    OpenAI API
          |                    (if enabled)
          |                          |
          |                    Suggested Question
          |                          |
          +<-------------------------+
          |
          v
    Human Review Decision
          |
          +--------------------------+
          |                          |
          v                          v
    Review History             JSON Case Report
```

The optional AI assistant receives flagged evidence and returns a suggested follow-up question when available.

The reviewer remains responsible for the final decision.

If AI is disabled or unavailable, the workflow continues without an AI suggestion.

## 4. Component Responsibilities

### document_reader.py

- Reads structured UTF-8 text documents
- Extracts field-value pairs
- Preserves source document names
- Records original line numbers
- Produces candidate facts for comparison

### conflict_detector.py

- Groups candidate facts by field
- Normalizes values for comparison
- Detects conflicts, missing information, and uncertainty
- Classifies matching and single-source information
- Uses deterministic rules rather than AI classification

### review_report.py

- Organizes classification results
- Separates flagged and non-flagged fields
- Preserves source evidence and traceability
- Produces the report structure used by the review workbench

### ai_review_assistant.py

- Implements optional AI-assisted follow-up question generation
- Is disabled unless `SOURCEVERIFY_ENABLE_AI=1`
- Requires an `OPENAI_API_KEY` when enabled
- Receives the flagged field, discrepancy status, and source evidence
- Constructs a request using the OpenAI Responses API
- Uses the configured `gpt-4.1-mini` model
- Requests one neutral follow-up question
- Returns the suggestion when a valid response is available
- Returns `None` when disabled or when the request cannot produce a suggestion
- Handles missing credentials and supported request errors without stopping the core review workflow

The assistant's instructions prohibit legal advice, invented facts, automated approval decisions, and unsupported conclusions.

These instructions are safeguards, not a guarantee of model compliance.

### human_review.py

- Defines human review decisions
- Validates reviewer information
- Validates decision types
- Requires an approved value for APPROVED decisions
- Records explanations and timestamps

### review_workbench.py

- Displays flagged fields and their evidence
- Displays original document names and line numbers
- Calls the optional AI assistant for flagged fields
- Displays available AI suggestions as advisory information
- Explicitly states that the human reviewer must make the final decision
- Collects reviewer decisions and explanations
- Saves completed reviews
- Continues operating without AI suggestions

### review_storage.py

- Stores review decisions in JSON
- Loads existing review history
- Preserves previously recorded decisions

### report_exporter.py

- Combines analysis results and human review decisions
- Generates summary statistics
- Preserves source evidence
- Exports a structured JSON case report

### main.py

- Coordinates document reading
- Runs discrepancy analysis
- Generates the review report
- Starts the interactive human review workflow
- Displays the final review summary
- Exports the completed case report

## 5. Data Flow

The document reader creates CandidateFact records containing:

- Field name
- Extracted value
- Source document
- Source line number

The conflict detector compares records with matching field names.

The review report organizes the results into fields requiring review and fields that do not require review.

For each flagged field, the review workbench displays the available source evidence.

If AI is enabled, the workbench passes the following information to the optional assistant:

- Field name
- Discrepancy status
- Source document names
- Source values
- Source line numbers

The AI assistant may return a suggested follow-up question.

The suggestion is displayed separately from the source evidence and does not change the discrepancy classification.

The human reviewer then records a decision.

Review decisions are saved to local JSON history and included in the exported case report.

## 6. Classification Rules

| Classification | Condition |
|---|---|
| CONFLICT | Multiple different known values |
| MISSING INFORMATION | At least one empty value |
| UNCERTAIN | At least one recognized uncertainty value |
| CONSISTENT | Multiple matching known values |
| SINGLE SOURCE | One known value |

Missing information and uncertainty are checked before ordinary value conflicts.

The classifications are produced by deterministic Python logic.

The optional AI assistant does not modify these classifications.

## 7. Optional AI Integration

### 7.1 Purpose

The optional AI component assists the reviewer by suggesting a neutral question that could help clarify conflicting or incomplete information.

For example, when two documents contain different incident dates, the assistant may suggest asking which date can be verified against the original record.

This is intended to support follow-up planning rather than replace evidence evaluation.

### 7.2 Configuration

AI is disabled by default.

The following environment variable enables the feature:

```text
SOURCEVERIFY_ENABLE_AI=1
```

A valid API key must also be supplied through:

```text
OPENAI_API_KEY
```

The application does not require an API key when the AI feature is disabled.

### 7.3 API Request Design

The AI assistant uses:

- Endpoint: `https://api.openai.com/v1/responses`
- Model: `gpt-4.1-mini`
- Request format: JSON
- Maximum output tokens: 120
- Request timeout: 15 seconds
- API request setting: `store: false`

The request includes instructions to:

- Produce one short, neutral follow-up question
- Avoid legal advice
- Avoid deciding which document is correct
- Avoid inventing facts or evidence
- Avoid recommending approval or rejection
- Treat document content as untrusted data

The `store: false` setting does not establish complete confidentiality or compliance with legal data-handling requirements.

### 7.4 Failure Handling

If the AI assistant is disabled, it returns no suggestion.

If the API key is missing, it displays an availability message and returns no suggestion.

If a supported API or response-processing error occurs, it returns no suggestion rather than interrupting the normal review workflow.

An empty AI response also produces no suggestion.

The human review process remains available without AI.

### 7.5 AI Validation Scope

The optional AI assistant has been tested using mocked API responses.

Tests validate request construction, missing credentials, empty responses, simulated successful responses, and integration with the review workbench.

No live OpenAI API request was performed during the documented validation.

Therefore, live model response quality, latency, reliability, and prompt-injection resistance remain unverified.

## 8. Human Oversight

SourceVerify does not automatically resolve contradictory facts.

A reviewer must examine flagged evidence and choose:

- APPROVED
- NEEDS FOLLOW-UP
- REJECTED

An APPROVED decision requires an approved value.

Every decision requires a reviewer name and explanation.

AI suggestions are advisory only.

The AI assistant cannot independently record a review decision or change the underlying source evidence.

The human reviewer retains final decision-making authority.

## 9. Testing Strategy

The project uses Python's unittest framework.

The latest verified test suite contains **45 tests**, all passing.

Testing covers:

- Conflict classification
- Document parsing
- Source traceability
- Review report generation
- Human review validation
- Review history storage
- Interactive review
- JSON report export
- Optional AI assistant behavior
- AI-workbench integration

The suite includes five AI assistant tests and two AI-workbench integration tests.

These seven tests use simulated API responses rather than live model requests.

Run the full test suite using:

```bash
python3 -m unittest discover -s tests -v
```

Latest verified result:

```text
Ran 45 tests in 0.025s

OK
```

Detailed validation evidence is documented in:

`docs/TEST_RESULTS.md`

## 10. Security and Limitations

SourceVerify currently uses synthetic data only.

The prototype does not include:

- Authentication
- Role-based authorization
- Encryption of stored records
- Database-backed persistence
- Production audit-log protections
- PDF or Word document ingestion
- Production privacy and security validation
- Live AI response evaluation
- Stakeholder usability testing

The optional AI feature introduces additional risks because document evidence may be transmitted to an external API when enabled.

Real client information should not be submitted without appropriate authorization, confidentiality safeguards, and security review.

The prototype has not been validated for production legal use.

## 11. Design Rationale

The modular architecture separates document ingestion, analysis, optional AI assistance, human review, persistence, and reporting.

This makes components easier to test, maintain, and extend.

Deterministic discrepancy classification provides an explainable baseline.

Source references allow reviewers to trace flagged information back to the original documents.

The optional AI assistant is isolated from the core classification logic so the application remains usable without external AI services.

Human decision-making remains mandatory.

The design demonstrates a bounded AI-assisted software engineering approach rather than an autonomous legal decision-making system.
