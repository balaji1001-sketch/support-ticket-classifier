# Support Ticket Classifier

An AI-powered support ticket classifier that extracts structured data from raw customer complaint text using LLMs and prompt engineering.

## What it does

Paste any customer complaint and it returns clean, structured JSON — sentiment, issue type, priority, order ID, and a summary. Automatically flags high-priority tickets and angry customers.

**Input:**
```
"I ordered a laptop 2 weeks ago and it still hasn't arrived. I've tried calling support three times and no one picks up. Order #45231."
```

**Output:**
```json
{
    "sentiment": "frustrated",
    "issue_type": "delivery",
    "priority": "high",
    "order_id": "45231",
    "summary": "laptop order not received after 2 weeks, support unreachable"
}
```

## Tech stack

- Python
- Groq API (Llama 3.3 70B)
- Prompt engineering — system prompts, schema enforcement, input validation

## Setup

**1. Clone the repo**
```bash
git clone https://github.com/balaji1001-sketch/support-ticket-classifier
cd support-ticket-classifier
```

**2. Create a virtual environment**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux
```

**3. Install dependencies**
```bash
pip install groq
```

**4. Set your Groq API key**
```bash
set GROQ_API_KEY=your_key_here  # Windows
export GROQ_API_KEY=your_key_here  # Mac/Linux
```

**5. Run**
```bash
python chatbot.py
```

## How it works

The system prompt enforces a strict JSON schema, forces lowercase values, defines allowed sentiment categories, and rejects non-support messages entirely. Every response is parsed with `json.loads()` and validated before use.

## Features

- Extracts 5 structured fields from unstructured text
- Flags high priority tickets with a warning
- Detects angry customers
- Rejects unrelated input gracefully
- Runs in a loop — process multiple tickets in one session

## Get a free Groq API key

[console.groq.com](https://console.groq.com)
