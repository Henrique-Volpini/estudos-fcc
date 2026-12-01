from pathlib import Path
import json
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parent.parents[6]
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8'))
for q in manifest['questoes']:
 control=(ROOT/q['controle']).read_text(encoding='utf-8-sig')
 key=(ROOT/q['gabarito']).read_text(encoding='utf-8-sig')
 statement=(ROOT/q['questao']).read_text(encoding='utf-8-sig')
 for field,expected in [('Enunciado atual',q['questao']),('Gabarito atual',q['gabarito']),('Versão atual completa',q['versao'])]:
  actual=re.search('^'+re.escape(field)+r':\s*(.+)$',control,re.M)[1].strip()
  assert actual==expected,(q['id'],field)
 for field in ['Matéria','Arquivo do elaborador','Tópico do conteúdo','Objetivo da questão','Tarefa de origem','Responsável pela elaboração','Dificuldade estimada','Estado','Versão em elaboração','Pendências']:
  assert re.search('^'+re.escape(field)+r':\s*\S.+$',control,re.M),(q['id'],field)
 resolution=key.split('RESOLUÇÃO',1)[1].split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[0].strip()
 print(q['id']+' | '+q['versao']+'\n'+resolution+'\n')
print('50 controles preenchidos e caminhos internos correspondentes ao manifesto.')
