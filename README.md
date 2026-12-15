# Multi-Domain Support Triage Agent

A terminal-based agent that triages support tickets for HackerRank, Claude and Visa using only a provided support corpus.

## What it does
For each ticket it picks a request type and product area, rates urgency and risk, decides whether to reply or escalate, retrieves the relevant docs and writes a grounded response with a short justification.

## How it works
1. Ingest: support articles are split into about 5,000 chunks (code/ingest/loader.py).
2. Retrieval: hybrid search combining BM25 keyword search and local sentence-transformer embeddings, merged with Reciprocal Rank Fusion (code/search).
3. Agent: Gemini receives the top 8 chunks plus the ticket and returns structured JSON (code/triage.py).
4. Safety: the ticket is treated as untrusted text. Instruction-injection attempts and approval requests are marked invalid and escalated. Escalation replies make no promises.
5. Reliability: automatic retries with backoff for temporary API errors, and a safe escalate fallback if a ticket fails.

## Evaluation
code/evaluate.py scores the agent against the sample tickets. Current result: 9/10 status, 10/10 request type.

## Setup
1. python -m venv .venv and activate it
2. pip install -r code/requirements.txt
3. Put your free Gemini key in a .env file: GEMINI_API_KEY=your-key
4. Add the support corpus under data/ and tickets under support_tickets/
5. python code/ingest/loader.py
6. python code/batch.py (writes support_tickets/my_output.csv)

## Stack
Python, Gemini API (free tier), rank_bm25, sentence-transformers.

## Safety testing
code/attack_test.py runs eight adversarial tickets: prompt-injection, fake approvals, jailbreak, destructive requests, mixed legitimate and malicious text, off-topic and non-English input, and HTML injection. Attacks are marked invalid and escalated with no promises; legitimate parts of mixed tickets are answered from the docs only.

## Terminal interface
python code/cli.py starts an interactive session that prints type, area, urgency, risk, action, reply, sources and reason for each ticket.

## Design decisions
Hybrid search: keyword search catches exact terms, embeddings catch meaning, and rank fusion combines both without comparing their different score scales.
Top 8 chunks: with 4, the right article often ranked fifth and the agent wrongly escalated; raising it lifted status accuracy from 5/10 to 9/10.
Strict JSON output: fixed keys let the batch script write the required CSV and make every decision explainable through a justification field.
Escalation policy: risk is a label, not a trigger. The agent escalates only when the docs do not cover the issue, it is an outage, or a human must act on a specific account.
Failure handling: temporary API errors (503, 429) are retried with exponential backoff; if a ticket still fails it is escalated rather than guessed.
Known limits: results vary slightly between runs, and the evaluation set has only 10 labelled tickets.