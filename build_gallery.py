"""Bundle the individual offline pages from the public project checkouts."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# Other project repositories sit alongside engineering-projects.
PROJECTS = [
    ("braille", "BraillePlayAI", "../braillegenai"),
    ("fan", "RefriScan", "fan-check"),
    ("cooling", "Cooling lab", "cooling-lab"),
    ("test", "Refrigerator test analysis", "performance-test"),
    ("iot", "IoT sensor replay", "../iot-health-monitoring"),
    ("motion", "Motion-activated lighting", "../arduino-lights-automation"),
    ("sentiment", "Edge NLP", "../edge-nlp-customer-feedback"),
    ("vlan", "VLAN classroom model", "vlan-lab"),
]


def build():
    pages = []
    for key, title, folder in PROJECTS:
        source = ROOT / folder / "demo.html"
        if not source.is_file():
            raise FileNotFoundError(f"Missing {source}. See the rebuild instructions in README.md.")
        pages.append([key, title, source.read_text(encoding="utf-8")])
    # Keep the embedded documents outside the parent document's HTML parser.
    payload = json.dumps(pages, ensure_ascii=False, indent=2).replace("<", r"\u003c")
    layout = (ROOT / "gallery" / "template.html").read_text(encoding="utf-8")
    assert layout.count("/*PAGES*/[]") == 1
    (ROOT / "demos.html").write_text(layout.replace("/*PAGES*/[]", payload), encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build()
