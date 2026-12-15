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