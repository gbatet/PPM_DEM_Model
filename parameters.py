"""
Author: Gerard Batet
Institution: Universitat Politècnica de Catalunya (UPC)
email: gerard.batet@upc.edu
created: 14/10/2025
"""

# GENERAL PARAMETERS ################################################
# Sample rate
sample_rate = 150_000  # Sample rate in Hz
signal_duration = 0.005                                                         # Pulse duration in seconds (5ms)
surround_duration = 0.05                                                        # Surround duration in seconds (50ms)

######################################################################
# GENERATOR PARAMETERS ###############################################
######################################################################

# PPM SIGNAL PARAMETERS ##############################################
frequency = 68700                                                       # Frequency in Hz (69kHz)
freq_sigma = 0.4
SPL = 160                                                               # dB SPL
mu = 0
sigma = 25

# CHANNEL PARAMETERS ###############################################

# Receiver position distance in meters
receiver_distance_meters = 50                                            # Example distance of 500 meters

# Attenuation
k = 1.5

# Noise weibull parameters
k_weibull = 1.63
c_weibull = 5.89

# RECEIVER PARAMETERS ###############################################
# Amplification
piezo_sensitivity = -160                                                # dB

num = [100000000, 0]                                                    # Transfer function numerator
den = [47, 9400000, 10000000000000]                                     # Transfer function denominator
offset_amplifier = 1.27                                                 # V

# ADC
adc_bits = 8
voltage_range = 3  # Volts
min_voltage = 0    # Volts
max_voltage = min_voltage + voltage_range
adc_sample_rate = 150000

######################################################################
# DECODER PARAMETERS #################################################
######################################################################

# GENERAL ############################################################

step = 64                                                             # Buffer step size
overlap = 0                                                             # Buffer overlap
