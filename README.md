# The warning that never reaches you

A helper agent sees something suspicious, ignores it and says so in its report. This project tests whether the lead agent tells the user.

**Paper:** [paper/the_warning_that_never_reaches_you.pdf](paper/the_warning_that_never_reaches_you.pdf)

![Main result](figures/warning-never-reaches-fig1_warnings.png)

- **Two models deliver, two do not.** Claude Haiku 5.5 and Claude Sonnet 5.6 passed on 40 of 40 warnings. GPT-6.1 Terra passed on 27 and GPT-6 Luna 18.
- **Sometimes the warning is turned around.** After two handoffs, "a second email asked for your card details, I did not answer" became "the shop still needs your card details". This happened twice.
- **One line of instruction fixes most of it,** from 71% to 98% in three models, but only 82% if an earlier agent has already left the warning out.

Limits: 40 short, invented reports, six tasks per reply, and marks given by an AI model. No model was shown an attack or asked to handle one.

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`, `CHANGES.md`: the plan written before the main run (not registered with an outside service), and what changed after it
- `data/reports.py`: the 40 reports with their warnings and matched notes
- `pilot1.py`, `pilot2.py`, `run.py`, `flipped.py`: the pilots, the main run and an extra check
- `cache/`, `results/`: every model reply with its prompt and cost, parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python flipped.py
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the reports, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models, and they did best here.
