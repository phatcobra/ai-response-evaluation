# AI Response Evaluation Dashboard

**[Open the interactive dashboard](https://phatcobra.github.io/ai-response-evaluation/)** · [Read the separate eight-model study](shortlist-study.pdf) · [Download the offline version](https://github.com/phatcobra/ai-response-evaluation/archive/refs/heads/main.zip)

Which models deserve a second test? How can reviewers see fewer repeated answers without generating more? The dashboard explores the first question. The PDF covers the second using a separate set of saved responses.

Independent, AI-assisted project by Alexander Meisel.

## 1. Which models would I test next?

Nine models proposed solutions for three synthetic tasks involving deliveries, lunch supplies and news selection. Valid solutions were grouped by which changes they could withstand. For example, two lunch plans with different ingredients count as one pattern if they pass exactly the same stress checks.

![Nine models across thirteen observed stress-test patterns. The two leaders cover nine each, but Gemma alone covers lunch pattern L2.](coverage.png)

Across **511 nonempty model combinations**, three different trios covered all 13 observed patterns. No pair did. Gemma appeared in all three. These are overlapping combinations of the same saved runs.

**My recommendation:** compare a trio with the full group on fresh tasks before paying for a larger rollout. Track missed cases, cost and time. These exploratory results establish neither future performance nor savings.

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

## Try it

[Open the dashboard](https://phatcobra.github.io/ai-response-evaluation/) and deselect Gemma to see which lunch plan disappears. To try it offline, [download the ZIP](https://github.com/phatcobra/ai-response-evaluation/archive/refs/heads/main.zip), extract it and open **index.html** in a browser. No login, credentials or model calls are needed.

For the calculations, use Python 3.10 or later from the extracted folder. There are no third-party dependencies.

```sh
python3 analyze.py
python3 shortlist.py
python3 -m unittest -v
```

The first script recomputes team coverage and shortlist averages from the two summary files. The second illustrates selection on fictional examples, including a case where the rule loses to random choice. The tests cover the calculations. They do not validate the underlying models or the quality of a new prompt.

## Project scope

I used Codex to build the workbench, implement the comparisons and prepare this portfolio edition. The code and analysis were AI-assisted. This edition presents aggregate results and a small, inspectable demonstration. The private workbench, raw transcripts, model responses and service configuration are excluded. The work is independent of my employers.
