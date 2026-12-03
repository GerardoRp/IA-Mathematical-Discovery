#!/usr/bin/env python3
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
from urllib.request import urlopen
P = Path(__file__).resolve().parent / '04_Reproducibilidad'
EXTERNAL = {
    'n8_size512.txt': ('https://raw.githubusercontent.com/google-deepmind/funsearch/cc53f274237d7ab05c19df939edbc1f9616a7c19/cap_set/n8_size512.txt','8d6df45c3039b6a7ee1aae7216b100c3f4c075179dc6471f4f51b968a26d8905'),
    'firstproof_grading_bench.jsonl': ('https://raw.githubusercontent.com/Slim205/pseudo-formalization/ef3fcc8eeadb7dbe2277a612ab0cbc3213e95303/data/firstproof_grading_bench.jsonl','633a2dbd3a94e50070405f7240f84d9a7ee40274747bc3e48638f4457f337889'),
}

def digest(b): return hashlib.sha256(b).hexdigest()

def prepare(offline):
    for name,(url,expected) in EXTERNAL.items():
        f=P/name
        if not f.exists():
            if offline: raise SystemExit(f'Falta {name}. Copie el archivo original a {P} o ejecute sin --sin-descarga.')
            try:
                print(f'Descargando {name}...',flush=True)
                with urlopen(url,timeout=60) as response: data=response.read()
            except Exception as e:
                raise SystemExit(f'No se pudo descargar {url}: {e}. Use la copia original de la entrega.')
            if digest(data)!=expected: raise SystemExit(f'SHA-256 inesperado para {name}. No se ejecutan las pruebas.')
            f.write_bytes(data)
        if digest(f.read_bytes())!=expected: raise SystemExit(f'SHA-256 inesperado para {f}. No se ejecutan las pruebas.')
        print(f'Integridad OK: {name}',flush=True)

def run(name,*args):
    print(f'\n=== {name} ===',flush=True)
    subprocess.run([sys.executable,str(P/name),*args],cwd=P,check=True)

def compare(name):
    current=(P/name).read_text(encoding='utf-8-sig')
    expected=(P/'resultados_esperados'/name).read_text(encoding='utf-8-sig')
    if name.endswith('.json'):
        equal=json.loads(current)==json.loads(expected)
    else:
        equal=current.splitlines()==expected.splitlines()
    if not equal: raise SystemExit(f'El resultado difiere de la referencia: {name}')
    print(f'Resultado coincide: {name}',flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sin-descarga',action='store_true',help='usar copias locales de las dos entradas externas')
    parser.add_argument('--exhaustiva',action='store_true',help='ejecutar también la comprobación adicional extensa con NumPy')
    args=parser.parse_args()
    prepare(args.sin_descarga)
    for script,outputs in [
        ('recalcular_X4.py',['Resultados_X4.json','Sensibilidad_X4.csv']),
        ('verificar_matematicas.py',['Verificaciones_matematicas.json']),
        ('recalcular_complementos.py',['Complementos_X4.json']),
        ('verificar_adicional_X4_1.py',['Verificaciones_adicionales_X4_1.json'])]:
        run(script)
        for output in outputs: compare(output)
    if args.exhaustiva:
        run('verificacion_independiente.py',str(P/'n8_size512.txt'),str(P/'verificacion_independiente_nueva.json'))
        a=json.loads((P/'verificacion_independiente_nueva.json').read_text(encoding='utf-8'))
        b=json.loads((P/'resultados_esperados'/'verificacion_independiente.json').read_text(encoding='utf-8'))
        def remove_times(d):
            if isinstance(d,dict): return {k:remove_times(v) for k,v in d.items() if k not in ('segundos','segundos_total')}
            if isinstance(d,list): return [remove_times(v) for v in d]
            return d
        if remove_times(a)!=remove_times(b): raise SystemExit('La comprobación exhaustiva difiere de la referencia (sin tiempos).')
        print('Comprobación exhaustiva coincide (salvo tiempos).')
    print('\nReproducción Python finalizada; la compilación Lean se ejecuta por separado.')

if __name__=='__main__': main()
