"""
Day 077 - AI Log Parser
src/schema_infer.py

Analyzes log line samples to deduce structure columns and schemas.
"""

import os
import json
import openai
from dotenv import load_dotenv

load_dotenv()

def infer_log_schema(log_samples: list) -> dict:
    """Queries OpenAI to analyze log formats and return list of field columns."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return {"columns": ["timestamp", "level", "message"]}
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Systems Log Architect.\n"
        "Examine the log samples. Deduce the semantic schema fields present in each line.\n"
        "Return a JSON object containing exactly:\n"
        "{\n"
        "  \"columns\": [\"column_name_1\", \"column_name_2\"]\n"
        "}"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(log_samples)}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content.strip())
    except Exception as e:
        print(f"⚠️ Schema inference failed: {e}")
        return {"columns": ["timestamp", "level", "message"]}
