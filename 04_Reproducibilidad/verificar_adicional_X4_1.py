from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal,localcontext
from math import comb,ceil
import csv,json
P=Path(__file__).resolve().parent
# Machin's identity and alternating-series rational bounds.
def atan_bounds(q,n=40):
 s=sum((F((-1)**j,(2*j+1)*q**(2*j+1)) for j in range(n)),F(0)); t=s+F((-1)**n,(2*n+1)*q**(2*n+1)); return min(s,t),max(s,t)
a,b=atan_bounds(5); c,d=atan_bounds(239); lo,hi=16*a-4*d,16*b-4*c
r=510510; N=18*r**3; K=ceil(F(N)/hi); assert K==ceil(F(N)/lo)
margin=K*lo/F(N)-1; assert margin>0
with localcontext() as ctx:
 ctx.prec=35; ml=str(Decimal(margin.numerator)/Decimal(margin.denominator))
# Finite checks of the lemmas used in the reconstructed logarithmic-window proof.
def vp(n,p):
 v=0
 while n%p==0:n//=p;v+=1
 return v
def vf(n,p):
 v=0
 while n:n//=p;v+=n
 return v
def carries(m,p):
 c=t=0
 while m:
  m,d=divmod(m,p);c=(2*d+c)//p;t+=c
 return t
primes=[p for p in range(2,321) if all(p%d for d in range(2,int(p**.5)+1))]
test=large=0
for m in range(1,301):
 for k in range(1,21):
  for p in primes:
   if p>m+k:break
   J=max(vp(m+i,p) for i in range(1,k+1));v=vf(m+k,p)-vf(m,p)-vf(k,p)
   assert v<=J
   carry=carries(m,p);assert carry==vf(2*m,p)-2*vf(m,p)
   if p>2*k:assert carry>=J;large+=1
   test+=1
# Literal source-table transcription, First Proof R3, tables 2–4.
cor=[[1,1,1,1,-1],[.33,.5,1,.5,-1],[.5,0,1,0,-.75],[1,0,1,0,-1],[1,1,1,1,-.5],[1,0,1,0,-1],[1,0,.67,.5,-.5],[0,0,1,0,-.83],[.67,0,0,0,-1],[0,0,1,-.67,-1]]
exp=[[.67,-.5,1,.5,-1],[0,0,1,.5,-1],[0,None,1,0,-1],[.67,None,0,1,.5],[-.33,-.33,-.33,-.5,-1],[1,-1,.33,-1,-.5],[0,-1,-.67,-.33,-1],[.33,None,.67,-1,0],[0,None,-1,0,-.5],[1,None,1,0,-1]]
att=[[1,1,1,1,-1],[0,0,0,0,0],[0,None,1,-.5,-1],[1,None,1,1,-.5],[-.67,0,.67,-.5,0],[0,-1,.33,-.5,-1],[0,0,.67,-.33,-1],[0,None,1,-.67,-1],[1,None,0,0,-1],[1,None,1,0,-1]]
rows=list(csv.DictReader((P/'firstproof_ronda3.csv').open(encoding='utf-8-sig')));diff=[];n=0
for row in rows:
 i=int(row['problema'])-1;j='ABCDE'.index(row['sistema'])
 for key,mat in [('correccion',cor),('exposicion',exp),('atribucion',att)]:
  v=row[key].strip();v=None if v.lower() in ('','nan','na','n/a','none','—') else float(v);expected=mat[i][j];n+=1
  if v!=expected:diff.append([i+1,row['sistema'],key,v,expected])
res={'C4':{'K':K,'margen_relativo_inferior_positivo':ml,'certificado_racional':True,'alcance':'Signo del numerador de (2.2), no prueba completa'},'C6':{'comprobaciones_valuaciones_y_acarreos':test,'casos_primos_grandes':large,'alcance':'Controles finitos de lemas de una reconstrucción escrita; no compilación Lean'},'FirstProof_R3':{'celdas_cotejadas':n,'discrepancias':diff,'fuente':'hexagon:2610.00244v1, tablas 2–4'}}
(P/'Verificaciones_adicionales_X4_1.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(res,ensure_ascii=False,indent=2))
