# セット08 の検算
from fractions import Fraction as F
from itertools import product, combinations
import sympy as sp, numpy as np, math

# ---- s08-q1
x=sp.symbols('x')
I1=sp.integrate((1+x)/(1+x**2),(x,0,1)); print("q1(1):",sp.simplify(I1))
for n in [10,100,10000]:
    print("   n=%d"%n, sum((n+k)/(n*n+k*k) for k in range(1,n+1)))
I2=sp.integrate(sp.log(1+x**2),(x,0,1)); print("q1(2) log-limit:",sp.simplify(I2)," value:",sp.simplify(sp.exp(I2)), float(sp.exp(I2)))
for n in [10,1000,100000]:
    k=np.arange(1,n+1); print("   n=%d"%n, math.exp(np.sum(np.log(1+k*k/n/n))/n))

# ---- s08-q2
print("q2: sin(0.1)=%.12f lower=%.12f upper=%.12f"%(math.sin(0.1),0.1-0.1**3/6,0.1-0.1**3/6+0.1**5/120))
xs=np.linspace(0.02,20,200001)  # 0 付近は浮動小数の精度不足なので除く
assert np.all(xs-xs**3/6<np.sin(xs)) and np.all(np.sin(xs)<xs-xs**3/6+xs**5/120)
print("  inequalities hold on (0,20]")

# ---- s08-q3
w=(1+sp.I)/2; z=[sp.Integer(0)]
for i in range(60): z.append(sp.expand(w*z[-1]+1))
alpha=1+sp.I
print("q3: z_60 approx",complex(z[-1]))
Lsum=sum(abs(complex(z[i+1]-z[i])) for i in range(59)); print("  length sum (59 terms):",Lsum," 2+sqrt2=",2+math.sqrt(2))
def tri(a,b,c):
    a,b,c=complex(a),complex(b),complex(c); return abs(((b-a).conjugate()*(c-a)).imag)/2
Asum=sum(tri(alpha,z[i],z[i+1]) for i in range(59)); print("  triangle area sum:",Asum)

# ---- s08-q4: N(n)
def N(n): return sum(1 for y in range(n//5+1) if (n-5*y)%3==0)
zero=[n for n in range(0,200) if N(n)==0]; print("q4: N=0 :",zero)
three=[n for n in range(0,400) if N(n)==3]; print("  N=3 max:",max(three)," all:",three)
for n in range(0,500):
    r=n%15; assert N(n)==n//15+(0 if r in (1,2,4,7) else 1)
print("  formula N(n)=floor(n/15)+[n mod 15 not in {1,2,4,7}] ok")

# ---- s08-q5: 等面四面体
a,b,c=sp.symbols('a b c',positive=True)
u1,u2,u3,v1,v2,v3,w1,w2,w3=sp.symbols('u1 u2 u3 v1 v2 v3 w1 w2 w3')
X=(b**2+c**2-a**2)/2; Y=(c**2+a**2-b**2)/2; Z=(a**2+b**2-c**2)/2
# D 原点, u=DA(|u|=c), v=DB(|v|=b), w=DC(|w|=a), AB=a, BC=c, CA=b
uu=c**2; vv=b**2; ww=a**2
uv=(uu+vv-a**2)/2; vw=(vv+ww-c**2)/2; wu=(ww+uu-b**2)/2
G=sp.Matrix([[uu,uv,wu],[uv,vv,vw],[wu,vw,ww]])
print("q5 Gram det:",sp.factor(sp.simplify(G.det())), " vs 4XYZ diff:",sp.simplify(G.det()-4*X*Y*Z*0- (X*Y*Z)*4))
# e1=(v+w-u)/2 etc. の内積
def dot(p,q):
    # p,q: 係数ベクトル (u,v,w)
    M=G; return sp.simplify((sp.Matrix(p).T*M*sp.Matrix(q))[0])
e1=(-sp.Rational(1,2),sp.Rational(1,2),sp.Rational(1,2)); e2=(sp.Rational(1,2),-sp.Rational(1,2),sp.Rational(1,2)); e3=(sp.Rational(1,2),sp.Rational(1,2),-sp.Rational(1,2))
print("  e1.e2,e2.e3,e3.e1:",dot(e1,e2),dot(e2,e3),dot(e3,e1))
print("  |e1|^2,|e2|^2,|e3|^2:",sp.factor(dot(e1,e1)),sp.factor(dot(e2,e2)),sp.factor(dot(e3,e3)))
# 具体例: a^2=5,b^2=10,c^2=13 -> p^2..,
for (A2,B2,C2) in [(5,10,13),(13,20,25),(4,5,7)]:
    p2=(B2+C2-A2)/2; q2=(C2+A2-B2)/2; r2=(A2+B2-C2)/2
    print("  a^2,b^2,c^2=",(A2,B2,C2)," box^2:",p2,q2,r2," V=",math.sqrt(p2*q2*r2)/3 if min(p2,q2,r2)>0 else None)
# 数値: ランダムな a,b,c で四面体が作れるか（Gram 正定値）と鋭角条件が一致
rng=np.random.default_rng(1); bad=0
for _ in range(20000):
    A_,B_,C_=rng.uniform(0.2,2,3)
    Gn=np.array(G.subs({a:A_,b:B_,c:C_}).evalf(),dtype=float)
    pd=np.all(np.linalg.eigvalsh(Gn)>1e-12)
    acute=(A_**2+B_**2>C_**2) and (B_**2+C_**2>A_**2) and (C_**2+A_**2>B_**2)
    if pd!=acute: bad+=1
print("  existence<=>acute mismatches:",bad)
# 体積式: sqrt(det G)/6 vs sqrt(XYZ)/3 ... 例で確認
A_,B_,C_=math.sqrt(5),math.sqrt(10),math.sqrt(13)
Gn=np.array(G.subs({a:A_,b:B_,c:C_}).evalf(),dtype=float); print("  V via Gram:",math.sqrt(np.linalg.det(Gn))/6)
print("  V formula sqrt((b2+c2-a2)(c2+a2-b2)(a2+b2-c2)/72):",math.sqrt((10+13-5)*(13+5-10)*(5+10-13)/72))

# ---- s08-q6: 10 個中 赤 4, 2 個同時に取り色を変える
Nb=10
dist={4:F(1)}
for n in range(1,13):
    nd={}
    for r,p in dist.items():
        tot=F(math.comb(Nb,2))
        for (dr,ways) in [(+2,math.comb(Nb-r,2)),(0,r*(Nb-r)),(-2,math.comb(r,2))]:
            if ways: nd[r+dr]=nd.get(r+dr,0)+p*F(ways)/tot
    dist=nd
    E=sum(r*p for r,p in dist.items())
    assert E==5-F(3,5)**n,(n,E)
print("q6 ok: E_n=5-(3/5)^n for n=1..12")
