# AI Response Evaluation Dashboard

[![Dashboard checks](https://github.com/phatcobra/ai-response-evaluation/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/phatcobra/ai-response-evaluation/actions/workflows/test.yml)

**[Live demo](https://phatcobra.github.io/ai-response-evaluation/)** · [Read the separate eight-model study](shortlist-study.pdf) · [Download the offline version](https://github.com/phatcobra/ai-response-evaluation/archive/refs/heads/main.zip)

Which models deserve a second test? How can reviewers see fewer repeated answers without generating more? The dashboard explores the first question. The PDF covers the second using a separate set of saved responses.

Independent, AI-assisted project by Alexander Meisel.

## 1. Which models would I test next?

Nine models proposed solutions for three synthetic tasks involving deliveries, lunch supplies and news selection. Valid solutions were grouped by which changes they could withstand. For example, two lunch plans with different ingredients count as one pattern if they pass exactly the same stress checks.

![Nine models across thirteen observed stress-test patterns. The two leaders cover nine each, but Gemma alone covers lunch pattern L2.](coverage.png)

Across **511 nonempty model combinations**, three different trios covered all 13 observed patterns. No pair did. Gemma appeared in all three. These are overlapping combinations of the same saved runs.

I would compare a trio with the full group on fresh tasks before paying for a larger rollout. Track missed cases, cost and time. These exploratory results establish neither future performance nor savings.

[Coverage data](data/coverage.csv) · [How the results were scored](METHODS.md)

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

In the dashboard, deselect Gemma. Lunch pattern L2 disappears even with the other eight models selected. Select Gemma again to restore it.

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

## Project scope

I used Codex to build the workbench, implement the comparisons and prepare this portfolio edition. The code and analysis were AI-assisted. This edition presents aggregate results and a small, inspectable demonstration. The private workbench, raw transcripts, model responses and service configuration are excluded. The work is independent of my employers.
