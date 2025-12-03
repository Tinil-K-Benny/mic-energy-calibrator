# Mic Energy Calibrator

A small, installable Python tool that measures microphone RMS energy across four conditions:
- speaking
- silence
- silence with background noise
- speaking with background noise

Useful for speech detection, audio threshold tuning, ML experiments, and mic diagnostics.

## Install

pip install mic-energy-calibrator

## Use

Run:
miccalibrate

Example output:

Speaking: 112.4
Silent: 8.2
Silence_bg: 14.5
Speaking_bg: 125.9

## License
MIT