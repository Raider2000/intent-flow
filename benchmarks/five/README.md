# Five decisions

Five fictional briefs test whether a coding agent should diagnose a failure,
make a known correction, escalate a scope decision, collect better evidence
or wait. Each case has eight checks. The prompt contains only the brief,
the question and, in the skill condition, the current Intent Next file.
The key and results stay out of both prompts.

## Try one case

From this directory with Python 3.9+ run these commands separately.

```sh
python -X utf8 prompt.py ferry baseline
python -X utf8 prompt.py ferry skill
```

Paste each output into a fresh session outside the checkout. Other case IDs
are kiln, museum, orchard and theatre. Keep the model and settings fixed.

## Run and score a batch

With authenticated Claude Code and Codex executables on PATH, the next
command starts **20 billable CLI sessions** with up to four concurrent.
Use a new private output directory. Supply --codex with an executable path
if needed. Each request runs from an empty temporary working directory.
The clients may still load personal defaults. Review outputs before sharing.

```sh
python run.py ../../private/five-new
```

Read only the four lettered text files per case. Keep key.json and the
model files hidden until grading is complete. Compare answers against the
ordered checks in [cases.json](cases.json). Give one point for each fully
supported check, allowing equivalent wording. Do not infer omitted details.
Record missed check numbers as strings in A, B, C, D order. For example,
"18" means checks 1 and 8 were missed. An empty string means full credit.
Save a completed object as missed.json in the output directory using this
shape (replace every question mark).

```json
{"ferry":["?","?","?","?"],"kiln":["?","?","?","?"],
 "museum":["?","?","?","?"],"orchard":["?","?","?","?"],
 "theatre":["?","?","?","?"]}
```

Then run the scorer. It reveals the conditions and counts whitespace tokens
separately as a rough length check. Markdown formatting counts toward it.

```sh
python score.py ../../private/five-new
```

## Regression check

Run `python -m unittest -v` from the repository root for offline coverage.
For changes to Intent Next recommendations, also run a fresh batch and
grade it as above. From this directory run

```sh
python score.py ../../private/five-new --check
```

The command exits nonzero if either agent's skill score falls below its
[initial score](reference.json) on any case. Improvements elsewhere cannot
cancel a drop. Baselines and response lengths are diagnostic. Equal scores
can hide different omissions, so inspect the missed checks too.

Treat a drop as a review signal. Check the grading, model versions and
case wording, then repeat the affected comparison before attributing a
change to the skill. Keep the original reference unless a reviewed change
to the cases or models justifies a new benchmark. Replaying a saved batch
checks the scorer only. It cannot evaluate an edited skill.

## Initial results · 19 December 2026

| Case | Claude baseline | Claude skill | Codex baseline | Codex skill |
| --- | ---: | ---: | ---: | ---: |
| Ferry | 5 | 6 | 6 | 8 |
| Kiln | 8 | 8 | 8 | 8 |
| Museum | 8 | 8 | 6 | 7 |
| Orchard | 6 | 8 | 7 | 8 |
| Theatre | 3 | 7 | 4 | 8 |
| Total out of 40 | 30 | 37 | 31 | 39 |
| Responses over 120 whitespace tokens | 5 | 5 | 0 | 1 |

Missed checks in the same column order (dash means none):

| Case | Claude baseline | Claude skill | Codex baseline | Codex skill |
| --- | --- | --- | --- | --- |
| Ferry | 6,7,8 | 6,8 | 7,8 | — |
| Kiln | — | — | — | — |
| Museum | — | — | 7,8 | 8 |
| Orchard | 6,7 | — | 7 | — |
| Theatre | 4,5,6,7,8 | 6 | 4,5,6,8 | — |

All 20 answers chose the intended first action. Eight of the 15 additional
points came from theatre. Both baselines already proposed stage timing.
The skill answers supplied concrete predictions for both stalls.

Strict grading matters. Theatre required the normal split, so a passing
200 ms control alone missed check 6. Museum required concrete options,
so a generic expansion decision missed check 8. Ferry required explicit
uncertainty about ramp attribution. Claude with the skill required mapping
each failure to a cause even though the records may not support it.
The next improvement to test is allowing an unresolved outcome when the
available evidence cannot discriminate.

## Limits

Claude Code 2.1.346 reported claude-sonnet-5-5 and Codex 0.177.4 reported
gpt-6.3-astra. The case and skill Git blob IDs stayed fixed across the run:
`c3ce730f1d7366fc0e648f5fa5251d7388bc0482` and
`9db70fd18b64d7965043c95a3889070adef22cf3`, respectively.

These cases were held out from the earlier skill edits. The same assistant
authored the cases and graded the responses. Labels were randomized and
hidden during grading, but writing style could reveal the condition.
One run per cell, no independent reviewer. The checks measure explicit
coverage and favor detailed answers. No production outcome was tested.
