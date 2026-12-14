# JAES · Head-Controlled Binaural Speech Enhancement in Augmented Auditory Reality

- [Supplementary methods and results](https://joaocolombari.github.io/jaes-aar/)
- [Interactive demonstration](https://joaocolombari.github.io/jaes-aar/demo.html)
- [Data and reproducibility](https://joaocolombari.github.io/jaes-aar/data.html)

The study is by João V. C. Carlet, Brian N. A. R. Lahr, Vinicius M. Pepino and Ben-Hur V. Borges. João and Brian prepared the listening demonstration. Its synthetic speech and MIT KEMAR responses are separate from the EARS and MMHR KEMAR benchmark.

## Editing and preview

Edit the scientific content in SUPPLEMENT.md and the page templates in tools/. Run the following from this directory with Python 3 and Pandoc 3.13.

```sh
python3 tools/build.py
python3 tools/check.py
python3 -m http.server 8000 --bind 127.0.0.1
```

Open http://127.0.0.1:8000/ and use stereo headphones. The Web Audio demonstration fetches the local files under assets/ over HTTP. GitHub Pages serves the generated HTML directly, so include index.html, demo.html and data.html when committing source changes. Math is rendered as native MathML.

The article tables use jaes_005. The repeated rotations, width policies and displacements use jaes_005. The sensitivity analyses listed under jaes_006 in data.html use the second campaign. Section IDs s1 through s11 are stable destinations for article references.

## Supplementary figures

Run `python3 tools/supplement_figures.py` with NumPy, SciPy, pandas and Matplotlib to regenerate Figs. S6–S9. Figure S6 reads the held-out means and paired errors from data/sigma_policies_paper_summary.csv. Figure S7 uses the normalized expressions in S7. Figures S8 and S9 read data/repeated_rotations.csv. Each cell reports the mean and standard error of six within-pair changes relative to instantaneous control. The MBSTOI rows subtract ideal_mbstoi from output_mbstoi in control_path_pair_scores.csv. The NH, N3 and S2 rows subtract ideal_haspi_gain_over_amplified_unprocessed_mean from haspi_gain_over_amplified_unprocessed_mean in haspi_control_pair_scores.csv.
