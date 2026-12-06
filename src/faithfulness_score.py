import re

def calculate_faithfulness(context, answer):

    context_words = set(
        re.findall(r"\w+", context.lower())
    )

    answer_words = set(
        re.findall(r"\w+", answer.lower())
    )

    overlap = len(
        context_words.intersection(answer_words)
    )

    total = len(answer_words)

    if total == 0:
        return 0

    score = (overlap / total) * 100

    return round(score, 2)


context = """
Students at MBZUAI receive full scholarships,
accommodation and health insurance.
"""

answer = """
Students at MBZUAI receive full scholarships.
"""

score = calculate_faithfulness(
    context,
    answer
)

print("Faithfulness Score:", score, "%")

if score >= 70:
    print("Status: Grounded ✅")
else:
    print("Status: Potential Hallucination ⚠")