# AI Customer Support Agent

## Overview

AI Customer Support Agent is an end-to-end refund automation system that processes customer refund requests using a LangGraph-powered agent workflow, policy validation tools, and Gemini-generated customer responses.

The system evaluates refund eligibility based on company refund policies and provides transparent reasoning logs for administrators.

## Features
### Customer Experience

* Submit refund requests through a chat interface
* Receive AI-generated customer support responses
* View refund decisions instantly

### Agent Capabilities

* Extract order information from customer requests
* Retrieve customer and order details
* Validate refund requests against company policies
* Generate professional customer-facing responses using Gemini
* Maintain detailed reasoning logs

### Admin Dashboard

* View refund decisions
* Monitor agent reasoning logs
* Inspect customer details
* Inspect order details
* Review manual-review cases

## Refund Policy

The agent follows the following business rules:

1. Refunds are allowed only within 30 days of purchase.
2. Digital products are non-refundable.
3. Orders already refunded cannot be refunded again.
4. Orders above $500 require manual review.
5. Eligible orders are automatically approved.

## Architecture

Customer Chat (Streamlit)
↓
FastAPI Backend
↓
LangGraph Workflow
↓
Tools Layer
├── Order Lookup
├── Customer Lookup
└── Refund Policy Validation
↓
SQLite Database
↓
Gemini Response Generation

## LangGraph Workflow

1. Extract Order ID
2. Fetch Order
3. Fetch Customer
4. Validate Refund Policy
5. Generate AI Response
6. Save Reasoning Logs

## Project Structure

Customer-AI-Agent/

├── agent/
│ ├── graph.py
│ ├── nodes.py
│ ├── state.py
│ ├── tools.py
│ └── llm.py
├── frontend/
│ └── app.py
├── db.py
├── models.py
├── seed_data.py
├── main.py
├── refund_agent.db
├── requirements.txt
└── README.md

## Installation
### Clone Repository

git clone <repository-url>
cd Customer-AI-Agent

### Install Dependencies

pip install -r requirements.txt

### Configure Environment

Create a .env file:
GOOGLE_API_KEY=your_gemini_api_key

### Seed Database

python seed_data.py

### Start FastAPI

uvicorn main:app --reload

### Start Streamlit

streamlit run frontend/app.py

## Example Requests
### Approved Refund

refund order 1

Result:
APPROVED

### Expired Refund

refund order 4

Result:
REJECTED

### Digital Product

refund order 8

Result:
REJECTED

### Manual Review

refund order 10

Result:
MANUAL_REVIEW

## Technologies Used

* Python
* FastAPI
* Streamlit
* LangGraph
* Gemini
* SQLite
* SQLAlchemy

## Future Enhancements

* Voice-based customer interactions
* Function-calling based order extraction
* Human escalation workflow
* Authentication and role management
* Real-time agent monitoring
