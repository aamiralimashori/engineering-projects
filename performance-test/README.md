# Short Performance Test dashboard

**Dawlance · Graduate engineering traineeship · 2026** · Python, pandas, Streamlit and Plotly

How long does a refrigerator need to stay on the test bench? At Dawlance I built a dashboard to compare test runs, look for readings outside statistical limits and estimate the time each unit needed.

## A small experiment you can repeat

I wrote a separate example around a single question. If two units reach the same temperature range at the same time, do they finish the test together?

[Download the project ZIP](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip), extract it and open **performance-test/demo.html**. Change the second run’s reading at minute 10 or remove it entirely.

[![Two simulated runs enter the band at six minutes. The second run leaves it at ten minutes and needs six more minutes to complete the check.](preview.png)](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip)

The rule here is simple. I count three consecutive samples between 3.5 and 4.5 °C, including the limits. Each sample is two minutes apart. A missing or out-of-range value breaks the sequence.

| Run | First sample inside the band | First complete window | Finish |
| --- | --- | --- | --- |
| Steady | 6 min | 6, 8 and 10 min | 10 min |
| Interrupted | 6 min | 12, 14 and 16 min | 16 min |

Move the 4.9 °C point down to 4.3 °C. Both runs now finish the check at minute 10. The original readings, the six-minute difference and the rule in this demo are illustrative. They do not describe production limits or a measured time saving at Dawlance.

## Run locally

Open the extracted `performance-test` folder. The Python replay uses the standard library in Python 3.10 or later.

```sh
python analyse.py
python -m unittest -v
python plot.py
```

To test your own variation, copy [readings.csv](readings.csv) to `copy.csv` and run `python analyse.py copy.csv`. Use increasing minutes on the two-minute schedule. Leave missing readings blank. The browser has its own copy of the example data. The plot script regenerates the [static chart](comparison.svg) from the bundled CSV.

[Trace a measurement in the lab](../cooling-lab/) · [All engineering projects](../)
