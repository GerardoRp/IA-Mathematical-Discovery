#!/usr/bin/env python3


from pathlib import Path
import csv,json,collections
p=Path(__file__).resolve().parent
read=lambda name:list(csv.DictReader((p/name).open(encoding='utf-8-sig',newline='')))
base=read('Codificacion_base_X3.csv'); data=read('Codificacion_X4.csv'); desc=read('Descriptivas_X4.csv'); changes=read('Cambios_X4.csv')
cs=['C1','C2','C3','C4','C6']; ext=cs+['C7']; allcases=set(ext+['C5'])
key=lambda r:(r['caso'],r['dimension'],r['elemento'])
assert len(base)==len(data)==168 and len({key(r) for r in data})==168 and {r['caso'] for r in data}==allcases
assert all(n==24 for n in collections.Counter(r['caso'] for r in data).values())
assert len(desc)==126 and len({(r['caso'],r['variable']) for r in desc})==126
assert all(r['estado_validacion']=='VAL-PEND' and r['responsable_revision']=='ninguno' for r in data+desc)
assert [key(r) for r in base]==[key(r) for r in data]
assert sum(a['categoria']!=b['categoria'] for a,b in zip(base,data))==8
assert len(changes)==10
index={key(r):r for r in data}; old_index={key(r):r for r in base}
def calc(cases,index=index,alt_c7=False,allow_n2=False,partial=True,skip_invited=False,n1_override=None,relax_formal=False):
    states={}
    for c in cases:
        n=index[c,'D1','novedad']['categoria']; n=(n1_override or {}).get(c,n)
        if c=='C7' and alt_c7:n='N0'
        v=set(index[c,'D2','tipos de comprobación']['categoria'].split('; '))
        correspondence=next(r['valor'] for r in desc if r['caso']==c and r['variable']=='correspondencia del enunciado formal con el informal')
        e='V-EXT' in v or (partial and 'V-EXT (parcial)' in v)
        if skip_invited and c=='C4':e=False 
        f='V-FOR' in v and (relax_formal or correspondence.lower().startswith('comprobada externamente'))
        states[c]='Cumple' if (n=='N1' or allow_n2 and n=='N2') and (e or f) else ('Incumplimiento comprobado' if n=='N0' or index[c,'D2','estado']['categoria']=='RETIRADO' else 'Información insuficiente')
    return states
ok=lambda s:[c for c,v in s.items() if v=='Cumple']
missing=lambda cases:sum(r['caso'] in cases and r['categoria'] in ('EI-NP','EI-NA') for r in data)
axes={'TIPO':'A','D6':'A','D2':'B','D1':'C','D3':'D','D4':'D','D5':'E'}
byaxis={a:[sum(r['caso'] in cs and axes[r['dimension']]==a and r['categoria'] in ('EI-NP','EI-NA') for r in data),sum(r['caso'] in cs and axes[r['dimension']]==a for r in data)] for a in 'ABCDE'}
scenarios=[('Base X3',calc(cs,old_index)),('Regla vigente X4',calc(cs)),*[(f'Sin {c}',calc([a for a in cs if a!=c])) for c in ('C1','C2','C3')],('Sin C4',calc([c for c in cs if c!='C4'])),('Sin C6',calc([c for c in cs if c!='C6'])),('Excluir V-EXT parcial',calc(cs,partial=False)),('Sin revisión convocada documentada',calc(cs,skip_invited=True)),('C4 recodificado N2',calc(cs,n1_override={'C4':'N2'})),('C6 recodificado N2',calc(cs,n1_override={'C6':'N2'})),('Aceptar C2 N1 por comentarios externos',calc(cs,n1_override={'C2':'N1'})),('Aceptar V-FOR sin correspondencia',calc(cs,relax_formal=True)),('Admitir N2',calc(cs,allow_n2=True)),('Admitir N2 sin revisión convocada ni parcial',calc(cs,allow_n2=True,partial=False,skip_invited=True))]
assert ok(calc(cs,old_index))==['C4'];assert ok(calc(cs))==['C4','C6'];assert ok(calc(ext))==ok(calc(ext,alt_c7=True))==['C4','C6'];assert ok(calc(cs,partial=False))==['C4'];assert (missing(cs),missing(ext))==(27,31)

assert all(a['categoria']==b['categoria'] for a,b in zip(base,data) if a['dimension']=='D4')
combinations=len({index[c,'D2','tipos de comprobación']['categoria'] for c in cs})
result={'base':calc(cs,old_index),'principal':calc(cs),'ampliado_N2':calc(ext),'ampliado_N0':calc(ext,alt_c7=True),'faltantes_principal':missing(cs),'faltantes_ampliado':missing(ext),'faltantes_por_eje_principal':byaxis,'combinaciones_verificacion':combinations,'escenarios':{n:(', '.join(ok(s)) or 'Ninguno') if isinstance(s,dict) else s for n,s in scenarios},'validacion_humana':0,'revision':'Cotejo documental y computacional; sin validación humana. Compilaciones y alcance en 05_Lean.'}
(p/'Resultados_X4.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
with (p/'Sensibilidad_X4.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['Escenario','Casos que cumplen']);w.writerows(result['escenarios'].items())
print(json.dumps(result,ensure_ascii=False,indent=2))
