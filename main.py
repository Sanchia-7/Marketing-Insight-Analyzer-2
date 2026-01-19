import json
import time
from baseline import baseline_triage
from ai_triage import ai_triage

OUTPUT_FILE = "results.json"

def compare_results(baseline: dict, ai: dict) -> dict:
    return {
        "better_system": "AI" if ai["confidence"] > baseline["confidence"] else "Baseline",
        "agreement": (
            ai["category"] == baseline["category"]
            and ai["urgency_level"] == baseline["urgency_level"]
        ),
        "confidence_delta": round(
            ai["confidence"] - baseline["confidence"], 2
        )
    }


def main():
    print("\n=== Customer Feedback Triage System ===")
    print("Type customer feedback and press Enter:\n")

    user_input = input("> ")

    # Baseline
    start_baseline = time.time()
    baseline_result = baseline_triage(user_input)
    baseline_latency = time.time() - start_baseline

    # AI
    start_ai = time.time()
    ai_result = ai_triage(user_input)
    ai_latency = time.time() - start_ai

    # Compare
    comparison = compare_results(baseline_result, ai_result)

    final_output = {
        "input": user_input,
        "baseline": {
            "output": baseline_result,
            "latency_seconds": baseline_latency
        },
        "ai": {
            "output": ai_result,
            "latency_seconds": ai_latency
        },
        "comparison": comparison
    }

    # Save JSON
    with open(OUTPUT_FILE, "w") as f:
        json.dump(final_output, f, indent=2)

    print("\n=== Results ===")
    print(json.dumps(final_output, indent=2))
    print(f"\nSaved to {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
