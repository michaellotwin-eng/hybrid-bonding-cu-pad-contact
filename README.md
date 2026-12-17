# Copper pad topography and geometric contact in hybrid bonding

**[Read the full paper (PDF)](paper.pdf)**

## Introduction

Hybrid bonding joins dielectric surfaces and embedded copper pads. Polishing can leave copper recessed below the dielectric, so the dielectric faces meet first. Two height readings describe the depth of a depression but give little information about how much area lies near its bottom. This calculation tests the information lost when a pad is described only by its center and rim.

## Methodology

Published work on bonded coupons [1] motivates measuring voids, while a patterned-pad study [2] provides a 4 µm diameter and a 3–7 nm dishing scale. The simulation uses aligned, identical circular faces. With radius R and radial position r, the coordinate u = (r/R)² gives equal weight to equal areas. Each pad has recess h = 3 + 4q(u) nm. The initial pair gap is twice h.

The quartic uses 1 − u². The bowl uses q = 1 − u, the flatter sextic uses 1 − u³ and the smooth profile uses 1 − 3u² + 2u³. For a given total approach, the geometric contact fraction equals the share of the disk with an initial gap no larger than that approach. Numerical inversion was checked against 100,000 equal-area rings. The smooth profile and bowl both average 5 nm recess per face.

## Results

All three profiles begin touching at the rim at 6 nm and reach full closure at 14 nm. At 10 nm the bowl closes 6.28 µm² and the sextic closes 2.59 µm². The sextic also averages 1 nm more recess per face. Matching the mean reduces the maximum contrast over the closure range from 38.49 to 9.62 percentage points. At 8 and 12 nm the smooth profile leads and then trails the bowl by 7.6 points.

*Predicted contact as a percentage of the pad area*

| Pair closure | Bowl | Sextic | Smooth |
|---|---|---|---|
| 8 nm | 25.0 | 9.1 | 32.6 |
| 10 nm | 50.0 | 20.6 | 50.0 |
| 12 nm | 75.0 | 37.0 | 67.4 |

## Discussion

The area under the unclosed-fraction curve equals the mean initial gap. Equal means therefore require any gain over a finite interval to be offset elsewhere. Resolving that reversal requires precise displacement measurements. Independent ±0.5 nm offsets at 8 nm allow the contrast to range from −3.56 to +18.47 points. The model omits deformation, oxide chemistry and diffusion, so it cannot establish electrical continuity.

## Conclusion

Prebond measurements should preserve the distribution of local gaps after registering both faces. The median gap predicts half-area closure, while the full distribution describes how contact evolves. Interrupted bonding tests at two approaches would test whether the predicted reversal survives mechanical deformation.

## References

1. Lu et al. Materials 17 (2024), 2150, Figs. 1 and 3. doi:10.3390/ma17092150.
2. Le and Choa. Micromachines 15 (2024), 1332, Fig. 3 and Table 1. doi:10.3390/mi15111332.

## Supporting analysis

[Metrology memo](metrology.pdf) · [Simulation](contact.py) · [Contact curves](results/curves.csv) · [Parameter sweep](results/sweep.csv) · [Closure sensitivity](results/sensitivity.csv)

<details>
<summary>Detailed measurements, assumptions and source notes</summary>

![Geometric simulation of copper profiles and contact area versus closure. The mean-matched curves cross at 10 nm.](results/contact.png)

### Experimental evidence for copper contact

