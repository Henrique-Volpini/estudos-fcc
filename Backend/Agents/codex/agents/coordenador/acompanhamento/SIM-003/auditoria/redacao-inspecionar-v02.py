import json
from pathlib import Path
import sys

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest=json.loads((BASE/'v02/manifesto.json').read_text(encoding='utf-8'))
for q in manifest['questoes'][int(sys.argv[1])-1:int(sys.argv[2])]:
    folder=ROOT/q['pasta']
    for p in [ROOT/q['controle'],ROOT/q['gabarito'],folder/'resposta-a-revisao.txt',folder.parent/'v01/parecer-redacao-e-conformidade.txt']:
        print('\n=== '+p.relative_to(ROOT).as_posix()+' ===')
        print(p.read_text(encoding='utf-8-sig'))
