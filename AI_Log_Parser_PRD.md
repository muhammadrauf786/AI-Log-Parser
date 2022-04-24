# Product Requirements Document (PRD)

**Project Title:** Day 077 - AI Log Parser
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** DevOps, Security Analysts.

## 1. Executive Summary & Objective
System logs (like Nginx, AWS CloudTrail) are semi-structured text. Instead of writing complex `grok` patterns or Regex, the "AI Log Parser" takes a sample of raw logs, uses an LLM to automatically deduce the schema (Timestamp, IP, Endpoint, Status Code), and generates a Python parsing function to convert millions of log lines into a structured Pandas DataFrame.

## 2. Core Features & Capabilities
- **Schema Deduction:** LLM infers the structure of the log without human intervention.
- **Code Generation:** LLM writes a highly optimized Python regex/split function to parse the log.
- **High-Speed Execution:** The generated function is applied locally to process huge log files rapidly, avoiding API rate limits.
- **CSV Export:** Saves the structured dataframe to `.csv` or `.parquet`.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Code-Generating Pipeline.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_077_AI_Log_Parser/
├── Day_077_AI_Log_Parser_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── schema_infer.py
│   ├── code_gen.py
│   └── parser_runner.py
└── tests/
    ├── __init__.py
    └── test_parser.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "DevOps Engineering" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Start AI Log Parser`.
  - **Commit 2:** Message: `Add LLM schema inference and code generation`.
  - **Commit 3:** Message: `Add execution engine to process logs into Pandas DataFrames`.

## 5. Security & Edge Cases
- **Malicious Code Execution:** Since the AI generates Python parsing logic, it must be executed in a restricted environment or strictly checked to only contain string manipulation methods (no OS or network calls).
