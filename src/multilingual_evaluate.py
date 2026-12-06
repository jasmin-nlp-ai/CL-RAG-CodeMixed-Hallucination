import json

def evaluate_dataset(file_path, language_name):

    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    total_queries = len(data)

    print("\n==========================")
    print(f"Language: {language_name}")
    print("==========================")
    print(f"Total Queries: {total_queries}")

    for item in data:

        print("\nQuery:")
        print(item["query"])

        print("Expected Answer:")
        print(item["answer"])

    print("\nDataset Loaded Successfully ✅")


evaluate_dataset(
    "data/tenglish_fact_v1.json",
    "Tenglish"
)

evaluate_dataset(
    "data/hinglish_fact_v1.json",
    "Hinglish"
)

evaluate_dataset(
    "data/arabizi_fact_v1.json",
    "Arabizi"
)