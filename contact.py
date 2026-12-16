"""Offline geometric simulation. Recess is per pad, closure is for the pair."""
from pathlib import Path
from itertools import combinations
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent / "results"
D = 4.0  # micrometers
AREA = np.pi*(D/2)**2
E, C = 3., 7.  # nm
SHAPES = ("bowl","quartic","sextic","blend","smooth")
LABELS = {"bowl":"Rounded bowl","sextic":"Flat bottom","smooth":"Mean-matched flat bottom",
          "uniform":"Uniform at center","mean":"Uniform at mean"}
COL = dict(bowl="#146596",sextic="#C34E19",smooth="#007E69",uniform="#58627B",mean="#8B5A99")

def profile(u, name):
    """Normalized single-pad recess at u=(r/R)^2, uniform in area."""
    if name in ("bowl","quartic","sextic"):
        return 1-u**{"bowl":1,"quartic":2,"sextic":3}[name]
    if name in ("blend","smooth"):
        a = {"blend":0.5,"smooth":1.}[name]
        return (1-u) + a*u*(1-u)*(1-2*u)
    raise ValueError(name)

def mean_recess(name,e,c):
    avg = {"bowl":.5,"quartic":2/3,"sextic":.75,"blend":.5,"smooth":.5,
           "uniform":1.,"mean":.5}[name]
    return e+(c-e)*avg

def fraction(delta,name,e=E,c=C):
    """Invert decreasing radial gap. A zero-width touching rim has zero area."""
    assert 0 <= e <= c
    delta = np.asarray(delta,dtype=float)
    if name in ("uniform","mean") or e==c:
        return (delta>=2*mean_recess(name,e,c)).astype(float)
    t = np.clip((delta/2-e)/(c-e),0.,1.)
    if name in ("bowl","quartic","sextic"):
        n = {"bowl":1,"quartic":2,"sextic":3}[name]
        return 1-(1-t)**(1/n)
    lo,hi = np.zeros_like(t),np.ones_like(t)
    for _ in range(55):
        mid = (lo+hi)/2
        deeper = profile(mid,name)>t
        lo,hi = np.where(deeper,mid,lo),np.where(deeper,hi,mid)
    return np.where(t<=0,0.,np.where(t>=1,1.,1-(lo+hi)/2))

def threshold(f,name,e,c):
    if name in ("uniform","mean"):
        return 2*mean_recess(name,e,c)
    return 2*(e+(c-e)*profile(1-f,name))

def write(name,header,rows):
    with (OUT/name).open("w",encoding="utf8",newline="") as stream:
        writer = csv.writer(stream,lineterminator="\n")
        writer.writerow(header.split())
        for row in rows:
            writer.writerow([f"{x:.10g}" if isinstance(x,(float,np.floating)) else x for x in row])

def validate():
    # Independent midpoint quadrature on equal-area annuli.
    r = D/2*np.sqrt((np.arange(100000)+.5)/100000)
    for s in SHAPES:
        z = E+(C-E)*profile((r/(D/2))**2,s)
        assert np.all(np.diff(z)<=0) and abs(z.mean()-mean_recess(s,E,C))<1e-8
        for d in np.linspace(5,15,51):
            assert abs(fraction(d,s)-np.mean(2*z<=d)) < 1.1e-5
        assert fraction(2*E,s)==0 and fraction(2*C,s)==1
        assert np.allclose(fraction([9.99,10],s,5,5),[0,1])
    assert np.isclose(fraction(10,"bowl"),.5)
    assert np.isclose(fraction(10,"sextic"),1-.5**(1/3))
    assert np.allclose(fraction([13.99,14],"uniform"),[0,1])
    assert np.allclose(fraction([9.99,10],"mean"),[0,1])
    assert np.isclose(fraction(8,"smooth")+fraction(12,"smooth"),1)

