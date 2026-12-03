import json

with open(
    "data/code_mixed_queries.json",
    "r",
    encoding="utf-8"
) as f:
    queries = json.load(f)

print("\nCode-Mixed Benchmark\n")

for i, item in enumerate(queries, start=1):
    print(f"{i}. {item['query']}")