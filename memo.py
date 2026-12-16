"""Render the one-page metrology recommendation from the simulation tables."""
from pathlib import Path
import csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor

root = Path(__file__).resolve().parent
with (root/"results/curves.csv").open(encoding="utf8") as f:
    curves = {float(r["closure_nm"]):r for r in csv.DictReader(f)}
c = Canvas(str(root/"metrology.pdf"),pagesize=(612,792),invariant=1)
c.setTitle("Prebond Cu topography and geometric contact")
ink,teal,gray = "#152F45","#006F6B","#40586B"
def line(x,y,s,size=10.7,font="Helvetica",color=ink):
    c.setFillColor(HexColor(color))
    c.setFont(font,size)
    assert c.stringWidth(s,font,size) <= 575-x, s
    c.drawString(x,y,s)
def paragraph(y,title,s):
    line(42,y,title,12,"Helvetica-Bold",teal)
    y -= 20
    for t in simpleSplit(s,"Helvetica",11,526):
        line(42,y,t,11)
        y -= 16
    return y-16

line(42,754,"HYBRID BONDING    /    METROLOGY                                           GEOMETRIC SIMULATION",10,"Helvetica-Bold",teal)
line(42,716,"Measure the gap across the pad",25,"Helvetica-Bold")
y=paragraph(685,"Start with two dielectric-referenced height maps",
    "Use calibrated AFM to scan both mating pads and nearby dielectric before bonding. Fit each reference plane on intact dielectric, retain the rim and register the maps in the mating orientation. Sum the two local recesses pixel by pixel. The fraction of overlap pixels below or at each closure gives a predicted geometric contact curve. Preserve the maps to locate isolated gaps and continuous rings.")
y-=10
c.setFillColor(HexColor("#EAF2F4"))
c.rect(42,y-64,528,83,stroke=0,fill=1)
for i,(name,key) in enumerate([("Simulated profile",""),("Rounded bowl","bowl"),("Flat bottom","sextic"),("Mean-matched flat bottom","smooth")]):
    values = [name]+[f"{d} nm" if not key else f"{100*float(curves[d][key]):.1f}%" for d in (8,10,12)]
    for x,t in zip([52,301,393,485],values):
        line(x,y-18*i,t,10,"Helvetica-Bold" if not i else "Helvetica")
line(42,y-79,"Columns give total closure. Entries are fractions of the full 4 µm disk, expressed as percentages.",9.6,"Helvetica",gray)
y=paragraph(y-105,"First touch and area are different observables",
    "All shaped pairs have 3 nm rim and 7 nm center recess per face. At 6 nm closure an ideal ring touches with zero area. Full geometric contact occurs at 14 nm. Matching the 5 nm mean of the bowl reduces the contrast and reverses its sign across 10 nm. Record gap percentiles (10th, 50th, 90th), azimuthal spread, roughness and overlay. Check tip access at the pad boundary and repeat scans for drift.")
y=paragraph(y,"Test both sides of the crossing",
    "Pair like profiles on aligned patterned wafers. Match diameter, Cu thickness, dielectric, pattern density, center, edge, mean, roughness and surface preparation. Randomize adjacent pairs within wafer blocks. Use separate interrupted runs near 8 and 12 nm of independently measured relative approach. Reconstruct residual gaps by serial FIB-SEM through the pad. Blind the segmentation and calibrate its gap threshold. Measure electrical resistance separately.")
y=paragraph(y,"When to abandon the profile explanation",
    "The predicted differences are +7.6 and -7.6 percentage points. Independent closure errors of ±0.5 nm can reverse either sign. Require a resolved contrast after propagating mapping, closure and imaging errors. If both paired 90% confidence intervals fall inside ±3 points despite resolved predictions outside that band, reject profile shape as a useful discriminator here. Insufficient resolution leaves the test open.")
y=paragraph(y,"Interpretation limit",
    "This displacement model omits stress, plastic flow, diffusion and oxide chemistry. The coupon sections show local voids, but cannot validate a predicted pad area or establish joint strength.")
assert y>57,y
line(42,50,"Lu et al., Materials 17, 2150 (2024), Figs. 1 and 3, Table 1   /   Direct Cu coupons",9,"Helvetica",gray)
line(42,35,"Le & Choa, Micromachines 15, 1332 (2024), Fig. 3 and Table 1   /   Patterned numerical model",9,"Helvetica",gray)
c.linkURL("https://doi.org/10.3390/ma17092150",(42,47,540,60))
c.linkURL("https://doi.org/10.3390/mi15111332",(42,32,540,44))
c.save()
