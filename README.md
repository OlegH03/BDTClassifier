# BDT Classifier

## Business Understanding
- Objective: Demonstrate end-to-end ML workflow by building a deterministic decision-tree builder that visualizes classification logic.
- Impact: Quick prototype to validate feature separability and decision logic; useful for communicating rule structure to stakeholders.
- Role / Responsibilities: Problem scoping, input specification, implementation, visualization and basic validation.

## Data Understanding
- Input: tabular binary features provided as fixed-length bit strings.
- Typical size: small/medium toy datasets used for testing and demonstration.
- Constraints: features are binary ('0' / '1'); identical feature vectors in different classes create label conflicts.

## Data Preparation
- Expected format: feature names, counts for classes A (0) and B (1), starting node, then sample bit-strings.
- Minimal preprocessing: input validation (length, characters) recommended; no feature engineering in this prototype.
- Reproducibility: deterministic splitting by feature order.

## Modeling
- Model: exhaustive binary decision tree that tests features in fixed order and creates leaves when features exhausted or class set empty.
- Behavior: majority vote at leaves; ties resolved deterministically (current implementation favors class 0).
- Libraries: Python, graphviz for visualization.

## Evaluation
- Typical checks: correctness of tree structure, separability of classes, detection of ambiguous/conflicting samples.
- Recommended metrics for extensions: accuracy, precision/recall, confusion matrix; use stratified splits for validations.

## Deployment
- Outputs: rendered tree image (`bdt.png`) and model logic as node/edge lists.
- Usage: lightweight prototype intended for demonstration; can be extended to export pipeline artifacts (joblib/ONNX) and an inference API.
- Monitoring: when used in production, add input validation, ambiguity handling, and model/version tracking.

## Quick usage
- Run: `python BDT.py` and follow prompts (requires graphviz).
- Add input validation and conflict reporting for robust experiments.