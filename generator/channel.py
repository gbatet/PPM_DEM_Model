"""
Author: Gerard Batet
Institution: Universitat Politècnica de Catalunya (UPC)
email: gerard.batet@upc.edu
created: 14/10/2025
"""

import numpy as np
from scipy.stats import weibull_min


def propagation(data, frequency, receiver_distance_meters, k):
    """
    :param data: array, generator
    :param frequency: int, frequency of the data in hertz
    :param receiver_distance_meters: int, distance in meters
    :param k: float, [0 to 2] type of propagation
    :return: array, data generator attenuated
    """
    raytracing_k = 250

    frequency_khz = frequency / 1000
    attenuation_per_km = 0.11*(pow(frequency_khz, 2)/(1+pow(frequency_khz, 2)))+44*(pow(frequency_khz, 2)/(4100+pow(
        frequency_khz, 2))) + 0.000275 * pow(frequency_khz, 2) + 0.003

    # Convert receiver distance to kilometers
    receiver_distance_km = receiver_distance_meters / 1000

    # Calculate total attenuation for the given distance
    distance_attenuation_db = (k * np.log10(receiver_distance_meters) + (attenuation_per_km + raytracing_k)
                               * receiver_distance_km)

    attenuation_linear = pow(10, distance_attenuation_db / 20)

    attenuated_pulse_signal = data / attenuation_linear

    return attenuated_pulse_signal


def marine_noise(k=1.63, c=5.89, time_vector=None):

    """
    Generate marine-colored noise power spectral density N(f) given frequency array in Hz,
    shipping activity s (0 to 1), and wind speed w drawn from a Weibull distribution.

    :param k: float, wind noise weibull parameter k
    :param c: float, wind noise weibull parameter c
    :param time_vector: array, array of time
    :return: array, array of length equal to time_vector with marine noise modelled data
    """

    bins = 3000
    # Frequencies from 1 Hz to 1 MHz (10^0 to 10^6 Hz)
    frequencies_hz = np.logspace(2, 6, bins)  # in Hz

    # Generate random s and Weibull-distributed w if not provided
    s = np.random.uniform(0, 1)
    w = weibull_min.rvs(c=k, scale=c)  # Draw a sample from Weibull

    f = frequencies_hz / 1000  # convert Hz to kHz for formula consistency

    # Calculate each component in linear scale according to Eq. (noise)
    n_turbulence = 10 ** (1.7 - 3 * np.log10(f))
    n_shipping = 10 ** (4 + 2 * (s - 0.5) + 2.6 * np.log10(f) - 6 * np.log10(f + 0.03))
    n_wind = 10 ** (5 + 0.75 * np.sqrt(w) + 2 * np.log10(f) - 4 * np.log10(f + 0.4))
    n_thermal = 10 ** (-1.5 + 2 * np.log10(f))

    # Total noise spectrum by summation in linear domain
    n_total = n_turbulence + n_shipping + n_wind + n_thermal
    noise = np.zeros_like(time_vector)

    for i in range(len(frequencies_hz) - 1):
        low = frequencies_hz[i]
        high = frequencies_hz[i + 1]

        random_freq = np.random.uniform(low, high)

        # Generate random phase for each frequency component
        phase = np.random.uniform(0, 2 * np.pi)

        # Create the noise component for this frequency bin
        noise_component = n_total[i] * np.sin(2 * np.pi * random_freq * time_vector + phase)

        # Add the noise component to the total noise generator
        noise += noise_component

    return noise
