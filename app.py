from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

print("Paste your article below.")
print("Type END on a new line when finished.\n")

lines = []

while True:
    line = input()

    if line.upper() == "END":
        break

    lines.append(line)

text = "\n".join(lines)

prompt = f"""
Summarize the following text into 5 bullet points.

Text:

{text}
"""

response = client.responses.create(
    model="gpt-4.1-mini",
    input=prompt
)

print("\nSummary\n")
print(response.output_text)