# Engineering projects

**Aamir Ali** · Electronic Engineering, MUET Jamshoro · [Portfolio](https://aamiralimashori.pages.dev/) · [LinkedIn](https://www.linkedin.com/in/aamiralimashori/)

Eight projects from my undergraduate work and graduate training at Dawlance. Each entry explains the problem, what I worked on and what you can try or inspect.

## Embedded systems and assistive technology

| Project | Engineering question | Explore |
| --- | --- | --- |
| [BraillePlayAI](https://github.com/aamiralimashori/braillegenai) | How can practice activities support Braille learners? | University team project |
| [RefriScan](https://github.com/aamiralimashori/refriscan) | How can engineers check that a measurement is recent? | Industrial project owned by Dawlance |
| [IoT health monitoring](https://github.com/aamiralimashori/iot-health-monitoring) | How can a sensor reading be displayed locally and viewed remotely? | [Prototype and bench checks](https://github.com/aamiralimashori/iot-health-monitoring#bench-checks) |
| [Motion-activated lighting](https://github.com/aamiralimashori/arduino-lights-automation) | How does a motion signal translate into an active-low relay output? | [Arduino sketch](https://github.com/aamiralimashori/arduino-lights-automation/tree/main/motion_light) |

## Data, automation and networks

| Project | Engineering question | Explore |
| --- | --- | --- |
| [Short Performance Test dashboard](performance-test/) | How long does a signal take to settle, and what happens if it drifts again? | [Run the synthetic example](performance-test/#run-locally) |
| [Cooling lab simulation](cooling-lab/) | Where does a measurement travel between an instrument and the control system? | [Trace a signal](cooling-lab/#follow-one-reading) |
| [Edge NLP](https://github.com/aamiralimashori/edge-nlp-customer-feedback) | Does a classifier trained on film reviews understand product feedback? | [Training and inference](https://github.com/aamiralimashori/edge-nlp-customer-feedback#run-the-model) |
| [VLANs in Packet Tracer](vlan-lab/) | Why can two PCs on different switches communicate while two on the same switch cannot? | [Recreate the exercise](vlan-lab/#connectivity-checks) |

## Try a project in one minute

From the root of this repository, run the following with Python 3.10 or later. The example works offline and uses only the standard library.

```sh
python performance-test/analyse.py
```

![Two simulated test curves, one with an interruption before the signal settles](performance-test/comparison.svg)

The Dawlance projects are engineering case studies. The data and analysis example here are independent illustrations. Company source code, production readings and internal diagrams remain private.
