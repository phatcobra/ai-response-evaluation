# Evidence and limits

## Model comparison on three synthetic development tasks

The underlying experiment used nine model configurations on three tasks. Each model had three rounds per task and four proposal slots per round. Later rounds included feedback on previous proposals. Checks tested single changes separately. A valid solution had to meet the base requirements and avoid prohibited defaults. Reordered versions of a solution counted once.

The portfolio uses only recorded model proposals. It excludes the relay between models and additions from the software search. The original parser rejected one model's outputs with a trailing end marker. After that issue appeared, the workbench accepted one terminal marker on complete replies across models and reran affected follow-ups. This analysis uses the corrected results. It is exploratory.

In [coverage.csv](data/coverage.csv), a 1 means at least one valid proposal passed exactly the changes listed for that task and pattern. A 0 means that pattern was absent from that model’s saved proposals. The second column counts distinct valid solutions for each model before grouping equal patterns. Counts cannot be added across models because outputs overlap.

| ID | Task | Changes passed, one at a time |
| --- | --- | --- |
| N1 | News | Bookings withdrawn |
| N2 | News | Bookings withdrawn, site withdrawn |
| N3 | News | Site withdrawn |
| N4 | News | Staff withdrawn |
| R1 | Delivery | Road closures A, B, C, E, G |
| R2 | Delivery | Road closures A, B, C, F, G |
| R3 | Delivery | Road closures A, B, D, E, F |
| R4 | Delivery | Road closures A, B, D, F, G |
| R5 | Delivery | Road closures A, C, D, E, F |
| R6 | Delivery | Road closures A, C, D, E, G |
| R7 | Delivery | Road closures A, C, D, F, G |
| L1 | Lunch | Need 28 wraps, only five cartons fit |
| L2 | Lunch | Need 36 fruit portions, only five cartons fit |

For each of 2⁹ − 1 = 511 nonempty subsets, the analysis takes the union of covered columns. Three trios cover all 13. A smaller team can match the observed patterns while missing individual solutions. These were post-hoc comparisons on known tasks with a single sequence of seeds. Two entries are sizes of the same Llama family. Validate on new problems before making a vendor decision.

## Separate shortlist replay on public research

The sources are Zhang et al., [Verbalized Sampling](https://arxiv.org/abs/2510.01171), the [archived outputs](https://huggingface.co/datasets/CHATS-Lab/Verbalized-Sampling-Open-Ended-QA/tree/33f66f136b1e66daa3d37ee2084db97d1dcf194b) and [reference groups](https://github.com/CHATS-lab/verbalized-sampling/blob/8ffec17a813825ee9be9fd4066ba983ff93541eb/data/state_name.json). The calculations below are a separate analysis of those outputs.

The original replay resolved aliases against the reference key, removed unmatched answers and excluded up to three common groups found in the first 20 single responses. Each list condition supplied four later lists per model and question. Each list was limited to 20 input positions before matching. The three selection rules saw the same eligible lists within each condition. Duplicates within a round counted once. Unfilled slots expired.

- **First eligible** keeps input order.
- **Expected random** draws uniformly without replacement within each round. For a group present in a round with n eligible groups and k picks, its probability of being missed is (n − k) / n. Multiply those probabilities across independent rounds where it appeared. Subtract the product from one. Sum over groups for the expected distinct count.
- **Prefer new** puts unseen selections first, then fills spare places with returning answers. The rule keeps input order within both groups and has no access to future lists.

[shortlists.csv](data/shortlists.csv) contains per-model totals for ordinary lists and lists elicited with probability estimates. Each source has the same 320 model–question pairs. Divide each method’s total by 320, counting each question and model once. The ordinary condition filled 6,349 of 6,400 possible places. Its 5,792 distinct matches sum separately across pairs, giving 18.1 per pair. Win, tie and loss counts compare the prefer-new count with the random expectation on each pair. No individual response is distributed here.

The random baseline was added after seeing the first comparison. The analysis measures variety among previously verified answers. It cannot establish better reasoning, reduced user agreement, model accuracy or business impact. Real workflows would need a way to verify answers and resolve aliases before selection.

## Reproduction boundary

The supplied tables let you recompute the summaries and every model subset. They cannot recreate the original model runs, check the individual source labels, or recompute the random baseline per archived question. The Python example independently demonstrates the formula on fictional inputs. Its test suite also checks the result by enumerating possible draws.
