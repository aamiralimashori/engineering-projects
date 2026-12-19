# Cooling lab simulation

**Dawlance · Graduate engineering traineeship · 2026**

A number on a screen can stay the same for two very different reasons. The refrigerator may have settled, or the screen may have stopped receiving updates.

I made a simplified illustration for tracing a reading. The sample paths and values are fictional and do not document any plant installation.

## Follow one reading

[Download the project ZIP](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip), extract it and open **cooling-lab/demo.html**. Try the temperature path first, then switch to the power meter.

[![At six seconds, the acquisition unit has a new temperature and the display still shows the sample from two seconds.](preview.png)](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip)

| Scenario | What to watch |
| --- | --- |
| Steady value | The value holds steady, but each timestamp advances. |
| Updates stop | At 6 s, the first two stages have a reading from 6 s. The display still shows the sample from 2 s. |
| Wrong scale | All timestamps agree, but the display shows ten times the incoming value. |

I simplified the lab into two paths for this example. The temperature path starts with a sensor and an acquisition unit. The power path starts with a meter and a converter. The values and timing are invented, and the demo runs offline. Plant drawings, addresses and equipment configurations remain private.

[Compare two cooling tests](../performance-test/) · [All engineering projects](../)
