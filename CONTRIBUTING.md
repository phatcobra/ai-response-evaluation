# Contributing to AI Response Evaluation

A good contribution makes one claim easier to check. If a model appears to add a pattern to a group, give the smallest selection that demonstrates the change. For a shortlist calculation, include a tiny set of fictional answers with the expected number of distinct groups. Read the [code of conduct](CODE_OF_CONDUCT.md), [rights notice](LICENSE) and [study methods](METHODS.md) first.

## Setup

Run these commands from the root of a clean checkout. The published calculations and the unit tests use the Python standard library. You can open `index.html` in a browser without a server or an account.

```sh
python analyze.py
python shortlist.py
python -m unittest -v
```

Use the version in `.python-version` and uv to reproduce the development checks. Keep the lock file in sync with intentional changes to the tool dependencies.

```sh
uv sync --locked --extra dev --no-install-project
```

Use fictional examples for reports and tests. Do not paste private prompts, raw conversations, account identifiers or API credentials into issues, commits or screenshots. Follow the [security policy](SECURITY.md) for sensitive findings.

## Code style

Keep calculations separate from presentation. Prefer small functions with type annotations and documented inputs. Preserve the distinction between the two studies. The coverage table describes observed patterns on three tasks. The shortlist analysis measures different answer groups in a separate replay. A higher count in either table does not establish greater accuracy on future tasks.

When changing the coverage calculation, take the union of covered patterns. Summing model counts would double-count overlapping results. For the random selection baseline, use an exact calculation where possible and check it against enumeration on small inputs. Avoid introducing random seeds or network calls into the tests.

## Tests

```sh
uv run --no-sync ruff check .
uv run --no-sync ruff format --check .
uv run --no-sync mypy analyze.py shortlist.py
uv run --no-sync python -m pytest -q --cov=analyze --cov=shortlist --cov-branch
```

Add a regression case that fails with the old behavior. Useful edge cases include a repeated answer group, an invalid indicator or two models that cover the same pattern. If you edit the dashboard, try the example trio and then select every model. Check the covered patterns against [the table](data/coverage.csv). Verify that controls still work by keyboard and on a narrow phone screen. Keep the page self-contained.

## Pull requests

Use a [bug report](.github/ISSUE_TEMPLATE/bug_report.md) or [feature request](.github/ISSUE_TEMPLATE/feature_request.md) to explain a proposed change. Work on a branch and keep the diff focused. State which result changes, why it changes and how you checked it. Document the source and permitted use of any proposed data. Distinguish a correction to an existing summary from a new experiment. Review the staged files before submission and leave out build artifacts and local paths. Include the commands run and any verification still outstanding.
