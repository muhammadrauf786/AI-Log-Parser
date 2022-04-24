"""
Day 077 - AI Log Parser
src/parser_runner.py

Applies generated regex patterns to log datasets to structure them into DataFrames.
CLI entry point.
"""

import sys
import re
import argparse
import pandas as pd
from pathlib import Path

from .schema_infer import infer_log_schema
from .code_gen import generate_parsing_regex

def parse_log_lines(log_lines: list, pattern: str) -> pd.DataFrame:
    """Compiles the regex pattern and parses log lines into a DataFrame."""
    compiled = re.compile(pattern)
    parsed_records = []
    
    for line in log_lines:
        match = compiled.search(line.strip())
        if match:
            parsed_records.append(match.groupdict())
        else:
            # Fallback record
            parsed_records.append({"unparsed": line.strip()})
            
    return pd.DataFrame(parsed_records)

def main():
    parser = argparse.ArgumentParser(description="AI Log Parser")
    parser.add_argument("log_file", type=Path, help="Path to raw system log file.")
    parser.add_argument("--output", "-o", type=Path, default=Path("parsed_logs.csv"), help="Output CSV path.")
    
    args = parser.parse_args()
    
    if not args.log_file.exists():
        print(f"❌ File not found at {args.log_file}")
        sys.exit(1)
        
    with open(args.log_file, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
        
    if not lines:
        print("❌ Error: Log file is empty.")
        sys.exit(1)
        
    # Take sample for analysis
    sample_lines = [l.strip() for l in lines[:5] if l.strip()]
    
    print("🧠 Querying AI to deduce log format schema...")
    schema = infer_log_schema(sample_lines)
    print(f"⚙️ Deduced Columns: {schema.get('columns', [])}")
    
    print("🧠 Generating high-speed regex parsing pattern...")
    pattern = generate_parsing_regex(sample_lines, schema)
    print(f"⚙️ Parsing Pattern: r'{pattern}'")
    
    print("🚀 Structuring log lines into DataFrame...")
    parsed_df = parse_log_lines(lines, pattern)
    
    parsed_df.to_csv(args.output, index=False)
    print(f"🎉 Structured logs written to: {args.output}")

if __name__ == "__main__":
    main()
