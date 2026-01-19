import os
import json
from openai import AzureOpenAI
from dotenv import load_dotenv

load_dotenv()

client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")

def ai_triage(text: str) -> dict:
    system_prompt = """
    You are a customer feedback triage system.

    Return ONLY valid JSON with:
    - category: Complaint | Feature Request | Praise | Question
    - urgency_level: Low | Medium | High
    - suggested_action: Respond | Escalate | Ignore | Forward
    - reasoning: explanation
    - confidence: number between 0 and 1
    """

    response = client.chat.completions.create(
        model=DEPLOYMENT,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text}
        ],
        temperature=0.5
    )

    return json.loads(response.choices[0].message.content)
