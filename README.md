# rag-eval

Measure retrieval quality for local RAG indexes with recall, MRR, citation coverage and regression reports.

![CI](https://github.com/piolpro/rag-eval/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`rag-eval` evaluates retrieval systems against explicit relevance judgments. It reports recall@k, reciprocal rank, citation coverage and per-query failures so retrieval regressions are visible before answer quality is judged.

## Features

- Recall@k and mean reciprocal rank
- Citation/source coverage checks
- JSONL evaluation datasets
- Regression comparison between runs
- Works with any retriever that can emit ranked source IDs

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
rag-eval evaluate cases.jsonl --k 5 --output report.json
rag-eval compare baseline.json report.json
```

Use the same positive `--k` for both reports; comparisons reject mixed cutoffs. Add `--fail-on-regression` to compare for CI: exit 1 on lower per-case recall or missing baseline cases. Reports list added and missing cases.

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
