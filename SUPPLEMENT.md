# Supplementary methods and results

[Interactive listening demonstration](https://brianlahr.github.io/my-portfolio/jaes-aar/) · [Network results](network_results.csv) · [Numerical precision](network_quantization.csv)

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

## S2. Integrated network evaluation

The head remained at 0°. Talker B was placed on either side at 10°, 20°, 30°, 40°, 60°, 80°, 90°, 100°, 120°, 140°, 160° or 180°. The rear position was included once, giving 23 placements. We moved A toward B by 0°, 4° or 10°. The Gaussian width depended on the nominal separation. The gain of A depended on its actual azimuth. At the smallest nominal separation the largest displacement places both talkers at the same azimuth. This condition was retained.

For each network, we subtracted the delayed estimate of A from the equally delayed mixture to obtain the residual for B. Both signals received their respective excess gains at a peak gain of 20 dB. We added the reinforcement to the undelayed mixture. The matched oracle used the clean contributions at the same delivery delay.

Each FP32 network contributed 138 scenes per offset. FP16 and INT8 were evaluated on axis only. This gives 4,140 MBSTOI records across six networks. We averaged the placements within each pair and report means and standard errors across six pairs. Each nonrear separation therefore contributes twice as many placements as the rear direction.

HASPI was evaluated in FP32 at zero offset for 30°, 60°, 90°, 120° and 180°. Nine placements, six pairs, six networks and three hearing profiles give 972 records. Raw scores subtract the unprocessed score. Matched scores subtract the score obtained after amplifying the mixture to the output RMS level with the same gain at both ears. The clean reference retains its original calibration. Both measures average the two ear scores.

### Target displacement

Mean ΔMBSTOI relative to the unprocessed mixture in each geometry.

| Network | 0° | 4° | 10° |
|---|---:|---:|---:|
| NET-RAW | 0.186 | 0.083 | −0.063 |
| SMALL-RAW | 0.177 | 0.067 | −0.065 |
| SMALL-RAW-JIT4 | 0.170 | 0.175 | 0.005 |
| SMALL-RAW-L16 | 0.189 | 0.059 | −0.054 |
| SMALL-REF-L16 | 0.190 | 0.059 | −0.063 |
| SMALL-REF-JIT4-L16 | 0.186 | 0.190 | −0.009 |

At 4°, both models trained with angular deviations improved over their respective counterparts in all six pairs. At 10°, their means remained near zero. Excluding the coincident direction gave 0.005 and −0.009 respectively, to three decimal places.

## S3. Earlier six-second experiments

The earlier [separator study](https://github.com/BrianLahr/jaes-special-issue-nov26) used nominal separations of 20°, 60° and 120° on either side. Its results were analyzed separately from S2.

The conventional MASK control used complementary time-frequency masks and 27 pairs, comprising p096–p101 and 24 additional pairs. At a delay of 96 samples, mean ΔMBSTOI was 0.024 at 20 dB and −0.025 at 10 dB. These values cannot be compared directly with the network means in S2.

The preregistered neural comparisons used p090–p095 at all offsets and p096–p101 on axis. Only A was reinforced at the peak gain, including for displaced targets. The protocol examined model size, training with angular deviations and the spatial reference for the short window. Its noninferiority margin of 0.01 applied to the original size comparison. No such test is claimed for S2.

## S4. Listening examples

The interactive demonstration uses synthetic speech and MIT KEMAR responses. The fixed network examples illustrate specific listening conditions. The offset preset maintains a 60° separation, whereas S2 moves A toward a stationary B. The free placement mode uses ideal source images. The examples do not reproduce the EARS trials or provide listener validation.
