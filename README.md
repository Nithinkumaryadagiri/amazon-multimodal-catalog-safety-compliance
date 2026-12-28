# Multimodal Catalog Safety and Compliance Scoring

Scores product listings by fusing tabular, text and image-metadata signals into one calibrated risk score with review queues.

Synthetic-data learning project built to practise the methods in the Amazon Applied Scientist Intern job description. No Amazon data, systems or production claims.

## Architecture

```mermaid
flowchart LR
  A[Synthetic input records] --> B[Validation and feature checks]
  B --> C[Model or rule scoring]
  C --> D[Metrics and error slices]
  D --> E[Review queue and monitoring summary]
```

## Run

```bash
python3 main.py
python3 -m pytest test_main.py -q
```

## Design notes

- Deterministic, standard-library-only demo so results reproduce anywhere.
- Outputs are structured JSON with scores, actions and reasons for human review.
- Monitoring idea: track score distribution, review rate and slice accuracy over time, alert on drift.
- Limitations: synthetic records only; a production version needs labelled data, calibration, fairness checks and human-in-the-loop review.
