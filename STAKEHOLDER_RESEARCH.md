
# SourceVerify — Stakeholder and Industry Research

## 1. Research Method

SourceVerify uses two forms of research to understand legal document review workflows:

1. Secondary research from publicly available legal-industry sources.
2. A direct phone interview with a practicing litigation attorney conducted on December 2, 2026.

The purpose of this research is to establish whether inconsistent information across legal documents represents a meaningful problem and to identify requirements for a focused software prototype.

The stakeholder's identity is withheld for privacy. Interview findings are paraphrased rather than presented as direct quotations.

No formal law-firm partnership, live pilot, or production deployment has been conducted.

## 2. Relevant Legal Industry Context

Holland & Knight LLP is a law firm whose litigation practice handles complex disputes and case-related documents.

The firm's publicly available practice information provides background on litigation workflows and the professional environment in which document review occurs.

Source:
https://www.hklaw.com/en/services/practices/litigation-and-dispute-resolution/litigation-and-dispute-resolution

This source provides industry context. It does not establish that Holland & Knight uses, endorses, or has evaluated SourceVerify.

## 3. Stakeholder Interview

**Stakeholder:** Practicing Litigation Attorney (anonymous)

**Interview date:** December 2, 2026

**Interview method:** Phone

**Interview type:** Qualitative stakeholder discovery

**Purpose:** Understand legal document review practices, identify problems caused by inconsistent information, and evaluate the potential usefulness and limitations of SourceVerify.

### 3.1 Current Document Review Workflow

The stakeholder described a workflow in which attorneys and legal support staff review case documents, compare important facts, organize evidence, and identify information requiring clarification.

When discrepancies arise, reviewers may consult original records, examine supporting evidence, or contact clients and witnesses to establish a more reliable understanding of the facts.

### 3.2 Problems Encountered

The stakeholder confirmed that legal documents can contain inconsistent information, including:

- Conflicting dates or timelines.
- Different descriptions of the same event.
- Inconsistent names or other case details.
- Missing information requiring follow-up.

These inconsistencies may increase review effort, create confusion, or introduce problems later in litigation if they are not resolved.

### 3.3 Feedback on SourceVerify

The stakeholder was informed that SourceVerify is designed to compare structured case documents, flag potential inconsistencies, preserve source references, and allow a human reviewer to determine the appropriate next action.

The stakeholder identified potential usefulness in a system that helps organize discrepancies and directs reviewers toward information needing attention.

This feedback indicates potential relevance to legal document review. It does not constitute a completed usability study or a measured evaluation of the working prototype.

### 3.4 Concerns and Risks

The stakeholder identified several important considerations:

**Accuracy:** Automated findings must be checked before they influence legal work.

**Confidentiality:** Legal documents may contain sensitive information that requires appropriate protection.

**False positives:** A system may flag differences that do not represent meaningful contradictions.

**Human oversight:** Attorneys and authorized staff must retain responsibility for interpreting information and making decisions.

These concerns support the use of SourceVerify as a review-assistance tool rather than an autonomous legal decision-making system.

### 3.5 Suggested Improvements

Potential improvements discussed during the interview included:

- Support for common legal document formats, including PDF and Word.
- Clear references to the original source of each flagged discrepancy.
- Prioritization of discrepancies based on their importance.
- Continued human review before findings are accepted or acted upon.

These suggestions inform future development but are not all implemented in the current prototype.

## 4. Connection to SourceVerify

SourceVerify addresses a bounded version of the problem identified during stakeholder discovery.

The current prototype compares structured text documents and classifies information as:

- CONSISTENT
- CONFLICT
- MISSING INFORMATION
- UNCERTAIN
- SINGLE SOURCE

The system presents findings for human review and records reviewer decisions.

### Stakeholder Feedback and Design Traceability

| Stakeholder Finding | Design Response | Current Status |
|---|---|---|
| Documents may contain conflicting facts | Compare values across structured documents | Implemented |
| Important information may be missing | Identify missing values | Implemented |
| Reviewers need to investigate discrepancies | Present flagged findings for human review | Implemented |
| Reviewers need to locate the original information | Preserve document and line references | Implemented |
| Automated findings should not be final decisions | Require explicit human review actions | Implemented |
| Review decisions should be accountable | Record reviewer identity, decision, and explanation | Implemented |
| Legal documents require confidentiality | Use synthetic data and avoid sending documents to the optional AI assistant | Prototype safeguard; production controls not implemented |
| Real documents often use PDF or Word formats | Add document extraction and parsing capabilities | Future work |
| Some discrepancies are more important than others | Add discrepancy prioritization | Future work |

## 5. Intended Stakeholders

### Primary Stakeholders

Law-office intake specialists and legal assistants who collect, organize, and review case information.

### Secondary Stakeholders

Attorneys who review case facts, investigate inconsistencies, and make decisions about follow-up actions.

The interviewed litigation attorney provides professional stakeholder feedback.

However, the interview does not establish that intake specialists specifically have evaluated SourceVerify or that the prototype has been adopted by a law firm.

## 6. Research Findings and Requirements

The combined research supports the following requirements:

1. The system should identify contradictory information across supported documents.
2. The system should flag missing or uncertain information.
3. The system should preserve references to the source of each finding.
4. The system should distinguish automated detection from human judgment.
5. The system should allow reviewers to record decisions and explanations.
6. The system should handle invalid or unsupported inputs predictably.
7. The prototype should avoid using confidential client information during development and testing.

These requirements are evaluated against the actual implementation and automated tests in the project documentation.

## 7. Evidence Limitations

The following limitations apply:

- One practicing litigation attorney was interviewed.
- The interview findings are qualitative and based on the stakeholder's reported professional experience.
- No law firm has formally evaluated or endorsed SourceVerify.
- No live operational pilot has been conducted.
- No real client documents have been used.
- No measured time savings or error reductions are claimed.
- The current evaluation uses synthetic documents.
- The prototype supports structured text input rather than arbitrary legal documents.
- The interview does not establish industry-wide demand or production readiness.

The interview supports the relevance of the underlying problem but does not independently validate the software's performance.

## 8. Future Validation

Future evaluation should include legal intake specialists, legal assistants, and attorneys from different practice areas.

A controlled evaluation could measure:

- Accuracy of discrepancy identification.
- False-positive and false-negative rates.
- Time required to review flagged findings.
- Reviewer understanding of source references.
- Usability of the human-review workflow.
- Suitability of PDF and Word document support.
- Confidentiality and security requirements.

Any future testing should use synthetic or explicitly authorized records.

## 9. References

### Secondary Research

Holland & Knight LLP. Litigation and Dispute Resolution.

https://www.hklaw.com/en/services/practices/litigation-and-dispute-resolution/litigation-and-dispute-resolution

### Primary Research

Anonymous Practicing Litigation Attorney.

Phone interview conducted December 2, 2026.

Interview findings paraphrased from stakeholder responses. Identity withheld for privacy.
