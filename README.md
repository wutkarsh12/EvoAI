# EvoAI Mini Agent

## Overview
This repo contains a small LangGraph-style agent that:
- Assists with product searches, size recommendations, and ETA estimation.
- Provides policy-aware order help with a strict 60-minute cancellation window.
- Enforces guardrails, e.g., no hallucinated discounts.

---

## Setup
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

## Run tests
python -m tests.run_tests

## Graph / Execution Screenshots

Here are the outputs from running all required tests, showing that the agent handles all cases correctly:

### 1. Product Assist Test
![Product Assist Test](screenshots/run_tests_output1.png)

### 2. Order Help Allowed Test
![Order Help Allowed Test](screenshots/run_tests_output2.png)

### 3. Order Help Blocked Test
![Order Help Blocked Test](screenshots/run_tests_output3.png)

### 4. Guardrail - Discount Code Test
![Guardrail - Discount Code Test](screenshots/run_tests_output4.png)

