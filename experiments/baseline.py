
import numpy as np

from ictalgpt.preprocessing import bandpass_filter
from ictalgpt.features import extract_basic_features


def main():
    sampling_rate = 256
    duration = 10

    time = np.arange(
        0,
        duration,
        1 / sampling_rate,
    )

    
    signal = (
        np.sin(2 * np.pi * 10 * time)
        + 0.3 * np.sin(2 * np.pi * 20 * time)
    )

    filtered = bandpass_filter(signal, sampling_rate)
    features = extract_basic_features(filtered)

    print("Pipeline test — synthetic data")
    for name, value in features.items():
        print(f"{name}: {value:.6f}")


if __name__ == "__main__":
    main()
