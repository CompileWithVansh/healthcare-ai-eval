# Clinical AI Evaluation Report

## Overview

This project evaluates a clinical NLP pipeline that extracts structured entities from OCR medical charts.

## Metrics Used

- Entity type error rate
- Assertion error rate
- Temporality error rate
- Subject error rate
- Event date accuracy
- Attribute completeness

## Observations

- Some entities are missing attributes.
- Event dates are not always extracted.
- Metadata completeness varies.

## Guardrails

1. Add validation for missing attributes.
2. Improve date extraction logic.
3. Add rule-based checks for negation and family history.