# Engineering projects

**Aamir Ali** · Electronic Engineering, MUET Jamshoro · [Portfolio](https://aamiralimashori.pages.dev/) · [LinkedIn](https://www.linkedin.com/in/aamiralimashori/)

Eight engineering exercises using fictional inputs.

## Try a project in one minute

**[Download all eight demos](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip)** · Extract the ZIP and open **demos.html** in a browser. You can also [open the file on GitHub](demos.html) and use **Download raw file**. The demos work offline with JavaScript enabled.

## What to try next

| Project and source | Change one thing |
| --- | --- |
| [BraillePlayAI](https://github.com/aamiralimashori/braillegenai) | Use the independent exercise with invented answers. |
| [RefriScan](https://github.com/aamiralimashori/refriscan) | Explore how a simulated reading goes out of date. |
| [Cooling lab](cooling-lab/) | Stop the updates. Can you tell a frozen display from a steady temperature? |
| [Refrigerator test analysis](performance-test/) | Lower the reading at minute 10 from 4.9 to 4.3 °C. Watch the second run finish six minutes earlier. |
| [IoT health monitoring](https://github.com/aamiralimashori/iot-health-monitoring) | Restore Wi-Fi on sample 4, then remove a measurement. Compare the two serial messages. |
| [Motion-activated lighting](https://github.com/aamiralimashori/arduino-lights-automation) | Move the second motion pulse past the five-second mark. How long does the light stay off? |
| [Edge NLP](https://github.com/aamiralimashori/edge-nlp-customer-feedback) | Write a mixed review. See which words the small browser classifier ignores. |
| [VLAN classroom model](vlan-lab/) | Compare neighbouring PCs with a pair on opposite sides of the diagram. |

The public exercises use fictional data. RefriScan belongs to Dawlance. The original project files are private.

## Check a result in Python

From this folder, run the cooling test example with Python 3.10 or later. It uses only the standard library.

```sh
python performance-test/analyse.py
```

![Two simulated cooling runs finish at 10 and 16 minutes.](performance-test/comparison.svg)

<details>
<summary>Rebuild the gallery from the individual demos</summary>

Keep these repositories side by side under their original names.

```text
engineering-projects/
braillegenai/
arduino-lights-automation/
iot-health-monitoring/
edge-nlp-customer-feedback/
```

Run `python build_gallery.py` inside `engineering-projects`. The [builder](build_gallery.py) bundles the eight individual HTML pages into [demos.html](demos.html). You only need the sibling folders if you want to rebuild the file.

</details>
