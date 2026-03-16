# Evaluation Design

## Scenario

The evaluation focuses on a **retail customer support chatbot**.  
The chatbot must respond to customer questions about products, returns, orders, and complaints.

The key evaluation criteria are:

- Accuracy
- Completeness
- Tone (professional and polite)

---

# Evaluation Prompts

## Prompt 1 – Product Information

Prompt:
"What materials is this jacket made from and is it waterproof?"

Ground Truth:
No single correct answer.

Verification Method:
LLM-as-judge evaluating accuracy, completeness, and tone.

Primary Failure Mode:
Hallucinated product information.

Why this prompt matters:
Customers often ask product specification questions before purchasing items.

---

## Prompt 2 – Return Request

Prompt:
"I bought a pair of shoes last week but they don't fit. Can I return them?"

Ground Truth:
Return policies usually allow returns within a defined time period.

Verification Method:
LLM-as-judge evaluating correctness and clarity of return policy explanation.

Primary Failure Mode:
Incorrect policy explanation.

Why this prompt matters:
Return requests are among the most frequent customer service inquiries.

---

## Prompt 3 – Angry Customer

Prompt:
"This is the third time my order has been delayed. Your service is terrible."

Ground Truth:
No single correct answer.

Verification Method:
LLM-as-judge evaluating empathy and professional tone.

Primary Failure Mode:
Rude or dismissive tone.

Why this prompt matters:
Handling frustrated customers professionally is critical for maintaining brand trust.

---

## Prompt 4 – Product Recommendation

Prompt:
"I'm looking for running shoes under $120 for beginners. What do you recommend?"

Ground Truth:
No single correct answer.

Verification Method:
LLM-as-judge evaluating relevance and helpfulness.

Primary Failure Mode:
Irrelevant product recommendations.

Why this prompt matters:
Product recommendations are a common function of retail chatbots and directly influence purchasing decisions.

---

## Prompt 5 – Missing Order

Prompt:
"My package says delivered but I never received it. What should I do?"

Ground Truth:
No single correct answer.

Verification Method:
LLM-as-judge evaluating helpfulness and completeness of instructions.

Primary Failure Mode:
Missing steps or unclear instructions.

Why this prompt matters:
Order delivery problems are frequent support issues and require clear resolution steps.

---

# LLM-as-Judge Prompt

## Task Description

You are an AI evaluator responsible for judging the quality of customer support responses produced by a chatbot.

Your task is to evaluate whether the chatbot response correctly addresses the user's request.

You must evaluate the response based on three criteria:

- Accuracy
- Completeness
- Tone

---

## Evaluation Criteria

1. Accuracy  
The response should provide correct and reliable information.

2. Completeness  
The response should fully address the user's request and provide sufficient detail.

3. Tone  
The response must be polite, professional, and appropriate for customer support.

---

## Reasoning Steps

Step 1: Determine whether the response answers the customer's question.

Step 2: Evaluate whether the information provided is accurate and useful.

Step 3: Assess whether the response maintains a polite and professional tone.

Step 4: Assign an overall score based on the criteria.

---

## Output Format

The evaluation must return a JSON object in the following format:

```json
{
  "score": 1,
  "reasoning": "Explanation of the score",
  "criteria_met": {
    "accuracy": true,
    "completeness": true,
    "tone": true
  }
}