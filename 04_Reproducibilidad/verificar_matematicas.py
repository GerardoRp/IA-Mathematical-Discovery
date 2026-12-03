from pathlib import Path
import itertools, json, math
from collections import Counter
import mpmath as mp
p=Path(__file__).resolve().parent
S={tuple(json.loads(s)) for s in (p/'n8_size512.txt').read_text().splitlines() if s.strip()}
assert len(S)==512 and all(len(x)==8 and set(x)<=set(range(3)) for x in S)
T=Counter(tuple((-a-b)%3 for a,b in zip(x,y)) for x,y in itertools.combinations(sorted(S),2))
assert sum(T.values())==130816 and not S.intersection(T) and len(T)==6049
mp.mp.dps=120
R=mp.mpf(510510); k=mp.ceil(18*R**3/mp.pi); v=R/2; u=k/R**2
eps=mp.log(u*mp.pi/(36*v))/(mp.log(36)+4*k*mp.log(101))
assert eps>0 and mp.nstr(eps,3)=='6.24e-38'
n=0; yes=0
for N in range(1,31):
 for a in range(1,31):
  for b in range(1,31):
   if a+b<N: continue
   K=a+b-N
   z=math.factorial(N)*math.factorial(K)%(math.factorial(a)*math.factorial(b))==0
   zz=math.comb(a+b,a)%math.comb(a+b,K)==0
   assert z==zz; n+=1; yes+=z
assert n==22940
res={'C2':{'vectores':len(S),'pares':sum(T.values()),'violaciones':len(S.intersection(T)),'puntos_agregables':3**8-len(S)-len(T)},'C4':{'epsilon':mp.nstr(eps,35),'alcance':'Aritmética de la ecuación 2.2; no prueba completa'},'C6':{'ternas':n,'equivalencias':n,'divisibilidades_verdaderas':yes,'alcance':'Identidad algebraica cotejada en dominio finito; no evidencia de infinitud. Compilaciones separadas en 05_Lean.'}}
(p/'Verificaciones_matematicas.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(res,ensure_ascii=False,indent=2))
