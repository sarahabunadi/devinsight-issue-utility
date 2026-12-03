# DevInsight AI Lite — Issue Processing Utility

A lightweight Python utility for validating, indexing, searching, sorting, and summarizing issue records.

## Project Structure
- `source/models.py`: Defines `Issue` and allowed priority/status sets.
- `source/processor.py`: Handles validation, ID indexing, searching, sorting, and summary stats.
- `source/main.py`: Runs a demo workflow with valid, invalid, boundary, and empty inputs.
- `issues.json`: Sample issue records in JSON format.

## How to Run
From the project root directory with your virtual environment active:

```bash
python -m source.main