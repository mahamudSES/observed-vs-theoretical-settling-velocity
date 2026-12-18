# Observed vs Theoretical Settling Velocity
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/mahamudSES/observed-vs-theoretical-settling-velocity/blob/main/observed_vs_theoretical.ipynb)
A reproducible educational workflow for comparing observed velocities against Stokes-law calculations using Python.

**All observations and treatment densities are synthetic. No original research measurements are included.** Treatment labels are illustrative; the generator imposes no treatment or water effect.

## Quick start

```bash
python -m pip install -r requirements.txt
jupyter notebook observed_vs_theoretical.ipynb
```

Run all cells from the repository root. Alternatively, open the notebook in Google Colab and run all cells; the first code cell creates the demo CSV if absent. No Google Drive mount is required.

## Input data

| Column | Meaning |
|---|---|
| WATERSHED | FRESHWATER or SEAWATER |
| Treatment | CONTROL, PET1, PVC1 or PVC2 |
| Size range | 297–595 µm, 595–1190 µm, or >1190 µm |
| Feret (µm) | Illustrative diameter |
| Velocity (µm/s) | Synthetic observed velocity |

480 observations: 2 waters × 4 treatments × 3 size classes × 20 observations. Regenerate with `python generate_dummy_data.py` (overwrites demo CSV). For your own data, change the input path and treatment densities in the setup cell. Update category lists in plotting cells if needed.

## Method


**Stokes' Law:**

$$v_s = \frac{gd^2(\rho_p-\rho_f)}{18\mu}$$

The calculated settling velocity is expressed in m/s using SI units. Multiply by 86400 for m/day. Observed µm/s values are multiplied by 0.0864.

**Absolute percentage deviation:**

$$\text{Absolute percentage deviation (}\char37\text{)}=\frac{|v_{\mathrm{cal}}-v_{\mathrm{obs}}|}{v_{\mathrm{obs}}}\times100$$

**Individual ratio:**

$$R_i=\frac{v_{\mathrm{cal},i}}{v_{\mathrm{obs},i}}$$

The D50 ratio is calculated at median diameter and divided by median observed velocity; it is not the mean individual ratio. A ratio >1 indicates overestimation; <1 indicates underestimation.


## Example outputs

![Feret diameter vs settling velocity](outputs/feret_stokes.png)

*Figure 1. Relationship between Feret diameter and settling velocity in (A) freshwater and (B) seawater. Points represent synthetic observations, solid lines represent fitted linear trends, and dashed lines represent Stokes' law predictions. Both axes are logarithmically scaled.*

![Observed versus calculated](outputs/exp_vs_theo_by_size_range.png)

*Figure 2. Comparison of synthetic observed and Stokes-predicted settling velocities across particle size classes and treatments in freshwater and seawater. The dashed line represents the 1:1 relationship.*

![Mean individual ratio](outputs/Normal_OF_Heatmap.png)

*Figure 3. Heatmap of mean individual velocity ratios (calculated/observed) across particle size classes and treatments in freshwater and seawater.*

![Median-based ratio](outputs/D50_OF_Heatmap.png)

*Figure 4. Heatmap of median-based velocity ratios, calculated using the Stokes-predicted velocity at the median Feret diameter (D50) divided by the median synthetic observed velocity.*

Three Excel summary tables and four graphical outputs are exported to `outputs/`. The Feret diameter-based visualization and both heatmaps are available in PNG and SVG formats.

## Scientific limitations

Stokes law assumes creeping flow and an isolated rigid sphere. Feret diameter is only a proxy; aggregate shape, effective density and drag may differ. These sizes may violate the low-Reynolds-number assumption. This notebook is a visualization and comparison example, not validation of Stokes law or evidence of terminal settling conditions. Synthetic values must not be interpreted as experimental findings.

## Reuse

Replace the synthetic CSV and illustrative densities with your own documented inputs. Check units, model applicability and assumptions before interpreting results. No license has been selected yet; the repository owner should choose one before inviting reuse.
