# Supplementary methods and results

[Interactive listening demonstration](demo.html#listen) · [Separator results](network_results.csv) · [Numerical precision](network_quantization.csv)

## S1. Speech material and experimental design

The six evaluation pairs were fixed before varying the geometry. We used the first four seconds of each six-second excerpt of regular speech from EARS [1]. Both recordings were resampled to 44.1 kHz and normalized to the same RMS level before filtering with the KEMAR responses. The excerpt selection is recorded in the benchmark manifest `configs/manifests/jaes_kemar_g20_brian_val6_speech.json`.

| Pair | Talker A | Talker B |
|---|---|---|
| 01 | p096 | p097 |
| 02 | p098 | p099 |
| 03 | p100 | p101 |
| 04 | p090 | p091 |
| 05 | p092 | p093 |
| 06 | p094 | p095 |

Training used p001–p081 and checkpoint selection used p082–p089. The six pairs above were used throughout development. They do not constitute an independent final test. Speakers p102–p107 are excluded from the results reported here.

### Binaural rendering

We convolved each voice with the left and right in-ear responses of KEMAR from the MMHR-HRIR database [2] at zero elevation. Unless otherwise specified, A was at 0° and B was placed on either side of A. Equalizing the source levels before convolution sets the input TIR to 0 dB. The filtering can change this ratio at each ear. The rendering, the frontal reference and the training data share the same mannequin. Generalization to individual listeners or other head-related transfer functions remains open.

### Angular separations

The entries below give nominal separations before any displacement of A. The Gaussian-width comparison weights each separation equally. The separator comparison weights each placement of B equally, counting the rear direction once.

| Experiment | Separations (degrees) |
|---|---|
| Gaussian width (Fig. 2) | 10, 20, 40, 60, 80, 100, 120, 140, 160, 180 |
| Gain versus delay or leakage (Fig. 3) | 10 to 180 in steps of 10 |
| Joint leakage and delay (Fig. 4) | 10, 20, 40, 60, 80, 90, 100, 120, 140, 160, 180 |
| Separators (Tables 2 and 3) and repeated rotations, MBSTOI | 10, 20, 30, 40, 60, 80, 90, 100, 120, 140, 160, 180 |
| HASPI (Fig. 5, Table 2 and repeated rotations) | 30, 60, 90, 120, 180 |
| Single turns (S9) | 10, 20, 30, 60, 90, 120, 180 |

## S2. Integrated separator evaluation

The head remained at 0°. Talker B was placed on either side at 10°, 20°, 30°, 40°, 60°, 80°, 90°, 100°, 120°, 140°, 160° or 180°. The rear position was included once, giving 23 placements. We moved A toward B by 0°, 4° or 10°. The Gaussian width depended on the nominal separation. The gain of A depended on its actual azimuth. At the smallest nominal separation the largest displacement places both talkers at the same azimuth. We retained this condition. Moving A alone holds the direction of B fixed, whereas a head turn changes both relative azimuths. The 4° and 10° offsets probe the boundary of the JIT4 training range and a direction outside it, respectively.

For each separator, we subtracted the delayed estimate of A from the equally delayed mixture to obtain the residual for B. Both signals received their respective excess gains at a peak gain of 20 dB. We added the reinforcement to the undelayed mixture. The matched oracle used the clean contributions at the same delivery delay.

Each FP32 network contributed 138 scenes per offset. FP16 and INT8 were evaluated on axis only. This gives 4,140 MBSTOI records across six networks. We averaged the placements within each pair and report means and standard errors across six pairs. Each nonrear separation therefore contributes twice as many placements as the rear direction.

HASPI was evaluated in FP32, FP16 and INT8 at zero offset for 30°, 60°, 90°, 120° and 180°. Nine placements, six pairs, six networks, three precisions and three hearing profiles give 2,916 records. The columns marked B in the CSV files report changes relative to the level-matched mixture. Raw scores subtract the unprocessed score. Matched scores subtract the score obtained after amplifying the mixture to the output RMS level with the same gain at both ears. For HASPI, the clean reference retains its original calibration in Fig. 5 and Table 2. We averaged HASPI scores across ears. MBSTOI [3] incorporates better-ear listening and binaural interaction.

We evaluated the conventional spatial mask in FP64 on the same scenes using windows of 64, 128 and 512 samples. Its templates correspond to 0° for A and the actual direction of B. The three configurations add 1,242 MBSTOI and 486 HASPI records. No inference times were measured for MASK.

Each MASK frame uses one window and a 50% hop, so the delivery delays are 96, 192 and 768 samples. The posterior probability of A in each bin is smoothed recursively across frames, p(t) = c·p(t−1) + (1 − c)·p̂(t), with c = 0.5 per 256-sample hop. For a hop of h samples, the coefficient was rescaled to c^(h/256) so that the time constant remained 256/ln 2 ≈ 369 samples (8.4 ms). Consequently, previous frames contribute to each estimate even though the spectral analysis uses a single window.

[Fig. S4 (PDF)](figures/figS4_separators_by_separation.pdf) shows the mean change in MBSTOI relative to the unprocessed mixture at each angular separation for the networks (left) and MASK (right). The listener faces A at a peak gain of 20 dB. The solid black curve represents perfect separation without delay (ORACLE₀) and the dotted curves perfect separation at each separator's delay (ORACLE<sub>D</sub>). Shaded areas indicate ±1 SEM across six pairs of talkers.

HASPI internally aligns the signals for all configurations. Level matching controls for overall amplification. Neither procedure removes spectral changes due to superposition. Delayed oracle rows in the CSV contain MBSTOI only. The ideal HASPI reference uses zero delay.

### HASPI and the delivery delay

HASPI version 2 [4] first aligns the whole processed signal with the reference and then aligns the envelope in each auditory band within ±100 ms. At G = 20 dB the delayed reinforcement predominates over the direct sound, so the alignment compensates most of the delivery delay. The scores can therefore remain high at long delivery delays. For MASK, increasing the window from 64 to 512 samples raised the median equivalent SDR from 4.7 to 8.9 dB. Over the same range, the mean level-matched ΔHASPI for N3 increased from 0.079 to 0.288, whereas the mean ΔMBSTOI decreased from +0.024 to −0.214. ΔMBSTOI is evaluated against the time reference of the direct sound (Sec. S8). The HASPI values for MASK-N128 and MASK-N512 describe predicted intelligibility after alignment and cannot isolate the effect of delivery delay. The same applies, to a much smaller extent, to the networks (D = 24 or 96 samples). At those delays, ORACLE<sub>D</sub> lost only 0.001 to 0.017 in mean MBSTOI relative to ORACLE<sub>0</sub>.

### Numerical precision

Mean change relative to FP32 at δ = 0° and G = 20 dB (± one standard error across six pairs of talkers); the complete values are in the [precision comparison](network_quantization.csv). FP16 nearly halved the file size of every network and changed mean ΔMBSTOI and mean level-matched ΔHASPI by less than 0.001. RTF increased in FP16 (for example, from 0.025 to 0.058 for SMALL-RAW) on the processor used.

| Network | FP16 size (MB) | INT8 size (MB) | ΔMBSTOI, INT8 − FP32 | ΔHASPI NH, INT8 − FP32 | ΔHASPI N3, INT8 − FP32 | ΔHASPI S2, INT8 − FP32 |
|---|---:|---:|---:|---:|---:|---:|
| NET-RAW | 5.96 | 3.45 | −0.018 ± 0.008 | −0.013 ± 0.010 | −0.009 ± 0.007 | −0.007 ± 0.014 |
| SMALL-RAW | 1.17 | 0.84 | −0.012 ± 0.006 | −0.007 ± 0.006 | −0.006 ± 0.005 | −0.012 ± 0.010 |
| SMALL-RAW-JIT4 | 1.17 | 0.84 | −0.012 ± 0.006 | −0.010 ± 0.008 | −0.007 ± 0.005 | −0.015 ± 0.013 |
| SMALL-RAW-L16 | 1.12 | 0.78 | −0.012 ± 0.005 | −0.017 ± 0.009 | −0.007 ± 0.003 | −0.011 ± 0.010 |
| SMALL-REF-L16 | 1.16 | 0.80 | −0.013 ± 0.005 | −0.012 ± 0.006 | −0.004 ± 0.004 | −0.008 ± 0.014 |
| SMALL-REF-JIT4-L16 | 1.16 | 0.80 | −0.015 ± 0.005 | −0.016 ± 0.009 | −0.001 ± 0.009 | −0.010 ± 0.013 |

### Arithmetic load

For the networks, GFLOP/s in Table 1 was counted with the PyTorch FLOP counter on one second of input, which counts two operations per multiply–accumulate (MAC/s = GFLOP/s / 2). For MASK it was estimated analytically from the streaming implementation, counting each elementary arithmetic or transcendental operation once. Per frame of N samples (hop H = N/2), both ears are windowed, transformed with real FFTs and resynthesized with real inverse FFTs and overlap-add (4 · 2.5 N log₂ N for the transforms, split-radix estimate, plus 6N for windowing and overlap-add). In each of the N/2 + 1 bins, the mask requires about 58 operations: two magnitudes, ILD, IPD, the distances to the two HRTF templates, the sigmoid, the recursive smoothing, the reliability test, the floor and the masking of both ears. The residual adds 2H per hop. At 44.1 kHz this gives 8.6, 9.4 and 11.1 MFLOP/s for N = 64, 128 and 512 (4.3, 4.7 and 5.6 MMAC/s), two to three orders of magnitude below the networks (1.4 to 7.9 GFLOP/s).

### Paired comparisons between networks

Differences in mean ΔMBSTOI (FP32, δ = 0°, G = 20 dB) between networks, calculated within each pair of talkers. We report the mean ± one standard error of the paired differences across six pairs and the number of pairs in which the difference was positive.

| Comparison | Mean difference | Positive pairs |
|---|---:|---:|
| SMALL-REF-L16 − NET-RAW | +0.004 ± 0.003 | 5/6 |
| SMALL-RAW-L16 − NET-RAW | +0.003 ± 0.003 | 5/6 |
| SMALL-REF-L16 − SMALL-RAW-L16 | +0.001 ± 0.000 | 6/6 |
| SMALL-RAW-L16 − SMALL-RAW | +0.012 ± 0.003 | 6/6 |
| NET-RAW − SMALL-RAW | +0.009 ± 0.001 | 6/6 |
| SMALL-RAW-JIT4 − SMALL-RAW | −0.008 ± 0.001 | 0/6 |
| SMALL-REF-JIT4-L16 − SMALL-REF-L16 | −0.004 ± 0.001 | 0/6 |

The three highest means with the direct reference differed by at most 0.004. Their order changed with the timing of the reference (Sec. S8). Shortening the window of SMALL-RAW increased the improvement in every pair. Adding the spatial reference produced a consistent but negligible change. Training with angular deviations cost a few thousandths with the listener facing A.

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

At 4°, both models trained with angular deviations improved over their respective counterparts in all six pairs. Relative to SMALL-RAW and SMALL-REF-L16, the mean changes were +0.107 and +0.131 at 4°, compared with −0.008 and −0.004 at 0°. We calculated these differences before rounding the individual means. At 10°, their means remained near zero. Excluding the coincident direction gave 0.005 and −0.009 respectively, to three decimal places.

## S3. Fixed and adaptive Gaussian widths

For each of the six pairs of talkers, we selected the Gaussian width using the other five pairs. We either selected a single width across ten angular separations or selected a width separately for each separation. Both searches used the same grid from 2° to 90° in steps of 4°. The analytical rule in [S7](#s7) requires only the angular separation.

With perfect separation at 20 dB peak gain and no reinforcement delay, each selection of five pairs yielded a fixed width of 38°. We averaged the ten separations equally within each held-out pair.

| Width | Mean ΔMBSTOI ± SEM |
|---|---:|
| Fixed at 38° | 0.118 ± 0.015 |
| Analytical | 0.154 ± 0.020 |
| Selected for each separation | 0.155 ± 0.020 |

The analytical width improved the mean over the fixed width by 0.036 ± 0.005. All six pairs benefited on average. The difference was largest at 10° and 20° (0.172 and 0.110). The circles in Fig. 2 show maxima of the full sample curves. The table reports performance on the held-out pair in each fold.

### Sensitivity to reinforcement delay

[Fig. S6 (PDF)](figures/figS6_width_validation.pdf) repeats the selection at each delay. In each fold the fixed width was common to all ten separations, whereas the second search allowed a different width at each separation. Both used only the five training pairs in that fold. The analytical rule was unchanged. Panel (a) shows the held-out means. Panel (b) subtracts each selected policy from the analytical rule within each held-out pair. Bands show ±1 SEM across the six pairs.

At zero delay the analytical and separation-specific choices differed by less than 0.001 in mean ΔMBSTOI. At 17.41 ms the analytical rule gave −0.153, whereas both searches gave −0.028. The analytical rule maximizes the mean improvement in TIR for ideal, synchronous reinforcement. The delay-dependent searches optimize a different quantity, MBSTOI with the direct time reference of S8.

## S4. Listening examples

The [interactive demonstration](demo.html#listen) uses synthetic speech and MIT KEMAR responses. The fixed examples illustrate specific listening conditions for the six networks and for MASK with windows of 64, 128 and 512 samples. The MASK examples were rendered with the separator of S2 on the demonstration scenes, using the templates of 0° for A and of the true direction of B, and are delivered at their native delays of 96, 192 and 768 samples. The offset preset maintains a 60° separation, whereas S2 moves A toward a stationary B. The free placement mode uses ideal source images. The examples do not reproduce the EARS trials or provide listener validation.

## S5. Boundary conditions of Figs. 4 and 5

Figs. S1 and S2 show the two boundary conditions of Fig. 4 of the paper at 10°, 90° and 180°, at a peak gain of 20 dB. Panels (a) give the change relative to the unprocessed mixture (UNPROC). Panels (b) give the change relative to perfect separation without reinforcement delay (ORACLE₀). Shaded areas indicate ±1 SEM across six pairs of talkers.

Fig. S1. Effect of reinforcement delay on MBSTOI with perfect separation: [(a) vs. UNPROC (PDF)](figures/figS1a_delay_vs_unproc.pdf), [(b) vs. ORACLE₀ (PDF)](figures/figS1b_delay_vs_oracle0.pdf).

Fig. S2. Effect of symmetric leakage on MBSTOI with no reinforcement delay: [(a) vs. UNPROC (PDF)](figures/figS2a_leakage_vs_unproc.pdf), [(b) vs. ORACLE₀ (PDF)](figures/figS2b_leakage_vs_oracle0.pdf).

[Fig. S3 (PDF)](figures/figS3_haspi_leakage_vs_oracle0.pdf). Effect of symmetric leakage on HASPI relative to ORACLE₀, averaged over five separations with no reinforcement delay, before (left) and after (right) level matching. Fig. 5 of the paper gives the change relative to UNPROC.

## S6. Equivalent SDR and comparison with symmetric leakage

For each ear e we aligned the clean contributions of A and B with the estimate by delaying them by D samples. We fitted two real coefficients by least squares over samples D through N − 1 of the N-sample output. With the delayed signals written as vectors, the fitted component and residual are

$$
v_e=a_e x_{A,e}+b_e x_{B,e},\qquad
r_e=\hat{x}_{A,e}-v_e .
$$

We expressed leakage as a squared coefficient ratio and the remaining distortion as a ratio of energies,

$$
q_e=\left(\frac{b_e}{a_e}\right)^2,\qquad
p_e=\frac{\lVert r_e\rVert^2}{\lVert v_e\rVert^2}.
$$

Averaging each ratio in decibels across ears and returning to linear units gives its geometric mean. We added the two contributions before converting the reciprocal to decibels,

$$
\mathrm{SDR}_{\mathrm{eq}}=-10\log_{10}
\left(\sqrt{q_L q_R}+\sqrt{p_L p_R}\right).
$$

Under symmetric leakage with linearly independent contributions, a = 1, b = κ and the residual vanishes, giving −20 log₁₀ κ dB. For an estimated voice, two separators can have the same equivalent SDR with different proportions of interference and distortion. The fit removes the common delay from the comparison of waveforms. The intelligibility score retains that delay.

[Fig. S5 (PDF)](figures/figS5_separators_leakage.pdf) compares the spatial mask (FP64) and networks (FP32) at their nominal delays with symmetric leakage at zero delay. We retained the 11 separations common to both experiments, excluding 30° from the 12 separations in Table 2. We computed the median equivalent SDR and mean change in MBSTOI within each pair before taking the median and mean, respectively, across pairs. Error bars indicate ±1 SEM. The right panel enlarges the region occupied by the networks. The difference from the simulated curve includes the effect of delay as well as differences in the nature of the estimation errors.

## S7. Analytical Gaussian width and separator implementation

### From the gain law to the angular mean

Let θ be the head azimuth and φ the separation between A at 0° and B at φ. We write the Gaussian weight at angular distance α as

$$
w(\alpha)=\exp\left(-\frac{\alpha^2}{2\sigma^2}\right),
\qquad 20\log_{10}g_j=G\,w(\alpha_j).
$$

With perfect separation and no delay, the change in TIR is the difference between the two gains in decibels. We give equal weight to head orientations from −φ/2 to φ/2. For a positive peak gain G, division by G gives

$$
\frac{\overline{\Delta\mathrm{TIR}}}{G}
=\frac{1}{\phi}\int_{-\phi/2}^{\phi/2}
\left[w(\theta)-w(\alpha_B)\right]\,d\theta .
$$

Here we used the symmetry of w for A. Reflection of the scene gives the same mean. Define the antiderivative and the dimensionless width ratio by

$$
F(x)=\int_0^x w(t)\,dt
=\sigma\sqrt{\frac{\pi}{2}}\operatorname{erf}
\left(\frac{x}{\sqrt{2}\sigma}\right),\qquad r=\frac{\sigma}{\phi}.
$$

The integral for A is twice F(φ/2). For φ ≤ 120°, the distance to B is φ − θ throughout the interval. Its integral is F(3φ/2) − F(φ/2). Subtracting and dividing by φ gives

$$
\frac{\overline{\Delta\mathrm{TIR}}}{G} =
r\sqrt{\frac{\pi}{2}}\left[
3\operatorname{erf}\left(\frac{1}{2\sqrt{2}r}\right)-
\operatorname{erf}\left(\frac{3}{2\sqrt{2}r}\right)\right].
$$

Numerical maximization gives r ≈ 0.3998 for every separation in this range.

### Shorter arc beyond 120°

For φ > 120°, the unwrapped distance to B exceeds 180° below θ₀ = φ − 180°. On this part of the interval the shorter distance is 360° − φ + θ. Splitting the integral for B at θ₀ gives

$$
I_B=\int_{-\phi/2}^{\theta_0}w(360^\circ-\phi+\theta)\,d\theta
+\int_{\theta_0}^{\phi/2}w(\phi-\theta)\,d\theta .
$$

The two intervals contribute F(180°) − F(360° − 3φ/2) and F(180°) − F(φ/2), respectively. With C = 180°/φ, the resulting expression is

$$
\frac{\overline{\Delta\mathrm{TIR}}}{G}
=r\sqrt{\frac{\pi}{2}}\left[
3\operatorname{erf}\left(\frac{1}{2\sqrt{2}r}\right)
-2\operatorname{erf}\left(\frac{C}{\sqrt{2}r}\right)
+\operatorname{erf}\left(\frac{2C-3/2}{\sqrt{2}r}\right)\right].
$$

At 120° the two expressions coincide because C = 3/2. At 180° we have C = 1 and obtain

$$
\frac{\overline{\Delta\mathrm{TIR}}}{G}
=r\sqrt{\frac{\pi}{2}}\left[
4\operatorname{erf}\left(\frac{1}{2\sqrt{2}r}\right)
-2\operatorname{erf}\left(\frac{1}{\sqrt{2}r}\right)\right].
$$

[Fig. S7 (PDF)](figures/figS7_analytical_width.pdf) shows the normalized mean and its maxima. The maximizing ratios at 140°, 160° and 180° are approximately 0.3934, 0.3667 and 0.3301. Neither the speech waveforms nor the ear responses enter this calculation.

### Spatial reference and network training

The additional input to the REF networks was

$$
u[n]=(h_{0,R}*d_L)[n]-(h_{0,L}*d_R)[n],
$$

where the two 307-sample impulse responses correspond to the frontal direction. The contribution of a frontal source cancels because convolution is commutative. This is a blocking matrix of the type used in generalized sidelobe cancellers [5, 6].

During training, B was more than 10° from the frontal direction and the input TIR was drawn uniformly between −5 and 5 dB. We trained the binaural Conv-TasNet models [7] in mixed precision using a single random seed (20261207) per configuration. We used AdamW with an initial learning rate of 0.001, weight decay of 0.00001, batches of eight mixtures and 1,000 updates per epoch. We retained the checkpoint with the lowest validation loss over 60 epochs. Each training target was delayed by D samples.

For each of the six trained networks, the causality check reversed the input from sample index 44,107 onward at both ears. In double precision on the CPU, the delivered output before that index remained identical in each check. This test probes dependence on future input at the chosen boundary. It does not measure processing time.

For timing, we ran each ONNX model on a 4-s binaural noise signal in a single call to ONNX Runtime on one AMD x86-64 CPU thread. We divided the median execution time of five runs after one warm-up by the signal duration. These measurements characterize offline throughput. They do not establish that each hop can be processed within its deadline. The [precision comparison](network_quantization.csv) includes all FP16 measurements.

## S8. Reinforcement delay, peak gain and the time reference of MBSTOI

### Interference between the direct and reinforced paths

For a stationary head and an ideal estimate of one voice, let c = g − 1 denote its excess gain and τ = D/fₛ, where fₛ is the sampling frequency. Relative to the direct contribution, the frequency response is

$$
H(f)=1+c\,e^{-\mathrm{i}2\pi f\tau},\qquad
|H(f)|^2=1+c^2+2c\cos(2\pi f\tau).
$$

For positive delay, adjacent peaks are spaced by 1/τ. The ideal maximum and minimum magnitudes are 1 + c and |1 − c| for nonnegative c. Their ratio gives the peak-to-notch difference in decibels,

$$
R=20\log_{10}\frac{1+c}{|1-c|}.
$$

When the listener faces A, its direct and reinforced contributions have equal amplitude at a peak gain of approximately 6.02 dB. The ideal response then has exact zeros. At 6, 10 and 20 dB the peak-to-notch differences are approximately 52.5, 8.7 and 1.94 dB, respectively. At zero delay the two contributions add in phase at every frequency.

### Reinforcement alone and the direct reference

In Figs. 3 and 4 and Table 2, the clean reference retains the timing of the direct sound (the speech intelligibility assessment in the paper), since the direct sound determines when each talker is heard in an acoustically open device. A delayed reinforcement presented alone is therefore penalized even though no comb filtering can occur. To separate the two effects, we compared each peak gain with the reinforcement alone at G = 20 dB, that is, without the direct sound.

Reduction in mean ΔMBSTOI relative to τ = 0 with perfect separation (Fig. 3 of the paper, left). Means over 18 separations within each pair of talkers, then mean ± one standard error across six pairs.

| τ (ms) | G = 6 dB | G = 10 dB | G = 15 dB | G = 20 dB | Reinforcement alone |
|---:|---:|---:|---:|---:|---:|
| 1.45 | −0.119 ± 0.009 | −0.051 ± 0.003 | −0.018 ± 0.000 | −0.009 ± 0.001 | −0.008 ± 0.001 |
| 2.18 | −0.156 ± 0.012 | −0.067 ± 0.004 | −0.028 ± 0.001 | −0.018 ± 0.002 | −0.017 ± 0.002 |
| 4.35 | −0.128 ± 0.005 | −0.088 ± 0.003 | −0.061 ± 0.006 | −0.056 ± 0.007 | −0.059 ± 0.006 |
| 5.80 | −0.151 ± 0.009 | −0.122 ± 0.005 | −0.093 ± 0.009 | −0.088 ± 0.010 | −0.093 ± 0.009 |
| 8.71 | −0.179 ± 0.011 | −0.177 ± 0.010 | −0.159 ± 0.015 | −0.156 ± 0.016 | −0.166 ± 0.015 |
| 11.61 | −0.185 ± 0.008 | −0.216 ± 0.014 | −0.219 ± 0.020 | −0.224 ± 0.022 | −0.239 ± 0.020 |
| 17.41 | −0.210 ± 0.006 | −0.291 ± 0.023 | −0.324 ± 0.032 | −0.338 ± 0.034 | −0.360 ± 0.033 |

At G = 20 dB, the reinforcement alone reproduced the reduction to within 0.022 at every delay. At this gain, most of the decrease therefore reflects the time difference between the reinforcement and the reference. At G = 6 dB, by contrast, the direct sound accounted for most of the reduction at short delays (0.119 vs. 0.008 at 1.45 ms), consistent with comb filtering between contributions of comparable level.

Mean ΔMBSTOI relative to UNPROC with symmetric leakage and no reinforcement delay (Fig. 3 of the paper, right), averaged as above.

| Leakage SDR (dB) | G = 6 dB | G = 10 dB | G = 15 dB | G = 20 dB | Reinforcement alone |
|---:|---:|---:|---:|---:|---:|
| ∞ | +0.103 ± 0.012 | +0.150 ± 0.019 | +0.190 ± 0.025 | +0.215 ± 0.029 | +0.249 ± 0.034 |
| 40 | +0.102 ± 0.012 | +0.149 ± 0.018 | +0.188 ± 0.025 | +0.212 ± 0.029 | +0.245 ± 0.034 |
| 30 | +0.100 ± 0.011 | +0.145 ± 0.018 | +0.182 ± 0.024 | +0.206 ± 0.028 | +0.237 ± 0.032 |
| 20 | +0.092 ± 0.011 | +0.132 ± 0.016 | +0.166 ± 0.021 | +0.187 ± 0.024 | +0.215 ± 0.029 |
| 10 | +0.067 ± 0.008 | +0.096 ± 0.011 | +0.120 ± 0.014 | +0.134 ± 0.016 | +0.152 ± 0.019 |
| 7.5 | +0.056 ± 0.006 | +0.080 ± 0.009 | +0.099 ± 0.011 | +0.110 ± 0.013 | +0.124 ± 0.015 |
| 5 | +0.042 ± 0.005 | +0.059 ± 0.007 | +0.072 ± 0.008 | +0.080 ± 0.009 | +0.090 ± 0.010 |
| 2.5 | +0.023 ± 0.003 | +0.032 ± 0.004 | +0.039 ± 0.004 | +0.044 ± 0.005 | +0.049 ± 0.005 |
| 0 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |

At 0 dB both VSOs contain the same mixture, so the output equals the unprocessed mixture scaled by a common gain.

### Changing the timing of the clean reference

Table 2 uses the full 4 s. For the paired comparison below, we discarded the first 768 samples (17.41 ms) from every output and from UNPROC to give all delays the same analysis interval. This accounts for the small differences from Table 2. With the direct reference we compared output sample n with target sample n. With the delayed reference we compared the **same output** with target sample n − D at both ears. UNPROC retained the direct reference throughout. We evaluated both choices for each scene without selecting the higher score.

At 20 dB peak gain, we averaged the 23 placements of B (12 separations) within each pair with the listener facing A. Values are means across six pairs. The paired change is delayed minus direct (mean ± SEM). The last two columns give the loss relative to perfect separation at the same delay and with the same reference. Networks used FP32 and MASK used FP64.

| Separator | ΔMBSTOI direct | ΔMBSTOI delayed | Paired change | Loss direct | Loss delayed |
|---|---:|---:|---:|---:|---:|
| MASK-N64 | 0.021 | 0.034 | +0.013 ± 0.002 | 0.174 | 0.177 |
| MASK-N128 | 0.011 | 0.055 | +0.044 ± 0.005 | 0.147 | 0.157 |
| MASK-N512 | -0.218 | 0.067 | +0.285 ± 0.034 | 0.088 | 0.142 |
| NET-RAW | 0.185 | 0.200 | +0.016 ± 0.001 | 0.011 | 0.011 |
| SMALL-RAW | 0.176 | 0.191 | +0.015 ± 0.001 | 0.020 | 0.020 |
| SMALL-RAW-JIT4 | 0.168 | 0.183 | +0.015 ± 0.001 | 0.027 | 0.028 |
| SMALL-RAW-L16 | 0.189 | 0.190 | +0.001 ± 0.000 | 0.023 | 0.023 |
| SMALL-REF-L16 | 0.190 | 0.191 | +0.001 ± 0.000 | 0.022 | 0.022 |
| SMALL-REF-JIT4-L16 | 0.186 | 0.187 | +0.001 ± 0.000 | 0.026 | 0.026 |

With perfect separation at 17.41 ms over the 18 separations of Fig. 3, mean ΔMBSTOI changed from −0.129 to 0.209 at 20 dB and from −0.109 to −0.114 at 6 dB. With the delayed reference, the reinforcement alone at 20 dB yielded 0.248 at both 0 and 17.41 ms.

For the 11 separations of the leakage experiment, we also retained the estimate of A and obtained B by subtracting that estimate from the mixture before applying the common delay. At 20 dB with the listener facing A, the largest absolute change in mean ΔMBSTOI from symmetric leakage was below 0.001 across separations, SDRs, delays and both references. In this geometry B receives little additional gain. With the delayed reference, the lowest mean at positive SDR was 0.034 (60°, 2.5 dB, 17.41 ms).

## S9. Head rotation and the timing of gain changes

### A single change of interlocutor

The listener faced B for 0.5 s, turned toward A at constant speed and then remained facing A. We included turns lasting at most 3 s. We scored the entire 4 s and the interval from movement onset through 0.5 s after arrival, extending the latter to at least 0.6 s. Both scores use A as the target throughout. The entries below are paired changes in MBSTOI relative to instantaneous control at 120°/s (mean ± SEM across pairs). Only the orientation used to set the gains was delayed.

| Separation | Pairs | Transition, 40 ms | Transition, 80 ms | Transition, 200 ms | Full 4 s, 200 ms |
|---|---:|---:|---:|---:|---:|
| 10° | 5 | -0.087 ± 0.010 | -0.161 ± 0.026 | -0.413 ± 0.087 | -0.041 ± 0.014 |
| 20° | 5 | -0.044 ± 0.010 | -0.088 ± 0.020 | -0.362 ± 0.074 | -0.044 ± 0.013 |
| 30° | 6 | -0.033 ± 0.011 | -0.082 ± 0.028 | -0.270 ± 0.072 | -0.039 ± 0.011 |
| 60° | 6 | -0.034 ± 0.007 | -0.072 ± 0.013 | -0.188 ± 0.023 | -0.042 ± 0.005 |
| 90° | 6 | -0.029 ± 0.005 | -0.060 ± 0.010 | -0.165 ± 0.027 | -0.046 ± 0.007 |
| 120° | 6 | -0.024 ± 0.004 | -0.050 ± 0.009 | -0.129 ± 0.017 | -0.046 ± 0.006 |
| 180° | 6 | -0.016 ± 0.002 | -0.031 ± 0.003 | -0.077 ± 0.009 | -0.039 ± 0.006 |

The runs for pair 01 (p096 and p097) at 10° and 20° did not complete. The MBSTOI calculation encountered too few frames in a transition window. Both averages at each of these separations therefore use the same five remaining pairs at every speed and delay. All other evaluated single turns use six pairs. Short windows contain few MBSTOI analysis segments. The two window lengths quantify the sensitivity of the score to the observation interval.

### Repeated rotations

We interpolated the binaural signals at the instantaneous orientation and delayed only the gains. Both voices were available without leakage or reinforcement delay. For each speed and separation, we subtracted the score with instantaneous control along the same trajectory from the score with delayed control. Positive values therefore indicate an increase.

For repeated rotations, the listener started at −φ/2 and reversed direction at each endpoint. At 10° and 120°/s the period is 167 ms. A delay close to one period can therefore give almost the same gains as instantaneous control. At 200 ms, the change in level-matched ΔHASPI over 4 s ranged from −0.027 to +0.023 across hearing profiles, velocities and the five separations tested.

[Fig. S8 (PDF)](figures/figS8_rotation_mbstoi.pdf) shows the changes in MBSTOI over 4 s. At 200 ms the means ranged from −0.016 to +0.012. A complete utterance can include several reversals. The average over these movements need not capture the loss during a single turn.

[Fig. S9 (PDF)](figures/figS9_rotation_haspi.pdf) separates NH, N3 and S2. For each control delay, including zero, we subtracted HASPI for the mixture amplified to that output level before comparing control conditions. The [rotation data](data/repeated_rotations.csv) give the mean and SEM across six pairs for each cell. Both maps use blue for increases and red for decreases.

## S10. Binaural cues in the estimated voice

We compensated the common delivery delay and compared the estimate of A with its clean binaural image using a 1,024-sample Hann window and a 256-sample hop. We retained bins where the power of A summed over both ears exceeded that of B by more than 10 dB and was within 40 dB of the peak for A. We averaged the absolute interaural level difference (ILD) error across these bins. From 100 to 1,500 Hz we divided the absolute wrapped interaural phase error by 2πf to estimate the absolute ITD error at frequency f. Values below describe the estimated signal before reinforcement. They do not measure perceived direction.

| Separator | ILD error at 0° (dB) | ITD error at 0° (µs) | At 4° (µs) | At 10° (µs) |
|---|---:|---:|---:|---:|
| MASK-N64 | 0.47 | 13.7 | 13.4 | 13.6 |
| MASK-N128 | 0.46 | 13.4 | 12.5 | 11.5 |
| MASK-N512 | 0.46 | 13.1 | 12.2 | 10.8 |
| NET-RAW | 0.28 | 3.8 | 48.2 | 123.3 |
| SMALL-RAW | 0.43 | 5.7 | 52.9 | 130.7 |
| SMALL-RAW-JIT4 | 0.52 | 8.2 | 8.1 | 92.6 |
| SMALL-RAW-L16 | 0.29 | 4.1 | 53.5 | 129.8 |
| SMALL-REF-L16 | 0.29 | 4.8 | 51.3 | 127.1 |
| SMALL-REF-JIT4-L16 | 0.38 | 5.9 | 6.5 | 102.2 |

As a control, we calculated ideal ratio masks from clean target power divided by the sum of the two clean source powers. We either summed powers across ears before calculating the mask or calculated each ear's mask separately. With A at 0°, the shared mask gave slightly smaller mean ITD errors at all three window lengths (16.0, 14.5 and 12.7 µs versus 18.9, 16.4 and 13.1 µs for 64, 128 and 512 samples). The corresponding differences in mean ΔMBSTOI with the delayed reference were +0.003, +0.003 and −0.002.

## S11. Statistical analysis and reproducibility

### Unit of analysis

The six pairs of talkers in S1 are the units of analysis. Mirrored placements, angles and processing conditions share the same utterances within each pair. For a paired contrast we first calculated the difference within each pair and then averaged those differences. We computed the standard error of the mean (SEM) as the sample standard deviation of the pair values divided by the square root of the number of contributing pairs. S9 identifies the two single-turn conditions with five pairs. A band of ±1 SEM describes variation in the estimated mean and is narrower than a 95% confidence interval.

The six folds in S3 share training pairs. Holding out one pair separates width selection from scoring within a fold, but the six pairs were also used during development. The means and paired differences describe this set. With one training seed per network, the reported uncertainty does not include variation between training runs.

### Reproducing the comparisons

For the separator means in S2, average placements within each pair, counting the rear direction once. For S3, give equal weight to the ten separations. In S6, retain the median for equivalent SDR even when reporting the mean change in MBSTOI. Differences between S2 and the timing comparison in S8 also reflect the common 768-sample exclusion in the latter.

The [data tables](data.html) distinguish the four-second evaluations from the sensitivity analyses. They include the width policies, repeated rotations, displacement conditions, numerical precision, timing references and binaural cue errors. The audio examples in S4 use different voices and responses.

### References

1. J. Richter, Y.-C. Wu, S. Krenn, S. Welker, B. Lay, S. Watanabe, A. Richard, and T. Gerkmann, “EARS: An Anechoic Fullband Speech Dataset Benchmarked for Speech Enhancement and Dereverberation,” *Proceedings of Interspeech 2024*, pp. 4873–4877, 2024.

2. J. Thiemann and S. van de Par, “A Multiple Model High-Resolution Head-Related Impulse Response Database for Aided and Unaided Ears,” *EURASIP J. Adv. Signal Process.*, vol. 2019, no. 1, p. 9, 2019.

3. A. H. Andersen, J. M. de Haan, Z.-H. Tan, and J. Jensen, “Refinement and Validation of the Binaural Short Time Objective Intelligibility Measure for Spatially Diverse Conditions,” *Speech Commun.*, vol. 102, pp. 1–13, 2018.

4. J. M. Kates and K. H. Arehart, “The Hearing-Aid Speech Perception Index (HASPI) Version 2,” *Speech Commun.*, vol. 131, pp. 35–46, 2021.

5. L. J. Griffiths and C. W. Jim, “An Alternative Approach to Linearly Constrained Adaptive Beamforming,” *IEEE Transactions on Antennas and Propagation*, vol. 30, no. 1, pp. 27–34, 1982.

6. S. Gannot, D. Burshtein, and E. Weinstein, “Signal Enhancement Using Beamforming and Nonstationarity with Applications to Speech,” *IEEE Transactions on Signal Processing*, vol. 49, no. 8, pp. 1614–1626, 2001.

7. Y. Luo and N. Mesgarani, “Conv-TasNet: Surpassing Ideal Time–Frequency Magnitude Masking for Speech Separation,” *IEEE/ACM Trans. Audio Speech Lang. Process.*, vol. 27, no. 8, pp. 1256–1266, 2019.