**Direct Cu–Cu coupons.** [Lu et al. (2024)](https://doi.org/10.3390/ma17092150), Figs. 1 and 3 and Table 1, examined 1 cm square coupons with a wet-etched Cu surface facing a flat Cu film. Figure 1 shows local depressions and protrusions. Figure 3 shows bonded segments adjacent to voids. After 0.5 h at 250 °C, the reported bonded fractions were 31.24%, 61.14% and 93.06% for 0.8, 2.0 and 2.7 µm films, respectively. This observable is a projected bonded **length** fraction along a 5 µm cross-section. The separate void fraction uses a cross-sectional window. The coexistence of contact and open regions motivates a spatial gap model. Neither metric calibrates the plan-view area of a patterned pad.

**Patterned Cu/dielectric model.** [Le and Choa (2024)](https://doi.org/10.3390/mi15111332), Fig. 3 and Table 1, used plane-strain finite elements. Type B had two 4 µm pads, 2 µm Cu thickness and 1 µm misalignment. The design range for dishing was 3–7 nm. Their model simplified the broad profile to a plane and treated the Cu/barrier corner defect separately. The present calculation takes the diameter and nanometer scale from that study. It assumes zero offset, omits localized corrosion and imposes analytic curvature. Neither paper supplies measured parameters for the synthetic profiles below.

### Geometric model

Each comparison uses two identical opposing profiles. Recess is positive below the neighboring dielectric. The initial dielectric planes coincide. Let $R=2$ µm, $u=(r/R)^2$, and $h(u)=e+(c-e)q(u)$, with edge recess $e$ and center recess $c$ **per pad**. The initial Cu gap is $g=2h$. Total closure $\delta$ is the sum of both surfaces' prescribed approaches relative to the dielectric. The fraction of the disk whose initial gap has been closed is

$$F(\delta)=\frac{1}{\pi R^2}\int_0^R 2\pi r\,\mathbf{1}[g(r)\leq\delta]\,dr
=\int_0^1\mathbf{1}[2h(u)\leq\delta]\,du.$$

The area coordinate gives equal weight to equal annuli by area. The calculation counts a location once its gap reaches zero. It does not redistribute pressure or material after contact. No temperature conversion is used. Constrained Cu motion, plasticity, creep, surface chemistry and diffusion would require additional evidence. Neither electrical continuity nor bond strength follows from this contact fraction.

| Profile in the code | Normalized recess $q(u)$ | Mean recess at 3/7 nm | Closure for 50% area |
|---|---|---:|---:|
| bowl | $1-u$ | 5.00 nm | 10.0 nm |
| quartic | $1-u^2$ | 5.67 nm | 12.0 nm |
| sextic | $1-u^3$ | 6.00 nm | 13.0 nm |
| blend | Half bowl and half smooth | 5.00 nm | 10.0 nm |
| smooth | $1-3u^2+2u^3$ | 5.00 nm | 10.0 nm |

The exponents span smooth parabolic to progressively flatter monotone bottoms without introducing peaks. The smooth profile flattens the center and compensates nearer the rim. Its normalized mean is exactly one half because $q(1-u)=1-q(u)$. All shaped profiles share the two endpoint heights. A uniform profile cannot match two unequal endpoints, so the two uniform controls fix either the center (7 nm) or the bowl mean (5 nm) everywhere. Each jumps directly from zero to full area at twice that value. A control at the sextic mean would jump at 12 nm.

### Contact area at matched mean recess

For the main example, all shaped profiles first touch along the rim at **6 nm** with zero area and reach full geometric contact at **14 nm**. At 10 nm, the bowl covers 6.28 µm² and the sextic covers 2.59 µm² of a 12.57 µm² disk. The 29.4 percentage point difference includes a 1 nm difference in mean recess per face.

| Total closure | Bowl | Sextic | Smooth, mean matched | Smooth minus bowl |
|---:|---:|---:|---:|---:|
| 8 nm | 25.0% | 9.1% | 32.6% | +7.6 points |
| 10 nm | 50.0% | 20.6% | 50.0% | 0.0 points |
| 12 nm | 75.0% | 37.0% | 67.4% | −7.6 points |

**There is no universally superior profile at equal mean.** The integral of unclosed fraction over nonnegative closure equals the mean initial gap. For equal means, gains in one closure interval must be offset elsewhere whenever the area curves differ over a finite interval. The crossing at 10 nm is specific to the selected symmetric examples.

The sweep covers all ten distinct edge/center pairs with integer endpoints from 3 to 7 nm, five shaped profiles and two uniform controls. These are illustrative choices within the published dishing scale. The shape families are uncalibrated. Across the full partial-contact interval the maximum bowl–sextic difference is 38.49 points. It falls to 9.62 points for the smooth mean-matched case. Normalization by the gap span makes these maxima independent of the endpoints. The physical closure window shrinks as center and edge converge. A perfectly uniform pair is a separate limiting case.

### Metrology and an experimental test

**Record both prebond surface maps relative to the dielectric.** Register the maps using measured alignment, sum local recesses, and retain both the gap map and its area-weighted percentiles. The full gap distribution predicts the geometric curve. Spatial information identifies whether voids are isolated or form rings. A center height misses both effects.

Compare matched like-to-like bowl and smooth pairs in randomized patterned wafer blocks. Use separate interrupted specimens around 8 and 12 nm, with approach measured independently of the observed contact area. Check actual prebond maps, Cu thickness, roughness, overlay, dielectric, density and preparation. Reconstruct residual gaps across the pad with calibrated serial sections. A single center cut cannot establish areal coverage. Apply the imaging detection threshold to predictions too and account for any unloading or cooling before imaging.

With independent closure offsets bounded by ±0.25 nm per pair, the simulated 8 nm contrast spans +2.09 to +13.09 points. At ±0.5 nm it spans −3.56 to +18.47 points. These are deterministic worst cases, not estimated instrument errors. If measurement uncertainty obscures the expected difference, the test is inconclusive. If resolved predictions exceed a predeclared ±3 point practical margin but both measured paired 90% confidence intervals lie inside it, abandon profile shape as a useful discriminator for those conditions. Size the number of independent blocks from pilot variance. Report electrical resistance separately.

</details>

## Reproduction

Use Python 3.12 in a clean environment.

~~~sh
python -m pip install -r requirements.txt
python contact.py
python memo.py
~~~

The simulation runs offline. It compares inversion against 100,000 equal-area annuli at 51 displacements, checks monotonicity, endpoints, mean matching and the flat limit, and regenerates the figure and three CSVs. The second script regenerates the one-page memo.

- **curves.csv** contains area fractions from 0 to 1 at 0.01 nm intervals.
- **sweep.csv** reports per-pad recesses, pair closure thresholds and area fractions at fixed displacements. Maximum absolute differences are in percentage points on a 10,001-point closure grid. For a step at the upper endpoint the sampled maximum approaches 100 points.
- **sensitivity.csv** bounds smooth minus bowl in percentage points by independently shifting the two closures in opposite directions.

The [MIT license](LICENSE) covers the original project materials. Source images remain with the cited publications.
