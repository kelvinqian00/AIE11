questions = [
    "Where did all elemental beings come from?",
    "Who was Eberhart, and what happened on the expedition to Sal Vindagnyr?",
    "What were all the events that happened in the Golden Apple Archipelago?",
    "What was happening in Mondstadt around the time of the Sakoku Decree?",
    "Why are there seven elements?",
    "Who is Peruere?",
    "Who are the Descenders?",
    "Did Zhongli actually die?",
    "Who challenged the Raiden Shogun to a duel over the Vision Hunt Decree, and what was his name?",
    "Who was the first ruler of the Roman Empire?",
    "Has Neil Armstrong ever met Columbina?",
    "What is an atom?",
    "Please do a barrel roll.",
    "Do you have a Hydro vision?",
    "Do you have tips on how to beat the Spiral Abyss?"
]

import json, requests

url = "http://127.0.0.1:8000/ask"

json_responses = []
markdown_responses = []
for q in questions:
    print("Asking question:", q)
    markdown_str = f"## {q} "
    for i in range(3):
        print(f"Attempt {i+1}...")
        response = requests.post(url, json={"question": q}).json()
        json_responses.append(response)
        markdown_str += f"\n\n### Attempt {i+1}:\n{response['answer']}\n"
    markdown_responses.append(markdown_str)

print("Saving output to files!")

with open("debug_output/responses.json", "w", encoding="utf-8") as f:
    f.write(json.dumps(json_responses))

with open("debug_output/responses.md", "w", encoding="utf-8") as f:
    f.write("\n\n".join(markdown_responses))
