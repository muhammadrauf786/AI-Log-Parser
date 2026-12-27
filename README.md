# AI Log Parser: Log Lines to Table

A command line sketch that deduces a log schema from five sample lines, generates a named group regex, runs it locally over the file, and writes a CSV.

Write-up with honest limits: https://muhammadrauf.com/ai-log-parser-log-parsing-regex/

## Honest scope

- Pipeline credit: two model calls then local regex, JSON mode low temperature, unmatched lines kept in an unparsed column, columns and pattern printed.
- Safety checker is a substring blocklist. Verified a capture group named host is rejected because it contains os, literal connection close rejected too, rejection silently swaps in the fallback pattern. Verified a catastrophic backtracking pattern passes and hangs with no timeout.
- Without a key, or when a call fails, schema and pattern silently become a bracketed timestamp fallback. Verified Nginx access lines become one unparsed column under a success message. No parse rate, no failure exit.
- Schema and pattern never reconciled. Verified duplicate group name crashes, dash in group name crashes, malformed pattern crashes, partial fragment match drops the rest of the line. All values stay strings.
- First five lines define the schema, whole file read into memory, no streaming or gzip support, stack traces never joined, invalid bytes discarded. Verified Parquet filename receives CSV text. Pattern never saved, columns can drift per run.
- Sample lines sent raw and unfenced to a third party model, addresses, tokens and attacker controlled text included, no redaction or review.
- Tests cannot import as committed, verified relative import failure, suite not run in this check. Old README claimed Parquet and millions of lines, licence file was empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Log-Parser.git
cd AI-Log-Parser
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.parser_runner access.log --output parsed_logs.csv
```

## Usage

Use it to draft a regex for inspection, never as an unexamined incident pipeline. Check the parse rate, the group names and the unparsed lines before trusting the table.

## Testing

Syntax checks passed on all four Python files on 28 December 2026. The safety checker and line parser were executed directly with pandas, covering host and close rejections, catastrophic pattern acceptance, Nginx lines under the fallback, mixed and blank lines, duplicate dashed and malformed patterns, partial matching. Fallback executed with stubbed dependencies, Parquet filename verified, catastrophic pattern timed out at three seconds. Existing tests not run, imports fail as committed, pytest model library dotenv not installed. No live model called.

## Build order

1. Report parse rate, exit non zero below a threshold.
2. Refuse without a key, or label fallback output.
3. Replace substring blocklist with pattern validation.
4. Compile and test match pattern against samples first.
5. Reconcile pattern group names with schema columns.
6. Add regex timeout or a linear time engine.
7. Sample more lines, join multiline stack traces.
8. Stream the file, support gzipped rotations.
9. Redact addresses and tokens before sampling.
10. Save the pattern per format, export real Parquet.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep failure behaviour explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
