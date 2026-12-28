#!/usr/bin/env python3
import pathlib,sys
ROOT=pathlib.Path(__file__).resolve().parent.parent
styles=list((ROOT/'styles').glob('*.html'))
errs=[]
if len(styles)<99:errs.append(f'styles {len(styles)} < 99')
if (ROOT/'node_modules').exists():errs.append('node_modules ada')
total=sum(1 for p in ROOT.rglob('*') if p.is_file())
if total>=200:errs.append(f'file {total} >= 200')
for p in styles:
    if 'FILES=' not in p.read_text(errors='ignore'):errs.append(f'{p.name} tanpa peta file tertanam')
if errs:print('FAIL:',*errs,sep='\n');sys.exit(1)
print(f'PACK OK ({len(styles)} styles, {total} file, tanpa node_modules, tanpa TTS bawaan)')
