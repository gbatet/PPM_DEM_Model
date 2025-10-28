"""
Author: Gerard Batet
Institution: Universitat Politècnica de Catalunya (UPC)
email: gerard.batet@upc.edu
created: 14/10/2025
"""
import numpy as np

from generator.generator import *
from decoder.algorithms import *
from decoder.coefficients import *

import matplotlib.pyplot as plt
plt.rcParams.update({
    "text.usetex": True
})

#################################################################################
# MAIN ##########################################################################
#################################################################################


def decode_compare(data):

    mag_go = []
    mag_fft = []

    filtered = do_filter(data, sample_rate, lp, bp)

    for j in range(0, len(data), step):
        res_go = goertzel(data[j:(j + step)], sample_rate, frequency)
        mag_go.append(res_go)

        res_fft = do_fft(data[j:(j + step)], sample_rate, 67300, 70100)
        mag_fft.append(res_fft)

    mag = [mag_go, mag_fft, filtered]

    return mag


if __name__ == "__main__":
    snr = [[], [], []]
    snr_std = [[], [], []]
    range_dist = range(25, 251, 25)
    ber = [[], [], []]
    it = 160

    # DISTANCE SWEEP
    for dist in range_dist:

        print(f"{dist} m")

        snr_dist = [[], [], []]
        ber_dist = [0, 0, 0]

        # SAMPLE PER DISTANCE EXTRACTOR
        for i in range(it):

            # GENERATE A SIGNAL SAMPLE
            signal_gen, time_vect_gen, piezo, t_piezo = generate_signal(dist)

            # PROCESS WITH ALL THE METHODS
            processed = decode_compare(signal_gen)

            # ARRAY WITH ALL THE SAMPLES FOR GIVEN DISTANCE
            go_snr = extract_snr(processed[0], sample_rate, step, surround_duration, signal_duration)
            snr_dist[0].append(go_snr)
            if go_snr < 10: ber_dist[0] = ber_dist[0] + 1

            fft_snr = extract_snr(processed[1], sample_rate, step, surround_duration, signal_duration)
            snr_dist[1].append(fft_snr)
            if fft_snr < 10: ber_dist[1] = ber_dist[1] + 1

            filt_snr = extract_snr(processed[2], sample_rate, 20, surround_duration, signal_duration)
            snr_dist[2].append(filt_snr)
            if filt_snr < 10: ber_dist[2] = ber_dist[2] + 1

            print("-", end="", flush=True)
        print("|")

        range_dist = np.array(range_dist)

        # GÖERTZEL
        snr[0].append(np.mean(snr_dist[0]))
        snr_std[0].append(np.std(snr_dist[0]))
        snr0 = np.array(snr[0])
        snr_std0 = np.array(snr_std[0])
        ber[0].append(ber_dist[0])



        # FFT
        snr[1].append(np.mean(snr_dist[1] ))
        snr_std[1].append(np.std(snr_dist[1]))
        snr1 = np.array(snr[1])
        snr_std1 = np.array(snr_std[1])
        ber[1].append(ber_dist[1])

        # FILTER
        snr[2].append(np.mean(snr_dist[2]))
        snr_std[2].append(np.std(snr_dist[2]))
        snr2 = np.array(snr[2])
        snr_std2 = np.array(snr_std[2])
        ber[2].append(ber_dist[2])


    # PLOT3
    signal_gen, time_vect_gen, piezo, t_piezo = generate_signal(100)
    plt.figure(figsize=(8, 4))
    plt.plot(time_vect_gen,signal_gen)
    plt.xlabel(r"\bf{time [$s$]}")
    plt.ylabel(r"\bf{Amplitude [$Volts$]}")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    plt.figure(figsize=(8, 4))
    plt.plot(t_piezo,piezo)
    plt.xlabel(r"\bf{time [$s$]}")
    plt.ylabel(r"\bf{Amplitude [$\mu Pa$]}")
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(7.5, 12))

    ax1.errorbar(range_dist, snr[0], snr_std[0], capsize=4, label="Göertzel")

    ax1.fill_between(range_dist, snr0 - snr_std0, snr0 + snr_std0, alpha=0.3)

    ax1.errorbar(range_dist, snr[1], snr_std[1], capsize=4, label="FFT Filter")
    ax1.fill_between(range_dist, snr1 - snr_std1, snr1 + snr_std1, alpha=0.3)

    ax1.errorbar(range_dist, snr[2], snr_std[2], capsize=4, label="Donwconversion + FIR")
    ax1.fill_between(range_dist, snr2 - snr_std2, snr2 + snr_std2, alpha=0.3)

    ax2.plot(range_dist, 1-(np.array(ber[0])/it), label="Göertzel")
    ax2.plot(range_dist, 1-(np.array(ber[1]) / it), label="FFT Filter")
    ax2.plot(range_dist, 1-(np.array(ber[2]) / it), label="Donwconversion + FIR")

    ax1.legend()
    ax2.legend()
    ax1.grid(True)
    ax2.grid(True)

    plt.show()
