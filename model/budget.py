"""Thermal overlay sensitivity examples. Python >=3.9, standard library only.
All numerical examples are illustrative, not machine configuration data.
Radial mesh is in m, temperature in K, radial displacements returned in nm.
"""
import argparse
import math

R, E, nu, alpha, t = .150, 130e9, .28, 2.6e-6, 775e-6
CA = 2330 * t * 700
# Per-axis deterministic allowances in nm, already layer differences.
BASE = dict(reticle=.09, RT=.03, air=.06, bulk=.10, ring=.10,
            scan=.06, water=.07, dynamics=.04, lens_ref=.05)
assert math.isclose(sum(BASE.values()), .60)


def free(r, a, b, T=.001):
    """Plane stress, load T on a <= r <= b, traction-free rim."""
    if not r:
        return 0.
    I = max(0., min(r, b)**2-a*a)*T/2
    IR = (b*b-a*a)*T/2
    return 1e9*alpha*((1+nu)*I/r+(1-nu)*r*IR/R**2)


def solve(n, a, b, length=math.inf, T=.001):
    """Linear radial elements, bonded to a fixed tangential spring bed.
    Natural boundary at R, u(0)=0, two-point quadrature. Elements split at
    material load boundaries. Constant common factor 2*pi omitted.
    """
    x = sorted(set([R*i/n for i in range(n)]+[a,b,R]))
    x = [v for j,v in enumerate(x) if j == 0 or v-x[j-1] > 1e-12]
    n = len(x)-1
    diag, off, rhs = ([0.]*(n+1) for _ in range(3))
    D = E*t/(1-nu*nu)
    K = D/length**2
    for i in range(n):
        h=x[i+1]-x[i]
        for g in [-1/math.sqrt(3),1/math.sqrt(3)]:
            shape = [(1-g)/2,(1+g)/2]
            d = [-1/h,1/h]
            r = x[i]+h*shape[1]
            w = h*r/2
            hoop = [v/r for v in shape]
            for j in (0,1):
                if a <= r <= b:
                    rhs[i+j] += w*D*(1+nu)*alpha*T*(d[j]+hoop[j])
                for k in range(j,2):
                    val = D*(d[j]*d[k]+hoop[j]*hoop[k]+nu*(hoop[j]*d[k]+d[j]*hoop[k]))
                    (diag if j == k else off)[i+j] += w*(val+K*shape[j]*shape[k])
    for i in range(2,n+1):
        factor=off[i-1]/diag[i-1]
        diag[i]-=factor*off[i-1]
        rhs[i]-=factor*rhs[i-1]
    u=[0.]*(n+2)
    for i in range(n,0,-1):
        u[i]=(rhs[i]-off[i]*u[i+1])/diag[i]
    return x,[v*1e9 for v in u[:-1]]


def remove_scale(x,u,limit=R):
    """Best area-weighted radial scale fit within limit. Uniform areal sampling."""
    p=[(r,y) for r,y in zip(x,u) if r <= limit+1e-12]
    def integrate(fn):
        z=[fn(r,y) for r,y in p]
        return sum((v+w)*(s-r)/2 for v,w,(r,_),(s,_) in zip(z,z[1:],p,p[1:]))
    slope=integrate(lambda r,y:r*r*y)/integrate(lambda r,y:r**3)
    residual=[y-slope*r for r,y in p]
    peak=max(map(abs,residual))
    rms=math.sqrt(integrate(lambda r,y:(y-slope*r)**2*r)/integrate(lambda r,y:r))
    return slope,residual,peak,rms


def verify():
    x,u=solve(75,0.,R)
    assert abs(u[-1]-.390)<1e-9 and remove_scale(x,u)[2]<1e-9
    for a,b in [(0,.01),(.14,R)]:
        x,u=solve(600,a,b)
        diff=max(abs(y-free(r,a,b)) for r,y in zip(x,u))
        assert diff<1e-5, diff
    def case(n):
        x,u=solve(n,.14,R,.030)
        return remove_scale(x,u)[2]
    vals=[case(n) for n in (150,600,2400)]
    assert abs(vals[-2]/vals[-1]-1)<.0001
    print("Checks OK. 30 mm bed, 10 mm edge, peak nm/mK (150,600,2400):",
          ' '.join(f'{v:.8f}' for v in vals))


