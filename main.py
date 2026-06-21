from dotenv import load_dotenv
from openai import OpenAI

import pandas as pd

load_dotenv()

client = OpenAI()

PROMPT_FIELDS = [
    "Position",
    "Hole Cards",
    "Facing PF Action",
    "PF Act",
    "Flop",
    "F Act",
    "Turn",
    "T Act",
    "River",
    "R Act",
    "Final Hand",
    "Won",
    "Pot (BB)",
]

ACTION_MAP = {
    "F": "Fold",
    "C": "Call",
    "R": "Raise",
    "B": "Bet",
    "X": "Check",
    "XRC": "Check-Raise Call",
    "XR": "Check-Raise",
    "XC": "Check-Call",
    "XF": "Check-Fold",
}


def build_prompt(row: pd.Series) -> str:
    lines = []
    for field in PROMPT_FIELDS:
        value = row[field]
        if field in ["PF Act", "F Act", "T Act", "R Act"]:
            value = ACTION_MAP.get(value, value)
        if pd.isna(value) or value == "":
            value = "N/A"
        lines.append(f"{field}: {value}")
    hand_summary = "\n".join(lines)
    prompt = f"""
You are an expert poker coach with strong knowledge of GTO and exploitative strategy.

Analyze the following poker hand.

Provide:

1. Strategic assessment.
2. Major mistakes (if any).
3. Better alternatives.
4. Score from 1 to 10.

Hand:

{hand_summary}
"""
    return prompt


def audit_hand(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
    )

    return response.choices[0].message.content


# Leer CSV
df = pd.read_csv("poker_hands.csv")

selected_columns = [
    "Hand #",
    "Site",
    "Stake",
    "Won",
    "Final Hand",
    "Hole Cards",
    "Position",
    "Facing PF Action",
    "PF Act",
    "Flop",
    "F Act",
    "Bet F",
    "Turn",
    "T Act",
    "My C Bet T",
    "River",
    "R Act",
    "My C Bet R",
    "Winner",
    "Winning Hand",
    "Pot (BB)",
]

df_selected = df[selected_columns]

df_test = df_selected.head(3).copy()

analyses = []

for _, row in df_test.iterrows():
    print(f"Analyzing hand {row['Hand #']}...")
    prompt = build_prompt(row)
    analysis = audit_hand(prompt)
    analyses.append(analysis)

df_test["AI_Analysis"] = analyses

df_test.to_csv("audited_hands_sample.csv", index=False)

print("Done. File saved as audited_hands_sample.csv")