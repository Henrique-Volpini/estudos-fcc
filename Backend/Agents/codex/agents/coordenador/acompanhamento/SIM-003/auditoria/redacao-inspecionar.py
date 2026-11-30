import json
import pathlib
import sys

BASE=pathlib.Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8'))
for q in manifest['questoes'][int(sys.argv[1])-1:int(sys.argv[2])]:
    print('\n===',q['numero'],q['id'],'===')
    control=(ROOT/q['controle']).read_text(encoding='utf-8-sig')
    print('\n'.join(x for x in control.splitlines() if any(x.startswith(k) for k in ['ID:','Estado:','Versão atual completa:','Responsável','Pendências:'])))
    question=(ROOT/q['questao']).read_text(encoding='utf-8-sig')
    print(question.split('ENUNCIADO')[0])
    key=(ROOT/q['gabarito']).read_text(encoding='utf-8-sig')
    print(key.split('FONTES TÉCNICAS CONSULTADAS')[0])
    for section in ['FONTES TÉCNICAS CONSULTADAS','REFERÊNCIAS REAIS DE ESTILO FCC','VERIFICAÇÕES REALIZADAS','PENDÊNCIAS']:
        print(section+': '+('PRESENTE' if section in key else 'AUSENTE'))
    print('FONTES:',key.split('FONTES TÉCNICAS CONSULTADAS')[1].split('REFERÊNCIAS REAIS DE ESTILO FCC')[0])
    print('PENDÊNCIAS:',key.rsplit('PENDÊNCIAS',1)[-1])
