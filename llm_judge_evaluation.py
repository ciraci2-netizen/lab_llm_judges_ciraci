import json
import os
import time
from statistics import mean
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# -----------------------------
# Test dataset
# -----------------------------
test_cases = [
    {"id": 1, "prompt": "Does the X200 wireless headset support Bluetooth 5.0 and what is the battery life?"},
    {"id": 2, "prompt": "I bought shoes last week but they don’t fit. Can I return them and get a refund?"},
    {"id": 3, "prompt": "Your delivery service is terrible. My order is late again!"},
    {"id": 4, "prompt": "I need a laptop for graphic design under $1200. What would you recommend?"},
    {"id": 5, "prompt": "My order hasn't arrived yet."}
]

# -----------------------------
# Generate chatbot response
# -----------------------------
def generate_chatbot_answer(question):

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful retail customer support assistant."},
            {"role": "user", "content": question}
        ]
    )

    return response.choices[0].message.content


# -----------------------------
# LLM judge
# -----------------------------
def evaluate_with_judge(question, answer):

    judge_prompt = f"""
You are an impartial evaluator reviewing a retail customer support chatbot response.

Evaluate according to:

1. Accuracy
2. Completeness
3. Tone

Customer Question:
{question}

Chatbot Response:
{answer}

Return JSON:

{{
"score": 1-5,
"reasoning": "...",
"accuracy": true/false,
"completeness": true/false,
"tone": true/false
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an AI evaluation judge."},
            {"role": "user", "content": judge_prompt}
        ]
    )

    return response.choices[0].message.content


# -----------------------------
# Run evaluation
# -----------------------------
results = []
scores = []
times = []

start_total = time.time()

for case in test_cases:

    print(f"Running test case {case['id']}...")

    start = time.time()

    answer = generate_chatbot_answer(case["prompt"])
    evaluation = evaluate_with_judge(case["prompt"], answer)

    end = time.time()
    elapsed = end - start

    times.append(elapsed)

    # try extracting score
    try:
        parsed = json.loads(evaluation)
        score = parsed["score"]
    except:
        score = None

    scores.append(score)

    results.append({
        "id": case["id"],
        "prompt": case["prompt"],
        "model_answer": answer,
        "evaluation": evaluation,
        "time_seconds": elapsed
    })

end_total = time.time()

# -----------------------------
# Aggregate statistics
# -----------------------------
valid_scores = [s for s in scores if s is not None]

summary = {
    "num_tests": len(test_cases),
    "average_score": mean(valid_scores) if valid_scores else None,
    "min_score": min(valid_scores) if valid_scores else None,
    "max_score": max(valid_scores) if valid_scores else None,
    "average_time_seconds": mean(times),
    "total_time_seconds": end_total - start_total
}

# -----------------------------
# Save results
# -----------------------------
output = {
    "results": results,
    "summary": summary
}

with open("evaluation_results.json", "w") as f:
    json.dump(output, f, indent=2)

# -----------------------------
# Print report (Passaggio 11)
# -----------------------------
print("\n--- Evaluation Summary ---")
print(f"Total test cases: {summary['num_tests']}")
print(f"Average score: {summary['average_score']}")
print(f"Min score: {summary['min_score']}")
print(f"Max score: {summary['max_score']}")
print(f"Average evaluation time: {summary['average_time_seconds']:.2f} sec")
print(f"Total time: {summary['total_time_seconds']:.2f} sec")

print("\nDetailed results saved to evaluation_results.json")