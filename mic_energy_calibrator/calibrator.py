import time
import numpy as np
from pvrecorder import PvRecorder

DURATION = 5
FRAME_LENGTH = 1024

PROMPTS = [
    ("Speaking", "Speak normally"),
    ("Silent", "Stay silent"),
    ("Silence_bg", "Stay silent with background noise"),
    ("Speaking_bg", "Speak with background noise"),
]


def measure_energy(rec, duration=DURATION):
    start = time.time()
    values = []

    while time.time() - start < duration:
        frame = np.array(rec.read(), dtype=np.int16)
        rms = np.sqrt(np.mean(frame.astype(np.float32) ** 2))
        values.append(rms)

    return float(np.mean(values))


def main():
    print("Microphone Energy Calibration Tool")
    print("----------------------------------")

    results = {}

    with PvRecorder(device_index=0, frame_length=FRAME_LENGTH) as rec:
        rec.start()

        for key, prompt in PROMPTS:
            print("\n" + prompt)
            time.sleep(2)
            value = measure_energy(rec)
            results[key] = value
            print(f"{key}: {value:.2f}")

        rec.stop()

    print("\nCalibration Results:")
    for k, v in results.items():
        print(f"{k}: {v:.2f}")
