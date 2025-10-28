"""
Author: Gerard Batet
Institution: Universitat Politècnica de Catalunya (UPC)
email: gerard.batet@upc.edu
created: 15/10/2025
"""

from scipy import signal
import numpy as np


def transducer(data, sensitivity, mu, sigma):
    """
    :param data: array, data in micro pascals
    :param sensitivity: in decibels
    :return: data array in volts
    """

    sensitivity_corr = sensitivity - abs(np.random.normal(mu, sigma))/3
    v_pa = 10 ** (sensitivity_corr / 20)  # Volts / muPa
    data_volts = data * v_pa

    return data_volts


def amplifier(data, time_vect, tf_num, tf_den, offset):

    """
    :param data: array, generator coming in Volts from the transducer
    :param time_vect: array, time vector for the data
    :param tf_num: array, Numerator coefficients of the amplifier transfer function
    :param tf_den: array, Denominator coefficients of the amplifier transfer function
    :param offset: float, offset in volts to add to the generator
    :return: data_amplified: array, data passed through the transfer function
    """

    # Create continuous-time transfer function
    system = signal.TransferFunction(tf_num, tf_den)

    # Simulate the response
    t_out, y_out, _ = signal.lsim(system, U=data, T=time_vect)

    data_amplified = y_out + offset

    data_amplified = data_amplified[500:len(data)-500]
    amplifier_noise = np.random.normal(offset, 0.005, len(data_amplified))


    return data_amplified#+amplifier_noise


def adc(data, sample_rate, adc_sample_rate, bits = 8, max_voltage=3, min_voltage=0):

    if adc_sample_rate != sample_rate:
        number_of_samples = int(len(data) * adc_sample_rate / sample_rate)
        resampled_signal = signal.resample(data, number_of_samples)

    else:
        resampled_signal = data

    voltage_range = max_voltage - min_voltage

    # Calculate quantization step size
    quantization_step = voltage_range / pow(2, bits)

    # Quantize the generator
    # Clip values to the ADC range
    clipped_signal = np.clip(resampled_signal, min_voltage, max_voltage)

    # Quantize the clipped generator

    adc_signal = (np.round((clipped_signal - min_voltage) / quantization_step) * quantization_step + min_voltage)

    # Create a new time vector for the resampled generator
    resampled_time = np.linspace(0, (len(adc_signal) - 1) / adc_sample_rate, len(adc_signal))


    return adc_signal, resampled_time
