# AI Log Parser

Turns messy system logs into structured data — without writing complex regex.

## What it does

- Takes a sample of raw logs (Nginx, AWS CloudTrail, and similar) and uses an LLM to automatically deduce the schema (timestamp, IP, endpoint, status code)
- Generates an optimized Python parsing function for that schema
- Applies the function locally to convert millions of log lines into a structured Pandas DataFrame — fast, with no API rate limits on the bulk work
- Exports the structured data to `.csv` or `.parquet`

## Features

- **Schema deduction:** The LLM infers the log structure with no human intervention
- **Code generation:** The LLM writes a highly optimized Python regex/split parser
- **High-speed execution:** Generated code runs locally on huge log files
- **CSV export:** Structured dataframe saved as `.csv` or `.parquet`

## Tech Stack

- Python 3.9+
- `argparse` for the command-line interface
- `python-dotenv`, `openai`, `pandas`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Point the parser at a sample of your log file — it infers the schema and generates the parser
4. Run the generated parser over the full log and export the structured dataframe

## Project Structure

- `src/schema_infer.py` — LLM schema deduction
- `src/code_gen.py` — parser code generation
- `src/parser_runner.py` — runs the generated parser over log files

## License

MIT — see the LICENSE file.
