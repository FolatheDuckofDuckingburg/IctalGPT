import numpy as np
from scipy.signal import butter, sosfiltfilt


def bandpass_filter(
    signal: np.ndarray,
    sampling_rate: float,
    low_hz: float = 1.0,
    high_hz: float = 40.0,
    order: int = 4,
) -> np.ndarray:
    

    signal = np.asarray(signal, dtype=np.float64)

    if signal.ndim != 1:
        raise ValueError("Expected a one-dimensional EEG signal.")

    if not np.all(np.isfinite(signal)):
        raise ValueError("Signal contains non-finite values.")

    nyquist = sampling_rate / 2

    if not (0 < low_hz < high_hz < nyquist):
        raise ValueError("Invalid frequency range for sampling rate.")

    sos = butter(
        order,
        [low_hz, high_hz],
        btype="bandpass",
        fs=sampling_rate,
        output="sos",
    )

    return sosfiltfilt(sos, signal)
