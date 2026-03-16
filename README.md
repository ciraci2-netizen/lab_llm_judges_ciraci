# LLM Evaluation Project – Retail Customer Support Chatbot

## Scenario

This project evaluates a Large Language Model (LLM) used as a customer support chatbot for a retail company.

The chatbot is expected to assist customers with:
- product questions
- return and refund requests
- order issues
- customer complaints

The main requirements for the system are:

- **Accuracy** – answers must contain correct information
- **Completeness** – responses should address the user's request fully
- **Tone** – responses must remain polite and professional, even with frustrated customers

Potential failure modes include hallucinated information, missing details, or an inappropriate tone.

---

## Approach

To evaluate the system, we designed a **custom mini benchmark** consisting of five realistic customer service scenarios.

Each test prompt simulates a typical interaction a retail chatbot would face in production.

Responses are evaluated using an **LLM-as-a-judge approach**.  
A second language model acts as an evaluator and assesses the quality of each answer according to predefined criteria.

The judge evaluates:

- accuracy
- completeness
- tone

and assigns a **score from 1 to 5**, together with a structured explanation.

---

## Implementation

The evaluation system is implemented in Python using the OpenAI API.

The script performs the following steps:

1. Define a small dataset of test prompts
2. Generate responses using the LLM
3. Evaluate each response using an LLM judge
4. Collect scores and reasoning
5. Save the results in a structured JSON file

---

## How to Run

Install dependencies:
