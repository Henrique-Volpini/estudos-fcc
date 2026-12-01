import importlib.util
import json
from pathlib import Path
import re
import sys

BASE=Path(__file__).resolve().parent
PLAN=BASE.parent
ROOT=PLAN.parents[6]
spec=importlib.util.spec_from_file_location('gestao', PLAN/'gerenciar.py')
manager=importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
plan=manager.load(PLAN/'plano.json')
data=manager.deliveries(plan)
start,end=map(int,sys.argv[1:3])
inspection=[]
for record in plan['questoes']:
 if not start<=record['numero']<=end:
  continue
 q=data[record['id']]
 folder,question,key,sha=manager.check_question(record,q)
 assert sha==next(m['sha256Textos'] for m in manager.load(BASE/'v01/manifesto.json')['questoes'] if m['id']==q['id'])
 ct=manager.read(ROOT/record['controle'])
 kt=manager.read(key)
 qt=manager.read(question)
 issues=[]
 for name,text in [('controle',ct),('questao',qt),('gabarito',kt)]:
  for token in ['\ufffd','Ã£','Ã§','[preencher','[ID reservado','[Alternativa']:
   if token in text:
    issues.append(f'{name}: possível caractere/template {token!r}')
 assert re.search(r'^Responsável pela elaboração:\s*'+re.escape(record['responsavel'])+r'\s*$',ct,re.M)
 for field in ['Matéria:','Arquivo do elaborador:','Tópico do conteúdo:','Objetivo da questão:','Tarefa de origem:','Dificuldade estimada:','Estado:','Versão em elaboração:','Enunciado atual:','Gabarito atual:','Pendências:','Histórico:']:
  if field not in ct:
   issues.append('controle sem '+field)
 comments=kt.split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[1].split('FONTES TÉCNICAS CONSULTADAS',1)[0].strip()
 sources=kt.split('FONTES TÉCNICAS CONSULTADAS',1)[1].split('REFERÊNCIAS REAIS DE ESTILO FCC',1)[0].strip()
 style=kt.split('REFERÊNCIAS REAIS DE ESTILO FCC',1)[1].split('VERIFICAÇÕES REALIZADAS',1)[0].strip()
 pending=kt.rsplit('PENDÊNCIAS',1)[1].strip()
 entry={'id':q['id'],'numero':record['numero'],'versao':q['versao'],'gabarito':q['gabarito'],'sha256Textos':sha,'componentesEstruturais':'IDs, versões, cinco opções/comentários, letra única, resolução, caminhos e correspondência TXT/JSON conferidos.','alertasAutomaticos':issues,'fontes':sources,'referenciaEstiloPresente':bool(style),'pendenciasDeclaradas':pending}
 inspection.append(entry)
 print(f"\n{record['numero']:02d} | {q['id']} | {q['versao']} | gabarito {q['gabarito']} | alertas {issues}")
 print(comments)
 print('FONTES / LOCALIZADORES\n'+sources)
 print('PENDÊNCIAS\n'+pending)
(BASE/f'redacao-inspecao-{start:02d}-{end:02d}.json').write_text(json.dumps(inspection,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
