
# Contributing to SourceVerify

Thank you for your interest in SourceVerify.

SourceVerify is an academic software engineering prototype developed for CEN4010 at Florida Atlantic University. It demonstrates structured document comparison, discrepancy detection, source traceability, human review, and optional AI-assisted follow-up suggestions.

The project is intended for educational and experimental use, not production legal case management.

## 1. Project Scope

Contributions should support the project's core objectives:

- Improve structured document processing.
- Strengthen discrepancy detection.
- Preserve source evidence and traceability.
- Improve human review workflows.
- Expand automated testing.
- Improve documentation and usability.
- Maintain responsible boundaries for optional AI functionality.

Proposed changes should remain consistent with the architecture and requirements documented in `ARCHITECTURE.md` and `REQUIREMENTS.md`.

## 2. Getting Started

Clone the repository:

```bash
git clone https://github.com/Jakers2919/SourceVerify.git
cd SourceVerify
```

Verify that Python 3.10 or newer is installed:

```bash
python3 --version
```

Run the application:

```bash
python3 -m src.main
```

Run the automated tests:

```bash
python3 -m unittest discover -s tests -v
```

The default application workflow does not require an OpenAI API key or third-party Python packages.

## 3. Making Changes

Before proposing a contribution:

1. Review the relevant requirements and architecture documentation.
2. Make changes in a separate Git branch.
3. Keep changes focused on a specific feature, correction, or improvement.
4. Add or update automated tests when behavior changes.
5. Run the full test suite.
6. Update documentation when necessary.
7. Submit a pull request explaining the change.

Contributors should describe what was changed, why it was necessary, and how it was tested.

## 4. Code and Testing Expectations

Contributions should:

- Follow existing Python naming and formatting conventions.
- Keep modules focused on clear responsibilities.
- Preserve deterministic discrepancy classifications.
- Maintain source filename and line-number references.
- Validate reviewer inputs.
- Avoid introducing unnecessary dependencies.
- Include tests for new functionality and important exception cases.

The existing test suite uses Python's `unittest` framework.

A contribution should not be described as validated unless its relevant tests have actually been executed.

## 5. Human Oversight and AI

SourceVerify is designed to assist human reviewers, not replace them.

Contributions involving AI must preserve these principles:

- AI functionality remains optional.
- AI-generated suggestions do not automatically approve or reject information.
- Deterministic discrepancy detection remains separate from AI suggestions.
- Human reviewers retain decision authority.
- AI integration tests should use mocked responses where practical.
- Live AI testing must be clearly distinguished from mocked testing.

AI-generated code and documentation should be reviewed and tested before submission.

## 6. Privacy and Security

Do not commit:

- Confidential legal records.
- Personally identifiable client information.
- API keys or access tokens.
- Passwords or credentials.
- Sensitive case materials.

Use synthetic documents for development and testing.

SourceVerify does not currently provide production-grade authentication, encryption, or secure case management.

## 7. Documentation

Update relevant documentation when making changes:

- `README.md` — Setup and usage.
- `REQUIREMENTS.md` — Functional and nonfunctional requirements.
- `ARCHITECTURE.md` — Components and design decisions.
- `docs/TEST_RESULTS.md` — Validation evidence.
- `AI_DEVELOPMENT_LOG.md` — Relevant AI-assisted development activities.

Documentation should accurately describe implemented functionality and verified results.

Do not present planned features as completed features.

## 8. Reporting Issues

When reporting a bug, include:

- A description of the problem.
- Steps to reproduce it.
- Expected behavior.
- Actual behavior.
- Relevant error messages.
- Python version and operating system.

Use synthetic examples rather than confidential information.

## 9. Project Limitations

SourceVerify is an academic prototype.

It has not been validated for real legal casework, confidential client-data processing, or production deployment.

Contributions should not imply that the project provides legal advice or guarantees the correctness of source information.

## 10. License

See the repository's `LICENSE` file for applicable licensing terms.