def run(total=.60, bulk_gain=.05, gap_mm=1., span_mm=1.):
    B={k:v*total/.6 for k,v in BASE.items()}
    print("Axis budget [nm]", {k:round(v,6) for k,v in B.items()})
    mask=.55e-6*.0165*1e6
    si=alpha*R*1e6
    def grad(dn,n,h,w,mag=1):
        return 1e6*abs(dn)*h*h/(2*n*w)*mag
    water=grad(-1e-4,1.43662,gap_mm/1000,span_mm/1000)
    air=grad(-1.1e-6,1.,.010,.005,.25)
    for label,s in [('reticle',mask),('bulk',si*bulk_gain),('water',water),('air',air)]:
        print(f"{label}: {s:.7f} nm/mK, allowance {B[label]/s:.4f} mK")
    print("RT allowable mask-side displacement [nm]",B['RT']*4)
    headroom = B['reticle']/mask-6
    if headroom > 0:
        print("RS speed fraction after fixed 3 + 3 mK:",headroom/(.7*500))
    else:
        print("RS: no margin after fixed 6 mK; reallocate before setting speed.")
    x,u=solve(2400,.14,R)
    fit,_,peak,_=remove_scale(x,u)
    same=max(abs(v-(1-bulk_gain)*fit*r) for v,r in zip(u,x))
    print("10 mm ring with same scale residual as bulk [nm/mK, mK]:",
          round(same,7),round(B['ring']/same,4))
    print("Equal-budget crossover (ideal ring scale; common scale residual):",
          round(peak/si,6),round(peak/(si-fit*R),6))
    print("Water loop | L/min, W, rise mK, change from 2% flow (linear) mK")
    for q,p in [(1,.15),(2,2)]:
        rise=1000*p/(q/60*4180)
        print(q,p,round(rise,5),round(.02*rise,5))
    print("Ca J/m2/K, pulse [mK] for 1 mJ/cm2 absorbed, tau [s] for 1000 W/m2/K:",
          CA,1e4/CA,CA/1000)
    print("IH wafer pickup, H=5000, 40 ms, 2 mK:",2*(1-math.exp(-5000*.04/CA)),"mK")
    print("1 nL/cm2 evaporation, all heat drawn from Si [mK]:",1e3*2.44e6*1e-9/(1e-4*CA))
    print("ring10, plate area m2 / W at 3 mK and H=1000:",
          math.pi*(R**2-.14**2),3*math.pi*(R**2-.14**2))
    print("Axial / lateral stiffness ratio:",16/3*(1500/110)**2)
    print("load, foundation length [mm], fit radius [mm], raw peak, residual peak, "
          "residual rms [nm/mK], T_limit [mK]")
    for a,b,label in [(.145,R,'edge5'),(.14,R,'edge10'),(.13,R,'edge20'),
                      (0,.01,'center10'),(0,math.sqrt(R**2-.14**2),'equalAreaCenter')]:
        for L in ([math.inf,.1,.03] if label=='edge10' else [math.inf]):
            x,u=solve(2400,a,b,L)
            for radius in ([R,.147] if label=='edge10' else [R]):
                _,_,peak,rms=remove_scale(x,u,radius)
                raw=max(abs(v) for r,v in zip(x,u) if r<=radius+1e-12)
                print(f"{label:16} {L*1000:5.0f} {radius*1000:.0f} {raw:.6f} "
                      f"{peak:.6f} {rms:.6f} {B['ring']/peak:.3f}")


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--total',type=float,default=.60,help='per axis, nm')
    parser.add_argument('--bulk-gain',type=float,default=.05,help='fraction uncorrected')
    parser.add_argument('--gap-mm',type=float,default=1.)
    parser.add_argument('--span-mm',type=float,default=1.)
    parser.add_argument('--check-only',action='store_true')
    p=parser.parse_args()
    if not all(math.isfinite(v) and v>0 for v in (p.total,p.bulk_gain,p.gap_mm,p.span_mm)):
        parser.error('all inputs must be positive finite numbers')
    verify()
    if not p.check_only:
        run(p.total,p.bulk_gain,p.gap_mm,p.span_mm)
