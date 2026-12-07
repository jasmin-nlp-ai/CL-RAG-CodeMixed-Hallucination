import json

with open("data/passages.json", "r", encoding="utf-8") as f:
    passages = json.load(f)

examples = []

for item in passages:
    text = item["text"]

    examples.append({
        "instruction": f"What is: {text.split(' is ')[0]}?",
        "input": "",
        "output": text
    })

# duplicate with Tenglish style
for item in passages:
    text = item["text"]

    examples.append({
        "instruction": f"{text.split(' is ')[0]} ante enti?",
        "input": "",
        "output": text
    })

# duplicate with Hinglish style
for item in passages:
    text = item["text"]

    examples.append({
        "instruction": f"{text.split(' is ')[0]} kya hai?",
        "input": "",
        "output": text
    })

with open("data/qlora_train.json", "w", encoding="utf-8") as f:
    json.dump(examples, f, indent=2)

print("Examples created:", len(examples))