"""Conferência editorial final anterior à confirmação de entrega v01 do lote C."""
import ast
import json
import re
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
tree=ast.parse((BASE/'s4-elab-c-gerar.py').read_text(encoding='utf-8'))
node=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='tidy')
scope={'re':re}
exec(compile(ast.Module(body=[node],type_ignores=[]),'<formatador-do-autor>','exec'),scope)
tidy=scope['tidy']
letters='ABCDE'
plan=json.loads((BASE/'plano.json').read_text(encoding='utf-8'))
count=0
for code in range(7,16):
 path=BASE/'entregas'/f'{code:02d}.json'
 delivery=json.loads(path.read_text(encoding='utf-8'))
 assert delivery['responsavel']=='/root/s4_elab_c'
 for q in delivery['questoes']:
  record=next(r for r in plan['questoes'] if r['id']==q['id'])
  folder=ROOT/record['pasta']/'v01'
  assert not list(folder.glob('parecer-*.txt')), 'Versão já encaminhada à auditoria'
  if q['id']=='BAN-DS-08-0008':
   q['alternativas']['D']='5129.'
   q['alternativas']['E']='90.'
   q['justificativas']['D']='Não atende: soma o índice do quadro9 à base virtual5120, em vez de calcular a base física9×1024 e preservar o deslocamento90.'
   q['justificativas']['E']='Não atende:90 é somente o deslocamento; a tradução deve acrescentá-lo à base física do quadro9.'
  if q['id']=='BAN-DS-11-0013':
   q['alternativas']={
    'A':'validar o host da URL na lista aprovada e deixar que o cliente HTTP siga automaticamente a cadeia de redirecionamentos para obter a imagem.',
    'B':'validar a sintaxe dos nomes de domínio e bloquear IPs privados escritos literalmente na URL, usando essas verificações para aprovar a conexão.',
    'C':'exigir HTTPS e certificado válido para cada host de um redirecionamento, usando a cadeia TLS como critério de aprovação dos destinos.',
    'D':'restringir destinos aprovados, validar os endereços efetivamente usados na conexão, controlar redirecionamentos e limitar a saída de rede.',
    'E':'aprovar o nome do host no cadastro da URL e conservar essa aprovação para as conexões futuras, mesmo que o endereço de destino seja alterado.'}
   q['justificativas']={
    'A':'Não atende: aprovar a URL inicial não autoriza automaticamente o destino de um redirecionamento, que também precisa atender à política.',
    'B':'Não atende: um nome sintaticamente válido pode resolver para endereço interno; bloquear somente literais de IP privado não verifica o endereço conectado.',
    'C':'Não atende: um host com HTTPS e certificado válido pode continuar fora do conjunto aprovado; a cadeia TLS não substitui a autorização de destino.',
    'D':'Atende: combina verificação de destino na aplicação e restrição de egress, considerando os endereços usados e mudanças por redirecionamento.',
    'E':'Não atende: a aprovação anterior de um nome não autoriza mudanças para endereços proibidos; a política precisa alcançar a conexão efetivamente realizada.'}
  if q['id']=='BAN-DS-11-0016':
   q['enunciado']='''Um SOC investiga acesso suspeito a uma estação e precisa relacionar eventos de autenticação, firewall e endpoint. A organização dispõe de SIEM com conectores para essas fontes e de EDR gerenciado instalado na estação. As soluções oferecem as funcionalidades pertinentes de suas classes, com suporte e permissões adequados para a investigação e a resposta. A política autoriza isolar a estação da rede após a decisão da equipe.

Para correlacionar as três fontes e efetuar o isolamento pelo mecanismo de resposta do endpoint, a associação adequada entre atividades e recursos é'''
  for field in ['topico','enunciado','resolucao']:
   q[field]=tidy(q[field])
  for field in ['alternativas','justificativas']:
   q[field]={k:tidy(v) for k,v in q[field].items()}
  question='\n'.join(['ID: '+q['id'],'Versão: v01','Matéria: '+q['materia'],'Tópico: '+q['topico'],'','ENUNCIADO',q['enunciado'],'',*[f'{k}) {q["alternativas"][k]}' for k in letters]])+'\n'
  (folder/'questao.txt').write_text(question,encoding='utf-8')
  kp=folder/'gabarito-comentado.txt'
  old=kp.read_text(encoding='utf-8')
  header=old.split('RESOLUÇÃO\n',1)[0]
  sources=old.split('FONTES TÉCNICAS CONSULTADAS\n',1)[1]
  key=header+'RESOLUÇÃO\n'+q['resolucao']+'\n\nANÁLISE INDIVIDUAL DAS ALTERNATIVAS\n'+'\n'.join(f'{k}) {q["justificativas"][k]}' for k in letters)+'\n\nFONTES TÉCNICAS CONSULTADAS\n'+sources
  kp.write_text(key,encoding='utf-8')
  count+=1
 path.write_text(json.dumps(delivery,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Acabamento editorial anterior ao encaminhamento: '+str(count))
