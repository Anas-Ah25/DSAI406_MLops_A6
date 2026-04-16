# MLOps Assignment 6 - Resource Governance Pipeline

A GitHub Actions pipeline with Gatekeeper logic to prevent expensive GPU jobs from running on broken code or unauthorized branches.

## Pipeline Structure

```
linter (lightweight) ──→ train (expensive, conditional) ──→ deploy
```

## Gatekeeper Conditions

The `train` job only runs if ALL three conditions are met:
1. **Linter passes** - No syntax errors or fatal issues
2. **Main branch only** - Feature branches are blocked
3. **[run-train] tag** - Commit message must contain `[run-train]`

## Failure Handling

- On train failure: `error_logs.txt` is uploaded as an artifact
- Cleanup step runs `always()` regardless of success/failure

## Files

- `.github/workflows/pipeline.yml` - GitHub Actions workflow
- `src/train.py` - Model training script
- `src/check_threshold.py` - Accuracy threshold checker
- `Dockerfile` - Container definition
- `requirements.txt` - Python dependencies

