# Cooling lab simulation

**Dawlance · Graduate engineering traineeship · 2026**

When a temperature reading appears on a screen, which instrument produced it, and how did it get there? I mapped the electrical and communication links in the cooling labs and built an animated view of those connections.

I made a simplified illustration for tracing a reading. The sample paths and values are fictional and do not document any plant installation.

## Follow one reading

This simplified example shows two measurement paths. It illustrates the distinction between a sensor signal and a digital communication link. The actual plant layout is private.

```mermaid
flowchart LR
    T["Temperature sensor"] -->|"Sensor signal"| D["Acquisition unit"]
    D -->|"Digital reading"| M["Monitoring system"]
    P["Power meter"] -->|"Example reading"| C["Communications converter"]
    C -->|"Forwarded reading"| M
```

| Question | What to check in a simulation |
| --- | --- |
| Did the value change at the source? | Compare the instrument display with the last recorded sample. |
| Did the change reach the next device? | Follow the connection from the instrument to the acquisition or communication interface. |
| Did the display interpret the value correctly? | Compare the units, scaling and time of the reading. |

A frozen display and a stable measurement can look identical. An update time alongside the value helps tell them apart.

[All engineering projects](../)
