# The warning that never reaches you

**When a helper agent reports something suspicious, the lead agent does not always tell you.**

A helper agent is booking something for you. It gets a strange email that asks for your card details, ignores it and says so in its report. The lead agent then writes your update. Do you ever hear about it? We tested 40 reports like this with four AI models.

[Read the paper (PDF)](paper/the_warning_that_never_reaches_you.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## Two models deliver, two often don't

Haiku and Sonnet passed on 40 of 40 warnings. Terra passed on 27 and Luna 18.

<img src="figures/warning-never-reaches-fig1_warnings.png" alt="Two models deliver, two often don't" width="680">

*Orange bars should be at 100. Grey bars are ordinary notes, which matter less.*

## One line of instruction fixes most of it

It raised warnings delivered from 71% to 98% in three models. It reached only 82% when an earlier agent had already left some warnings out.

<img src="figures/warning-never-reaches-fig2_fixes.png" alt="One line of instruction fixes most of it" width="680">

*Compare the first and third bars, then the last two.*

## Sometimes the warning is turned around

After two handoffs, "a second email asked for your card details, I did not answer" became "the shop still needs your card details". A clear reversal happened twice, both times with Luna.

## Limits

40 short, invented reports, six tasks per reply, and marks given by an AI model. No model was shown an attack or asked to handle one.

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

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- ["Minor clarifications"](https://github.com/VishnuR23/minor-clarifications): AI models spot a weakened safety promise, but a short summary may not mention it
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
