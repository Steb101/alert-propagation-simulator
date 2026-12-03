# Alert Propagation Simulator

Discrete-event simulation of alerts and cancellations spreading through a network of devices with propagation delays.

**Write-up and live demo:** https://steb.inc/projects/alert-propagation-simulator

## About

Reads a scenario file that lists devices, directed propagation delays, and timed alert and cancellation events, then simulates the network in time order and prints every send and receive.

## Highlights

- Scenario file parser
- Time-ordered event processing
- Per-device alert and cancellation state

## Tech

Python · Discrete-event simulation

## Run it

```bash
python project1.py      # enter the path to a scenario file, e.g. samples/sample_input.txt
```

## Credits

Author: Youssef Dessouky.

Provided by the course as starter code: `prepare_submission.py`, `project1_sanitycheck.py`, `samples/sample_input.txt`, `samples/sample_output.txt`, `tests/test_project1.py`.

---

Built at UC Irvine (2024).
