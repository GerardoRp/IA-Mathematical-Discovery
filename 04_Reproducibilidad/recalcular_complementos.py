from pathlib import Path
from collections import Counter
import csv,json
p=Path(__file__).resolve().parent
def read(name):
 with (p/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
r2=read('firstproof_ronda2.csv');r3=read('firstproof_ronda3.csv');hf=read('clasificacion_errores_firstproof.csv')
d=Counter(r['dictamen'] for r in r2);fav=[r for r in r2 if r['dictamen'] in ('Esencialmente sin fallas','Revisiones menores')]
correct=Counter(r['sistema'] for r in r3 if r['resuelto']=='True');strict=Counter(r['sistema'] for r in r3 if r['resuelto_y_citas_y_exposicion_no_negativas']=='True')
fals=Counter(r['falsedad_declarada'] for r in hf)
raw=[json.loads(x) for x in (p/'firstproof_grading_bench.jsonl').read_text(encoding='utf-8').splitlines() if x.strip()]
res={'FirstProof_R2':{'combinaciones':len(r2),'dictamenes':len(r2)-d['Sin entrega'],'favorables':len(fav),'problemas_con_favorable':len({r['problema'] for r in fav}),'distribucion':dict(d)},'FirstProof_R3':{'combinaciones':len(r3),'max_resueltos':max(correct.values()),'max_con_exposicion_atribucion':max(strict.values()),'por_sistema':dict(correct),'estricto_por_sistema':dict(strict)},'FirstProofGradingBench':{'pruebas':len(raw),'pruebas_con_anotaciones':len({r['id_prueba'] for r in hf}),'anotaciones':len(hf),'falsedad_declarada':dict(fals)}}
assert (len(fav),len(r2)-d['Sin entrega'],len({r['problema'] for r in fav}))==(17,39,7)
assert (max(correct.values()),max(strict.values()))==(9,7)
assert (len(hf),len(raw),len({r['id_prueba'] for r in hf}),fals['Sí'])==(24,16,13,3)
(p/'Complementos_X4.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
print(json.dumps(res,ensure_ascii=False,indent=2))