def tables():
    names = SHAPES+("uniform","mean")
    delta = np.arange(0,1601)/100
    values = {s:fraction(delta,s) for s in names}
    write("curves.csv","closure_nm "+" ".join(names),zip(delta,*values.values()))
    rows = []
    for e,c in combinations(range(3,8),2):
        for s in names:
            d = np.linspace(2*e,2*c,10001)
            f = fraction(d,s,e,c)
            assert np.all(np.diff(f)>=-1e-12)
            test = fraction(np.array([8,10,12]),s,e,c)
            rows.append([s,e,c,mean_recess(s,e,c),*[threshold(x,s,e,c) for x in (0,.1,.5,.9,1)],
                         *test,100*np.max(abs(f-fraction(d,"bowl",e,c)))])
    write("sweep.csv","profile edge_nm center_nm mean_nm first_nm d10_nm d50_nm d90_nm full_nm "
          "fraction_8nm fraction_10nm fraction_12nm max_abs_vs_bowl_pp_grid",rows)
    for s in names:
        print(s,"mean nm, onset nm, d50 nm, fractions at 8/10/12 nm, area at 10 nm in um^2",
              mean_recess(s,E,C),threshold(0,s,E,C),threshold(.5,s,E,C),
              fraction([8,10,12],s).round(5),round(AREA*fraction(10,s),4))
    sensitivity = []
    for closure in (8,10,12):
        for uncertainty in (0.,.25,.5,1.):
            lo,hi = closure-uncertainty,closure+uncertainty
            lower = fraction(lo,"smooth")-fraction(hi,"bowl")
            upper = fraction(hi,"smooth")-fraction(lo,"bowl")
            sensitivity.append((closure,uncertainty,100*lower,100*upper))
    write("sensitivity.csv","closure_nm independent_halfwidth_nm min_difference_pp max_difference_pp",sensitivity)
    return delta,values

def figure(d,v):
    navy = "#132E46"
    plt.rcParams.update({"text.color":navy,"axes.labelcolor":navy,"axes.edgecolor":"#A5B5C3",
                         "axes.spines.top":False,"axes.spines.right":False,"font.size":10})
    fig,axes = plt.subplots(2,2,figsize=(11.2,7.15),width_ratios=[1,1.75])
    fig.subplots_adjust(left=.083,right=.968,top=.785,bottom=.155,hspace=.54,wspace=.26)
    fig.text(.035,.938,"Equal center recess can conceal different contact areas",weight="bold",size=19)
    fig.text(.036,.885,"GEOMETRIC SIMULATION    /    Aligned 4 µm pads    /    7 nm center and 3 nm edge per shaped pad",size=11)
    for i,(a,b) in enumerate(axes):
        other = ["sextic","smooth"][i]
        u = np.linspace(0,1,501)
        for s in ["bowl",other]:
            a.plot(np.sqrt(u),E+(C-E)*profile(u,s),lw=2.6,c=COL[s],label=LABELS[s])
            b.plot(d,100*v[s],lw=2.6,c=COL[s])
        for s,ls in [("uniform","--"),("mean",":")]:
            x = threshold(0,s,E,C)
            b.plot([4,x,x,16],[0,0,100,100],ls=ls,c=COL[s],lw=1.6)
        a.set(xlim=(0,1),ylim=(7.25,2.75),xlabel="Radius / pad radius",ylabel="Recess (nm)")
        a.set_title(["A   Same center and edge","C   Same center, edge and mean"][i],loc="left",weight="bold",pad=9)
        a.legend(frameon=False,loc="upper left",fontsize=9)
        b.set(xlim=(4,16),ylim=(-5,105),xlabel="Total closure of the pair (nm)",ylabel="Contact area (%)")
        b.set_title(["B   At 10 nm, 50.0% versus 20.6%","D   At 8 nm, 25.0% versus 32.6%"][i],loc="left",weight="bold",pad=9)
        for ax in [a,b]:
            ax.grid(axis="y",color="#E3EAEE")
            ax.set_axisbelow(True)
        for x in ([10] if i==0 else [8,12]):
            for s in ["bowl",other]:
                b.scatter(x,100*fraction(x,s),s=45,c=COL[s],edgecolors="white",zorder=6)
    fig.text(.04,.065,"Uniform controls",weight="bold")
    fig.text(.204,.065,"Dotted purple = 5 nm (bowl mean)",color=COL["mean"])
    fig.text(.546,.065,"Dashed gray = 7 nm per pad (center)",color=COL["uniform"])
    fig.text(.04,.022,"All shaped pairs first touch at the rim at 6 nm. The mean-matched curves cross at 10 nm. Bond strength is outside this model.",fontsize=9.6)
    fig.savefig(OUT/"contact.png",dpi=165)
    plt.close(fig)

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    validate()
    figure(*tables())
