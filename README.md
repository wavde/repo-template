# {{PROJECT_NAME}}

> **This is a template.** GitHub's "Use this template" button copies the skeleton; then replace `{{PROJECT_NAME}}` placeholders below.

> One-line hook: what this project answers / ships, and why it matters.

![CI](https://github.com/wavde/{{PROJECT_NAME}}/actions/workflows/ci.yml/badge.svg)

## TL;DR

2 to 4 sentences: the question, the method, the result. No fluff.

## Motivation

Why this problem? Who cares? What's the business / scientific framing?

## Approach

- Data: source, size, caveats
- Method: high-level (link to notebook/memo for detail)
- Key assumptions & their risks

## Results

The headline chart goes here. Numbers with confidence intervals, not point estimates.

<!-- Save the headline chart as docs/hero.png and embed it here with ![hero](docs/hero.png). The README check fails on a link to a file that doesn't exist. -->

## Repo layout

```
.
├── notebooks/       # exploratory + final analyses
├── src/             # reusable code
├── data/            # gitignored; see data/README.md for how to fetch
├── docs/            # memos, charts, writeups
└── tests/
```

## How to run

```bash
python -m venv .venv
source .venv/bin/activate    # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
# reproduce:
make run
```

## Limitations & what I'd do next

Be honest. Recruiters and interviewers read this section most carefully.

## License

MIT. See [LICENSE](LICENSE).
