"""Regenerate comparison.svg from the bundled synthetic data."""
from pathlib import Path

from analyse import HIGH, LOW, first_window, read_runs


def x(minute):
    return 72 + minute * 44


def y(value):
    return round(324 - (value - 3) * 39, 1)


def render():
    runs = read_runs()
    colors = {"steady": "#006e68", "interrupted": "#bb4919"}
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 928 402" role="img" aria-labelledby="title desc">',
        '<title id="title">Time to three consecutive samples in range</title>',
        '<desc id="desc">Two simulated temperatures measured every two minutes. Circles mark the first complete window.</desc>',
        '<rect width="928" height="402" rx="16" fill="#f9fbfd"/>',
        '<g font-family="system-ui, sans-serif" fill="#172e42">',
        '<text x="32" y="37" font-size="22" font-weight="700">When does each signal settle?</text>',
        '<text x="894" y="36" text-anchor="end" font-size="14">SYNTHETIC DATA</text>',
        f'<rect x="72" y="{y(HIGH)}" width="792" height="{y(LOW)-y(HIGH)}" fill="#d8e8f6"/>',
        '<text x="72" y="100" font-size="14">Temperature (°C)</text>',
        '<text x="864" y="100" text-anchor="end" font-size="14">Shaded band  3.5–4.5 °C</text>',
    ]
    for value in range(3, 9):
        pos = y(value)
        svg.append(f'<path d="M72 {pos}h792" stroke="#cad6e1"/>')
        svg.append(f'<text x="53" y="{pos+5}" text-anchor="end" font-size="14">{value}</text>')
    for minute in range(0, 19, 2):
        svg.append(f'<text x="{x(minute)}" y="350" text-anchor="middle" font-size="14">{minute}</text>')
    svg.append('<text x="468" y="381" text-anchor="middle" font-size="15">Elapsed time (minutes)</text>')
    for idx, (name, readings) in enumerate(runs.items()):
        end = first_window(readings)
        color = colors[name]
        dash = ' stroke-dasharray="8 5"' if idx else ""
        offset = 72 + idx * 265
        label = "incomplete" if end is None else f"{end} min"
        svg.append(f'<path d="M{offset} 65h36" stroke="{color}" stroke-width="4"{dash}/>')
        svg.append(f'<text x="{offset+48}" y="70" font-size="16" font-weight="600">{name.title()} · {label}</text>')
        previous = None
        for minute, value in readings:
            if value is None:
                previous = None
                continue
            px, py = x(minute), y(value)
            if previous and minute - previous[0] == 2:
                svg.append(f'<path d="M{x(previous[0])} {y(previous[1])}L{px} {py}" stroke="{color}" stroke-width="3" fill="none"{dash}/>')
            svg.append(f'<circle cx="{px}" cy="{py}" r="3.5" fill="{color}"/>')
            if minute == end:
                svg.append(f'<circle cx="{px}" cy="{py}" r="7" fill="white" stroke="{color}" stroke-width="4"/>')
            previous = (minute, value)
    return "\n".join([*svg, "</g>", "</svg>", ""])


if __name__ == "__main__":
    Path(__file__).with_name("comparison.svg").write_text(render(), encoding="utf-8")
