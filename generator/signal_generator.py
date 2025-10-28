"""
Author: Gerard Batet
Institution: Universitat Politècnica de Catalunya (UPC)
email: gerard.batet@upc.edu
created: 14/10/2025
"""

import numpy as np


# PPM PULSE GENERATOR #
def pulse(frequency, freq_sigma, sample_rate, spl, mu, sigma, pulse_duration, blank_duration):
    """
    create the data for a pulse surrounded by blank 0 samples

    Parameters:
    - freq: int
    - sample_rate: int, the sampling rate
    - SPL: the power in dB

    Returns:
    - data: np.array with the generator data
    """

    # Model the deviation in SPL due to the bad orientation
    spl_corr = spl - abs(np.random.normal(mu, sigma))/9

    amplitude = 10 ** (spl_corr / 20)

    # Model the deviation in frequency

    frequency_corr = abs(np.random.normal(frequency/1000, freq_sigma))*1000

    # Calculate number of samples
    pulse_samples = int(pulse_duration * sample_rate)
    surround_samples = int(blank_duration * sample_rate) + 500
    total_samples = surround_samples + pulse_samples + surround_samples

    # Create time vector
    t = np.linspace(0, pulse_duration, pulse_samples, endpoint=False)
    total_t = np.linspace(0, pulse_duration + 2 * blank_duration, total_samples, endpoint=False)

    # Create pulse generator (sinus)
    # pulse_only = amplitude * np.sin(2 * np.pi * frequency_corr * t)
                            # (square)
    pulse_only = amplitude * np.sign(np.sin(2 * np.pi * frequency_corr * t))

    # Create surround zeros
    surround_zeros = np.zeros(surround_samples)

    # Combine parts
    pulse_signal = np.concatenate((surround_zeros, pulse_only, surround_zeros))

    return pulse_signal, total_t
