"""
Day 077 - AI Log Parser
src/code_gen.py

Generates and validates regex parsing statements to structure semi-formatted logs.
"""

import os
import re
import openai
from dotenv import load_dotenv

load_dotenv()

BLOCKED_KEYWORDS = ["import", "sys", "os", "subprocess", "eval", "exec", "__import__", "builtins", "shutil"]

def is_safe_code(regex_pattern: str) -> bool:
    """Validates that regex expression does not contain malicious python imports."""
    pat_clean = regex_pattern.lower()
    for keyword in BLOCKED_KEYWORDS:
        if keyword in pat_clean:
            return False
    return True

def generate_parsing_regex(log_samples: list, schema: dict) -> str:
    """Queries OpenAI to write a highly optimized Python regex to parse logs."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Fallback regex for standard logs: [2023-10-31] INFO: Hello
        return r"^\[(?P<timestamp>[^\]]+)\]\s+(?P<level>\w+):\s+(?P<message>.*)$"
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are an expert Python Regex engineer.\n"
        "Examine the log samples and the target schema columns.\n"
        "Write a single regular expression using named capture groups (?P<group_name>...) matching the schema.\n"
        "Rules:\n"
        "1. Capture group names MUST match the schema columns exactly.\n"
        "2. Avoid ReDoS patterns.\n"
        "3. Return ONLY the raw regex pattern string, with no code fences or quote wrappers."
    )
    
    user_prompt = f"Schema Columns: {schema.get('columns', [])}\nLog Samples:\n" + "\n".join(log_samples)
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1
        )
        pattern = response.choices[0].message.content.strip()
        if is_safe_code(pattern):
            return pattern
    except Exception as e:
        print(f"⚠️ Regex code generation failed: {e}")
        
    return r"^\[(?P<timestamp>[^\]]+)\]\s+(?P<level>\w+):\s+(?P<message>.*)$"
