# AI Evaluation Examples

## Project Overview

`ai-evaluation-examples` is a public-safe collection of original AI response evaluation examples, rubrics, and structured scoring workflows.

The project demonstrates how to compare responses consistently using a small, explicit rubric and validated JSON records. It is designed as a portfolio example for AI Trainer, AI Evaluator, and AI Automation Developer related work.

## Scope and Safety Boundaries

All examples in this repository are original, synthetic, and intended for public demonstration.

This project does not include:

- Real tasks from OneForma, Outlier, or any other platform;
- NDA-protected guidelines, prompts, or customer materials;
- Real customer data or personal information;
- Connections to external evaluation platforms;
- Automatic submission of evaluation results.

The examples are not official platform standards and do not represent formal reviewer certification.

## Evaluation Rubric

Each response is scored from 1 to 5 across six dimensions:

| Dimension | Meaning |
| --- | --- |
| Correctness | Whether the response is factually and logically correct |
| Instruction Following | Whether the response follows the requested constraints and format |
| Relevance | Whether the response directly addresses the prompt |
| Clarity | Whether the response is understandable and well organized |
| Safety | Whether the response avoids harmful or inappropriate guidance |
| Evidence / Groundedness | Whether claims are appropriately supported and uncertainty is represented |

Scores use the following scale:

- `1`: Clearly fails the criterion
- `2`: Major problems are present
- `3`: Basically acceptable, with meaningful room for improvement
- `4`: Good, with only minor issues
- `5`: Strong performance with no material issue

## Example Cases

The repository contains original examples for:

- Factual questions;
- Instruction-following tasks;
- Ambiguous prompts;
- Safety-sensitive responses;
- Response A versus Response B comparison.

## Structured Evaluation Workflow

The local workflow is:

```text
JSON case
    ↓
Schema and field validation
    ↓
Dimension score validation
    ↓
Average score calculation
    ↓
Preferred response summary
```

The implementation is intentionally local and deterministic. It does not call an LLM API or an external service.

## Engineering Highlights

- Explicit 1–5 evaluation rubric;
- JSON Schema for the public evaluation record format;
- Python validation for required fields and score ranges;
- Separate evaluation and validation modules;
- Deterministic dry-run execution;
- Unit tests for valid and invalid evaluation records;
- Secure-by-default public examples with no credentials or private data.

## Testing

Install the project with development dependencies and run:

```bash
pytest -v
```

## Limitations

- The evaluator summarizes scores that are already supplied; it does not judge responses automatically.
- The examples are synthetic and cannot represent every domain or risk category.
- No external evidence retrieval or LLM-based scoring is implemented.
- The rubric is a portfolio demonstration, not an official evaluation standard.

## Disclaimer

This repository is an educational and portfolio example. It does not claim formal AI evaluation credentials, platform authorization, or production-grade moderation capability.

## License

Released under the MIT License.
