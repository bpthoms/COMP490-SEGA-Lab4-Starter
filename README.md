# COMP 490 - Lab 4: Inventory API Code Audit

This repository contains a deliberately imperfect inventory API. Your goal is to investigate and improve it using Codex, tests, and a GitHub Pull Request. **Do not treat the existing passing tests as proof that the application is correct.**

## Setup

```bash
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pytest -q
python -m uvicorn app.main:app --reload
```

Explore the API at http://127.0.0.1:8000/docs.

## Intended behavior

- Products have an integer ID, nonempty name, nonnegative integer stock quantity, and nonnegative unit price.
- Adding a product must not silently overwrite an existing product.
- Looking up or updating an unknown product must return a meaningful client error rather than a server error.
- Stock adjustments must not reduce quantity below zero.
- Inventory value is the sum of `quantity * unit price` for all products.

## Your audit

1. Create your own repository from this template, then make a feature branch.
2. Ask Codex to review the code without modifying it. Independently inspect its findings.
3. Identify and fix at least three distinct defects.
4. For each defect, add a regression test that fails before the fix and passes afterward. Capture evidence of both states.
5. Run the full test suite, push your branch, and open a Pull Request into your own `main` branch.
6. Confirm the GitHub Actions test job succeeds.

Submit the repository URL, PR URL, a concise defect table (problem, reproduction, correction, test), and local/CI test evidence through CI Learn.
