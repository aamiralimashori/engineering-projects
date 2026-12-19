# Engineering projects

**Aamir Ali** · Electronic Engineering, MUET Jamshoro · [Portfolio](https://aamiralimashori.pages.dev/) · [LinkedIn](https://www.linkedin.com/in/aamiralimashori/)

**[Open all eight live demos](https://aamiralimashori.pages.dev/demos/)** · No download or sign-in required.

## Try a project in one minute

I made a browser exercise for each project. Type a word in the Braille alphabet example, move the clock in the measurement example or change one point in the refrigerator test.

[![Aamir Ali’s interactive gallery of eight engineering exercises](gallery/live-preview.png)](https://aamiralimashori.pages.dev/demos/)

For offline use, [download the ZIP](https://github.com/aamiralimashori/engineering-projects/archive/refs/heads/main.zip), extract it and open **demos.html**. The first two offline exercises are separate simulations. The university prototype and Dawlance’s RefriScan implementation are private.

## What to try next

| Project and source | Change one thing |
| --- | --- |
| [BraillePlayAI](https://aamiralimashori.pages.dev/demos/brailleplayai/) | Change CAT to CAR in the alphabet exercise and compare the final Braille cell. |
| [RefriScan](https://aamiralimashori.pages.dev/demos/refriscan/) | Advance a fictional clock and see how the same displayed temperature can go out of date. |
| [Cooling lab](cooling-lab/) | Stop the updates. Can you tell a frozen display from a steady temperature? |
| [Refrigerator test analysis](performance-test/) | Lower the reading at minute 10 from 4.9 to 4.3 °C. Watch the second run finish six minutes earlier. |
| [IoT health monitoring](https://github.com/aamiralimashori/iot-health-monitoring) | Restore Wi-Fi on sample 4, then remove a measurement. Compare the two serial messages. |
| [Motion-activated lighting](https://github.com/aamiralimashori/arduino-lights-automation) | Move the second motion pulse past the five-second mark. How long does the light stay off? |
| [Edge NLP](https://github.com/aamiralimashori/edge-nlp-customer-feedback) | Write a mixed review. See which words the small browser classifier ignores. |
| [VLAN classroom model](vlan-lab/) | Compare neighbouring PCs with a pair on opposite sides of the diagram. |

The public examples use fictional readings and classroom data. RefriScan belongs to Dawlance. No original project software or company records are included for RefriScan or BraillePlayAI.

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
