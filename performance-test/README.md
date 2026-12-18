# Short Performance Test dashboard

**Dawlance · Graduate engineering traineeship · 2026** · Python, pandas, Streamlit and Plotly

How long should a refrigerator run before a technician has enough evidence to assess its performance? I built a dashboard to compare Short Performance Test (SPT) readings over time, highlight unusual values against statistical limits and estimate the testing time for each unit.

## A small experiment you can repeat

I wrote a separate example for this repository to show why one reading can be misleading. The [input data](readings.csv) are invented. Both signals enter the shaded band at minute 6, but one briefly moves outside it at minute 10.

![Two temperature curves sampled every two minutes. The interrupted run needs six extra minutes to confirm three consecutive readings inside the band.](comparison.svg)

The example uses a deliberately simple rule. Look for **three consecutive samples between 3.5 and 4.5 °C**, including the boundaries. Record the minute of the third sample. A missing sample breaks the sequence.

| Simulated run | First sample inside band | First complete window |
| --- | --- | --- |
| Steady | 6 min | 10 min |
| Interrupted | 6 min | 16 min |

The six-minute difference belongs only to this example. The sample count, temperatures and rule are illustrative. They are independent of the original dashboard’s industrial limits, statistical method and pass/fail logic.

## Run locally

Use Python 3.10 or later. No additional packages or network access are needed. From this directory, run

```sh
python analyse.py
python -m unittest -v
python plot.py
```

Try changing the interrupted reading at minute 10 from 4.9 to 4.3 in a copy of the data. Run `python analyse.py copy.csv`. Both runs should now complete the first window at minute 10.

The script accepts the same three-column format as the example. It expects an increasing sequence of minutes from a two-minute sampling schedule. A blank temperature means the sample is missing. The plot script regenerates the chart for the bundled example.

[All engineering projects](../)
