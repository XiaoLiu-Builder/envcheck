<div align="center">

# envcheck

**Keep `.env` and `.env.example` consistent: missing, extra, placeholder and duplicate keys.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Cross%20Platform-lightgrey.svg)](#)
[![Status](https://img.shields.io/badge/status-MVP-orange.svg)](#roadmap)

[English](./README.md) · [简体中文](./README.zh-CN.md)

</div>

## Why

A project ships a `.env.example` so newcomers know which variables to set, but the two
files drift over time: a required variable is never copied over, a key lingers in `.env`
that the example doesn't list, values are still placeholders like `your_api_key`, or a key
is duplicated and a line is malformed. A teammate then clones the repo and hits a runtime
error instead of a clear config checklist.

**envcheck** parses both files and diffs them: keys missing in `.env`, extra keys only in
`.env`, placeholder or empty values, duplicate keys and bad lines. It understands
`export ` prefixes, quoted values and comments, and can exit non-zero on issues so it
gates CI. Pure standard library, offline and private.

## What you get

```text
$ envcheck
Issues: 3
  Missing in .env: PAYMENT_WEBHOOK_SECRET
  Extra in .env: LEGACY_DEBUG
  Placeholder / empty: API_KEY, DATABASE_URL
```

- **Missing keys** — variables present in `.env.example` but absent from `.env`.
- **Extra keys** — variables in `.env` that the example file doesn't document.
- **Placeholder / empty** — values that are blank or still placeholders: `your_…`,
  `changeme`, `xxx`, `<…>`, `todo`, `fixme`, `***`.
- **Duplicate keys** — a key declared more than once in the env file.
- **Malformed lines** — entries without `=` or an empty key.
- **Tolerant parsing** — supports `export KEY=VALUE`, single/double quotes and `#` comments.
- **CI-friendly** — `--fail-on-issue` exits `1` when any issue is found; `--json` and
  `--out` for reports.
- **Offline & private** — runs locally, standard library only.

## Quick start

> Requires Python 3.11+.

### Install from source

```bash
git clone https://github.com/XiaoLiu-Builder/envcheck.git
cd envcheck
pip install -e .
```

### Run without installing

```bash
set PYTHONPATH=src
python -m envcheck
```

## Commands

| Command | What it does |
|---|---|
| `envcheck` | Compare `.env` against `.env.example` in the current folder. |
| `envcheck --env .env --example .env.example` | Use custom env / example paths. |
| `envcheck --json` | Emit a JSON report. |
| `envcheck --out report.txt` | Write the report to a file. |
| `envcheck --fail-on-issue` | Exit `1` when any issue is found. |

## Report fields

| Field | Meaning |
|---|---|
| `missing_in_env` | In example, missing from `.env` |
| `extra_in_env` | In `.env`, absent from example |
| `placeholder_or_empty` | Blank or placeholder value |
| `duplicates` | Key declared more than once |
| `bad_lines` | Malformed entries without `=` |

## Roadmap

- [ ] Suggested values from the example file
- [ ] Type / prefix validation (URLs, ports, booleans)
- [ ] Interpolation and cross-reference checks between variables
- [ ] Ignore list for keys that live only in `.env`
- [ ] Git hook recipe and pre-commit integration

## Contributing

Issues and PRs are welcome. Keep the standard-library-first principle: a new hard
dependency needs a good reason.

## License

[MIT](./LICENSE)
