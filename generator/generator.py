
from parameters import *
from generator.signal_generator import *
from generator.channel import *
from generator.receiver import *


def generate_signal(receiver_distance):
    """
    :param receiver_distance: int
    :return: array, signal array and time array
    """

    # SIGNAL ########################################################################
    # 1. Create the generator
    pulse_init, time_vect = pulse(frequency, freq_sigma, sample_rate, SPL, mu, sigma, signal_duration,
                                  surround_duration)

    # CHANNEL #######################################################################
    # 2. Pass through the channel

    pulse_channel = propagation(pulse_init, frequency, receiver_distance, k)

    # 3. Generate noise

    noise = marine_noise(k_weibull, c_weibull, time_vect)

    # 4. Add Noise

    pulse_noise = pulse_channel + noise

    # RECEIVER #######################################################################
    # 5. Pass through piezo

    signal_piezo = transducer(pulse_noise, piezo_sensitivity, mu, sigma)               # Convert muPa to Volts

    # 6. Amplification

    signal_amplifier = amplifier(signal_piezo, time_vect, num, den, offset_amplifier)

    # 7. ADC quantisation

    signal_adc, time_adc = adc(signal_amplifier, sample_rate, adc_sample_rate, adc_bits)

    return signal_adc, time_adc, pulse_noise, time_vect
