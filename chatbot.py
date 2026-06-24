
import os
import json
from groq import Groq

# Store your API key in an environment variable:
# Windows:
# set GROQ_API_KEY=your_key_here
#
# Linux/Mac:
# export GROQ_API_KEY=your_key_here
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """
You are a data extraction assistant.

Always respond with valid JSON only.

Rules:
- All values must be lowercase.
- Never explain your answer.
- issue_type must be a single word with no spaces.
- sentiment must be one of:
  happy, frustrated, angry, disappointed, neutral
  If the input is not a customer complaint or support issue, return exactly this: {"error": "not a support message"}

Return exactly these fields:
{
    "sentiment": "",
    "issue_type": "",
    "priority": "",
    "order_id": "",
    "summary": ""
}

No extra text.
No markdown.
No code blocks.
"""
chat_history = []


while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    chat_history.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    recent_history = chat_history[-20:]

    payload = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ] + recent_history

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=payload,
        temperature=0
    )

    reply = response.choices[0].message.content

    try:
      data = json.loads(reply)
      print("\nExtracted Data:")
      print(json.dumps(data, indent=4))

      if data.get("error"):
        print("Normal conversation, not a support message")
      else:
        if data["priority"] == "high":
            print("\n🚨 HIGH PRIORITY ISSUE")
        if data["sentiment"] == "angry":
            print("⚠️ CUSTOMER IS ANGRY")

        chat_history.append({"role": "assistant", "content": reply})

    except json.JSONDecodeError:
         print("\nInvalid JSON returned:")
         print(reply)
         if data.get("error"):
           print("Normal conversation, not a complaint")
         else:
            pass