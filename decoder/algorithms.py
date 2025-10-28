"""
Author: Gerard Batet
Institution: Universitat Politècnica de Catalunya (UPC)
email: gerard.batet@upc.edu
created: 15/10/2025
"""

import numpy as np
from math import floor, ceil
from scipy.fft import fft
from scipy.signal import decimate


def goertzel(samples, sample_rate, target_freq, window=None):

    """
    :param samples: data
    :param sample_rate: sample rate in samples per second
    :param target_freq: target frequency for Göertzel band
    :param window: pre-process window
    :return: power for the chosen band
    """

    n = len(samples)
    if window is not None:
        samples = samples * window

    k = int(0.5 + (n * target_freq) / sample_rate)
    omega = (2.0 * np.pi * k) / n
    coeff = 2.0 * np.cos(omega)

    s_prev = 0.0
    s_prev2 = 0.0

    for sample in samples:
        s = sample + coeff * s_prev - s_prev2
        s_prev2 = s_prev
        s_prev = s

    power = s_prev2**2 + s_prev**2 - coeff * s_prev * s_prev2
    magnitude = np.sqrt(power)
    return pow(magnitude, 2)


def do_fft(data, sample_rate, onfreq, offfreq):

    """
    Implements the fft in a given signal buffer sample array.
    """

    lb = floor(onfreq * len(data) / sample_rate)
    ub = ceil(offfreq * len(data) / sample_rate)

    n = len(data)
    # w = blackman(N)

    # Yfft = fft(data[i]*w)
    yfft = fft(data)
    y = 2.0/n * np.abs(yfft[0:n//2])
    y[0] = 0
    out_fft = max(y[lb:ub])

    return pow(out_fft, 2)


def do_filter(data, sampling_rate, lp, bp):

    t = np.arange(len(data)) / sampling_rate
    lo_signal = np.cos(2 * np.pi * 67000 * t)
    decimation_factor = int(sampling_rate / 7500)

    mixed_signal = data * lo_signal
    filtered_antialiasing = np.convolve(mixed_signal, lp, mode='same')
    downsampled = decimate(filtered_antialiasing, decimation_factor)

    filtered = np.convolve(downsampled, bp, mode='same')
    filtered[0:15] = filtered[15:30]

    return abs(filtered)


def extract_snr(data, sampling_rate, buffer_len, surround_duration, signal_duration):

    nsr = sampling_rate/buffer_len

    samples_surround = int(surround_duration * nsr)

    samples_signal = int(signal_duration * nsr + samples_surround)

    noise_pow = np.average(data[0:samples_surround]) + 1e-5

    signal_pow = np.average(data[samples_surround:samples_signal])

    snr = 10*np.log10(signal_pow/noise_pow)

    return snr
