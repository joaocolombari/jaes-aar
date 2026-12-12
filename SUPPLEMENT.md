# Supplementary methods and results

[Interactive listening demonstration](https://joaocolombari.github.io/jaes-aar/) · [Separator results](network_results.csv) · [Numerical precision](network_quantization.csv)

## S1. Speech material and speaker allocation

The six evaluation pairs were fixed before varying the geometry. We used the first four seconds of each six-second excerpt of regular speech from EARS. Both recordings were resampled to 44.1 kHz and normalized to the same RMS level before filtering with the KEMAR responses. The excerpt selection is recorded in the benchmark manifest `configs/manifests/jaes_kemar_g20_brian_val6_speech.json`.

| Pair | Talker A | Talker B |
|---|---|---|
| 01 | p096 | p097 |
| 02 | p098 | p099 |
| 03 | p100 | p101 |
| 04 | p090 | p091 |
| 05 | p092 | p093 |
| 06 | p094 | p095 |

Training used p001–p081 and checkpoint selection used p082–p089. The six pairs above were used throughout development. They do not constitute an independent final test. Speakers p102–p107 are excluded from the results reported here.

## S2. Integrated separator evaluation

The head remained at 0°. Talker B was placed on either side at 10°, 20°, 30°, 40°, 60°, 80°, 90°, 100°, 120°, 140°, 160° or 180°. The rear position was included once, giving 23 placements. We moved A toward B by 0°, 4° or 10°. The Gaussian width depended on the nominal separation. The gain of A depended on its actual azimuth. At the smallest nominal separation the largest displacement places both talkers at the same azimuth. This condition was retained.

For each separator, we subtracted the delayed estimate of A from the equally delayed mixture to obtain the residual for B. Both signals received their respective excess gains at a peak gain of 20 dB. We added the reinforcement to the undelayed mixture. The matched oracle used the clean contributions at the same delivery delay.

Each FP32 network contributed 138 scenes per offset. FP16 and INT8 were evaluated on axis only. This gives 4,140 MBSTOI records across six networks. We averaged the placements within each pair and report means and standard errors across six pairs. Each nonrear separation therefore contributes twice as many placements as the rear direction.

HASPI was evaluated in FP32, FP16 and INT8 at zero offset for 30°, 60°, 90°, 120° and 180°. Nine placements, six pairs, six networks, three precisions and three hearing profiles give 2,916 records. The columns marked B in the CSV files report changes relative to the level-matched mixture. Raw scores subtract the unprocessed score. Matched scores subtract the score obtained after amplifying the mixture to the output RMS level with the same gain at both ears. The clean reference retains its original calibration. Both measures average the two ear scores.

We evaluated the conventional spatial mask in FP64 on the same scenes using windows of 64, 128 and 512 samples. Its templates correspond to 0° for A and the actual direction of B. The three configurations add 1,242 MBSTOI and 486 HASPI records. No inference times were measured for MASK.

[Fig. S4 (PDF)](figures/fig08_networks_with_mask_unproc.pdf) shows the mean change in MBSTOI relative to the unprocessed mixture at each angular separation. The listener faces A at a peak gain of 20 dB. Shaded areas indicate ±1 SEM across six pairs of talkers. The dashed line represents perfect separation without delay.

HASPI internally aligns the signals for all configurations. Level matching controls for overall amplification. Neither procedure removes spectral changes due to superposition. Delayed oracle rows in the CSV contain MBSTOI only. The ideal HASPI reference uses zero delay.

### Target displacement

Mean ΔMBSTOI ± one standard error across six pairs of talkers at G = 20 dB. We averaged the 23 placements of B within each pair. The networks ran in FP32. D is the reinforcement delay in samples at 44.1 kHz. The oracle rows give the scores for perfect separation at the indicated delay.

| Separator | D (samples) | 0° | 4° | 10° |
|---|---:|---:|---:|---:|
| MASK-N64 | 96 | +0.024 ± 0.010 | +0.021 ± 0.010 | +0.014 ± 0.008 |
| MASK-N128 | 192 | +0.015 ± 0.018 | +0.013 ± 0.017 | +0.010 ± 0.016 |
| MASK-N512 | 768 | -0.214 ± 0.044 | -0.206 ± 0.042 | -0.178 ± 0.036 |
| NET-RAW | 96 | +0.186 ± 0.030 | +0.083 ± 0.028 | −0.063 ± 0.017 |
| SMALL-RAW | 96 | +0.177 ± 0.030 | +0.067 ± 0.027 | −0.065 ± 0.018 |
| SMALL-RAW-JIT4 | 96 | +0.170 ± 0.029 | +0.175 ± 0.029 | +0.005 ± 0.024 |
| ORACLE<sub>D</sub> | 96 | +0.197 ± 0.031 | +0.195 ± 0.030 | +0.168 ± 0.026 |
| SMALL-RAW-L16 | 24 | +0.189 ± 0.027 | +0.059 ± 0.023 | −0.054 ± 0.019 |
| SMALL-REF-L16 | 24 | +0.190 ± 0.027 | +0.059 ± 0.025 | −0.063 ± 0.019 |
| SMALL-REF-JIT4-L16 | 24 | +0.186 ± 0.027 | +0.190 ± 0.026 | −0.009 ± 0.024 |
| ORACLE<sub>D</sub> | 24 | +0.213 ± 0.029 | +0.211 ± 0.028 | +0.185 ± 0.025 |
| ORACLE<sub>0</sub> | 0 | +0.214 ± 0.029 | +0.215 ± 0.029 | +0.192 ± 0.026 |

At 4°, both models trained with angular deviations improved over their respective counterparts in all six pairs. At 10°, their means remained near zero. Excluding the coincident direction gave 0.005 and −0.009 respectively, to three decimal places.

## S3. Earlier six-second experiments

The earlier [separator study](https://github.com/BrianLahr/jaes-special-issue-nov26) used nominal separations of 20°, 60° and 120° on either side. Its results were analyzed separately from S2.

The conventional MASK control used complementary time-frequency masks and 27 pairs, comprising p096–p101 and 24 additional pairs. For analysis windows of 64, 128 and 512 samples and 50% overlap, the delivery delays were 96, 192 and 768 samples, respectively. At 20 dB, mean ΔMBSTOI was 0.024, 0.008 and −0.199, respectively. At 10 dB, the corresponding values were −0.025, −0.033 and −0.166. The current four-second MASK results in S2 use the same pairs and positions as the networks. The six-second results above use a different population.

The preregistered neural comparisons used p090–p095 at all offsets and p096–p101 on axis. Only A was reinforced at the peak gain, including for displaced targets. The protocol examined model size, training with angular deviations and the spatial reference for the short window. Its noninferiority margin of 0.01 applied to the original size comparison. No such test is claimed for S2.

## S4. Listening examples

The interactive demonstration uses synthetic speech and MIT KEMAR responses. The fixed network examples illustrate specific listening conditions. The offset preset maintains a 60° separation, whereas S2 moves A toward a stationary B. The free placement mode uses ideal source images. The examples do not reproduce the EARS trials or provide listener validation.

## S5. Comparison with perfect separation without delay

Each curve shows the mean change from perfect separation without reinforcement delay (ORACLE₀) at a peak gain of 20 dB. Shaded areas indicate ±1 SEM across six pairs of talkers.

[Fig. S1 (PDF)](figures/fig05_estimate_delay_oracle0.pdf). Effect of reinforcement delay on MBSTOI with perfect separation at 10°, 90° and 180° (Fig. 4 of the paper).

[Fig. S2 (PDF)](figures/fig03_separator_sdr_oracle0.pdf). Effect of symmetric leakage on MBSTOI at the same three separations with no reinforcement delay (Fig. 4).

[Fig. S3 (PDF)](figures/fig06_haspi_separator_sdr_oracle0.pdf). Effect of symmetric leakage on HASPI averaged over five separations with no reinforcement delay, before (left) and after (right) level matching (Fig. 5).

[Fig. S7 (PDF)](figures/fig05_estimate_delay_unproc.pdf) shows the change relative to UNPROC with perfect separation. [Fig. S5 (PDF)](figures/fig03_separator_sdr_unproc.pdf) shows the corresponding change with symmetric leakage and no delay. These are the two boundary conditions of Fig. 4 of the paper. Shading indicates ±1 SEM across six pairs.

## S6. Equivalent SDR and comparison with symmetric leakage

We fitted the estimate of A at each ear to a linear combination of the two clean contributions delayed by the separator's delivery delay. Let a and b denote the least-squares coefficients of A and B. For each ear we calculated the squared ratio (b/a)² and the ratio of residual energy to the energy of the fitted signal. For each ratio separately, we averaged its value in decibels across ears. We converted both averages back to linear units, added them and expressed the reciprocal in decibels. Under symmetric leakage, a = 1, b = κ and the residual vanishes, giving −20 log₁₀ κ dB.

[Fig. S6 (PDF)](figures/fig08_networks_with_mask_leakage.pdf) compares the spatial mask (FP64) and networks (FP32) at their nominal delays with symmetric leakage at zero delay. We retained the 11 separations common to both experiments, excluding 30° from the 12 separations in Table 2. We computed the median equivalent SDR and mean change in MBSTOI within each pair before taking the median and mean, respectively, across pairs. Error bars indicate ±1 SEM. The difference from the simulated curve includes the effect of delay as well as differences in the nature of the estimation errors.

## S7. Gaussian width, spatial reference and training

For talkers at 0 and φ, let r = σ/φ. For φ ≤ 120°, integration of the mean TIR improvement over the interval from −φ/2 to φ/2 gives

$$
\frac{\overline{\Delta\mathrm{TIR}}}{G} =
r\sqrt{\frac{\pi}{2}}\left[
3\operatorname{erf}\left(\frac{1}{2\sqrt{2}r}\right)-
\operatorname{erf}\left(\frac{3}{2\sqrt{2}r}\right)\right].
$$

Maximizing this expression gives r ≈ 0.3998. For φ > 120°, the distance to B exceeds 180° along the unwrapped arc for head azimuths θ below φ − 180°. In that portion of the integral we use 360° − φ + θ instead of φ − θ. Numerical maximization gives r ≈ 0.33 at φ = 180°.

The additional input to the REF networks was

$$
u[n]=(h_{0,R}*d_L)[n]-(h_{0,L}*d_R)[n],
$$

where the two 307-sample impulse responses correspond to the frontal direction. The contribution of a frontal source cancels because convolution is commutative. This is a blocking matrix of the type used in generalized sidelobe cancellers (Griffiths and Jim, 1982, and Gannot et al., 2001).

During training, B was more than 10° from the frontal direction and the input TIR was drawn uniformly between −5 and 5 dB. We used AdamW with an initial learning rate of 0.001, batches of eight mixtures and 1,000 updates per epoch. We retained the checkpoint with the lowest validation loss over 60 epochs. Each training target was delayed by D samples.

For timing, we ran each ONNX model on a 4-s binaural noise signal in a single call to ONNX Runtime on one AMD x86-64 CPU thread. We divided the median execution time after one warm-up by the signal duration. The [precision comparison](network_quantization.csv) includes all FP16 measurements.
