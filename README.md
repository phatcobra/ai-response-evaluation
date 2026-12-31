# AI Response Evaluation Dashboard

[![Dashboard checks](https://github.com/phatcobra/ai-response-evaluation/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/phatcobra/ai-response-evaluation/actions/workflows/test.yml)

**Three different trios of models covered 13/13 observed patterns, matching all nine models.** No pair did. All three trios included Gemma 4 12B. These results come from saved runs on three synthetic tasks.

**[Try the live demo in 30 seconds](https://phatcobra.github.io/ai-response-evaluation/)** · [Download the offline version](https://github.com/phatcobra/ai-response-evaluation/archive/refs/heads/main.zip) · [Read the separate eight-model study](shortlist-study.pdf)

1. Select **Example trio**. The dashboard shows **13/13**.
2. Uncheck **Gemma 4 12B**. Coverage drops to **12/13**. Only lunch pattern **L2** disappears.
3. Select **All nine**, then uncheck Gemma again. Even the other eight models together miss L2.

Independent, AI-assisted project by Alexander Meisel.

## 1. Which models would I test next?

Gemma was the only model to produce a valid lunch plan that passed both L2 checks. One check required 36 fruit portions. The other limited the order to five cartons. The checks ran separately.

![Nine models across thirteen observed stress-test patterns. The two leaders cover nine each, but Gemma alone covers lunch pattern L2.](coverage.png)

### How the comparison works

I grouped valid delivery, lunch and news plans by the checks they passed. Two plans with the same outcomes count as one pattern. The Python script reads the [coverage table](data/coverage.csv) and counts each pattern once per team across all **511 nonempty combinations** of the nine models. The dashboard lets you change the team and inspect the missing patterns without calling a model.

I would compare a trio with the full group on fresh tasks before paying for a larger rollout. Track missed cases, cost and time. These exploratory results establish neither future performance nor savings.

[How the results were scored](METHODS.md) · [Reproduce the comparison](#usage)

## 2. How can a reviewer get more distinct answers?

A separate replay used published responses from **eight models on 40 questions**. Each rule could pick five eligible answers per round for four rounds, without seeing future lists.

| Rule on ordinary lists | Average distinct answer-key matches per 20 available slots |
| --- | ---: |
| First eligible answers | 6.43 |
| Uniform random selection, expected | 13.41 |
| Prioritize answers not previously selected | **18.10** |

Prioritizing new answers produced 4.69 more matches on average than expected from random selection. With the same rule, lists generated with probability estimates averaged 18.19. I would try tracking previous picks before changing the prompt. If all lists arrive together, I would remove duplicates across the entire pool.

[One-page case study](shortlist-study.pdf) · [Summary data](data/shortlists.csv) · [Source and limitations](METHODS.md)

## Installation

[Open the dashboard](https://phatcobra.github.io/ai-response-evaluation/) in a browser or [download the ZIP](https://github.com/phatcobra/ai-response-evaluation/archive/refs/heads/main.zip), extract it and open **index.html**. The dashboard needs no server, account or API keys.

To recompute the results, use Python 3.10 or later. The scripts need only the standard library. CI uses Python 3.12. Work in the extracted folder or clone the repository.

```sh
git clone https://github.com/phatcobra/ai-response-evaluation.git
cd ai-response-evaluation
```

## Usage

Run both commands from the repository root.

```sh
python analyze.py
python shortlist.py
```

Use `python3` if that is how your system names Python. The first command prints all three smallest teams covering the 13 patterns and recomputes the shortlist averages. The second runs fictional examples, including one where prioritizing new answers loses to random selection in expectation. Neither command calls a model.

## Testing

Run `python -m unittest -v` to check the calculations and compare the data embedded in the offline dashboard against the CSV files. These tests cannot establish how the models would perform on fresh tasks.

For the full development checks, use [uv](https://docs.astral.sh/uv/) with Python 3.12. The lockfile records the development tools. Only the setup step needs to fetch dependencies.

```sh
uv sync --locked --extra dev --no-install-project
uv run --no-sync ruff check .
uv run --no-sync ruff format --check .
uv run --no-sync mypy analyze.py shortlist.py
uv run --no-sync python -m pytest -q --cov=analyze --cov=shortlist --cov-branch --cov-report=term-missing --cov-fail-under=90
```

CI also builds a wheel and compares its output byte for byte with the source checkout. See the [contribution guide](CONTRIBUTING.md) and [security policy](SECURITY.md) before submitting changes.

## Publishing

Pull requests check the dashboard and its downloads without publishing. On a push to `main`, GitHub Pages publishes the checked HTML, chart, study PDF and two public CSV files only after the tests and packaging checks pass. The repository's Pages source must be **GitHub Actions**.

## Project scope

I used Codex to build the workbench, implement the comparisons and prepare this portfolio edition. The code and analysis were AI-assisted. This edition presents aggregate results and a small, inspectable demonstration. The private workbench, raw transcripts, model responses and service configuration are excluded. The work is independent of my employers.
