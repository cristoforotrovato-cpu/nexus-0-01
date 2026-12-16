import math

priv = {2020:73.79, 2021:145.40, 2022:113.01, 2023:104.34, 2024:151.48, 2025:344.66}
corp = {2020:221.87, 2021:360.73, 2022:253.25, 2023:201.00, 2024:253.02, 2025:581.69}
capex = {2020:87.929, 2021:119.348, 2022:144.878, 2023:135.536, 2024:211.926, 2025:354.009}
cahn = {2023:200, 2024:600, 2025:840, 2026:1500}

out=[]
def p(s=""):
    out.append(s)
    print(s)

p("PUNTO 1a - Replica Cahn")
for y in [2023,2024,2025]:
    p(f"{y}: fabbisogno {cahn[y]} /4 = run-rate NVIDIA implicito {cahn[y]/4:.2f}")
p(f"2026: 750 x 2 = {750*2:.2f} vs dichiarato {cahn[2026]} -> scarto {750*2-cahn[2026]:.2f}")

p("")
p("PUNTO 1b - Sensibilita 2026, C=750")
margins=[0.40,0.50,0.60]
lives=[3,4,5]
Rs={}
for m in margins:
    R=750/m
    Rs[m]=R
    p(f"R margine {int(m*100)}%: 750/{m} = {R:.2f}")
p(f"Escursione R (max/min): {max(Rs.values()):.2f}/{min(Rs.values()):.2f} = {max(Rs.values())/min(Rs.values()):.2f}x")
p("A = C/(margine x vita):")
Agrid={}
for m in margins:
    for L in lives:
        A=750/(m*L)
        Agrid[(m,L)]=A
        p(f"  margine {int(m*100)}% vita {L}a: {A:.2f}")
# excursion life at 50%
vals50=[Agrid[(0.50,L)] for L in lives]
p(f"Escursione A al variare vita (margine 50%): max {max(vals50):.2f} / min {min(vals50):.2f} = {max(vals50)/min(vals50):.2f}x")
p(f"Escursione totale A griglia: max {max(Agrid.values()):.2f} / min {min(Agrid.values()):.2f} = {max(Agrid.values())/min(Agrid.values()):.2f}x")

p("")
p("PUNTO 2c - Dinamica serie")
def analyze(name, d):
    p(f"Serie: {name}")
    years=sorted(d.keys())
    for i in range(1,len(years)):
        y0,y1=years[i-1],years[i]
        var=(d[y1]/d[y0]-1)*100
        p(f"  YoY {y0}-{y1}: {var:+.2f}%")
    def cagr(y0,y1):
        n=y1-y0
        return (d[y1]/d[y0])**(1/n)-1
    for (y0,y1) in [(2020,2022),(2022,2024)]:
        c=cagr(y0,y1)
        p(f"  CAGR {y0}-{y1}: {c*100:+.2f}%")
        if c>0.001:
            td=math.log(2)/math.log(1+c)
            p(f"    tempo raddoppio: {td:.2f} anni")
        else:
            p(f"    tempo raddoppio: n/a (CAGR <=0 o ~0)")
    var25=(d[2025]/d[2024]-1)*100
    p(f"  Variazione 2024-2025: {var25:+.2f}%")

analyze("Investimenti privati AI", priv)
analyze("Investimenti corporate AI", corp)
analyze("Capex hyperscaler", capex)

p("")
p("PUNTO 2d - Moltiplicatori")
p(f"Capex 2025/2020: {capex[2025]/capex[2020]:.2f}x")
for g in [720,730,740]:
    p(f"Capex guidance {g}/2020: {g/capex[2020]:.2f}x")
p(f"Privati 2025/2020: {priv[2025]/priv[2020]:.2f}x")
p(f"Corporate 2025/2020: {corp[2025]/corp[2020]:.2f}x")

import os, tempfile
_dir = os.path.join(tempfile.gettempdir(), "cassius-annesso")
os.makedirs(_dir, exist_ok=True)
with open(os.path.join(_dir, "output.txt"), "w") as f:
    f.write("\n".join(out)+"\n")
