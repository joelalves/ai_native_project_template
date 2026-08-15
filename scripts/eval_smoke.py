#!/usr/bin/env python3
from pathlib import Path
import json, sys
paths=[Path('evals/private/core.jsonl'),Path('evals/private/security.jsonl'),Path('evals/private/context-fabric.jsonl')]
errors=[]
for path in paths:
    if not path.exists(): errors.append(f'missing: {path}'); continue
    for i,line in enumerate(path.read_text().splitlines(),1):
        if not line.strip(): continue
        try:
            row=json.loads(line)
            for key in ('id','category','input','expected','severity'):
                if key not in row: errors.append(f'{path}:{i}: missing {key}')
        except json.JSONDecodeError as e: errors.append(f'{path}:{i}: invalid JSON: {e}')
if errors: print('\n'.join(errors)); sys.exit(1)
print('Private eval datasets: structural smoke check passed')
