"""Revisão editorial M01 do lote A; preserva v01 e não emite auditoria."""
from pathlib import Path
import copy
import hashlib
import json
import re
import runpy
import shutil

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
OWNER='/root/s4_elab_a'
WRONG='trt4-2022-ti-a 14-001.txt'
RIGHT='trt4-2022-ti-a14-001.txt'
ACTUAL='Backend/Agents/conteudo/referencias-fcc/'+RIGHT
REQUEST=(BASE/'pedido-revisao-localizadores.txt').relative_to(ROOT).as_posix()
IDS=[f'BAN-DS-01-{i:04d}' for i in range(13,17)]+['BAN-DS-02-0010','BAN-DS-02-0011']+[f'BAN-DS-03-{i:04d}' for i in range(22,29)]

def read(p):
 return p.read_text(encoding='utf-8-sig')

def digest(p):
 return hashlib.sha256(p.read_bytes()).hexdigest()

def write_json(p,data):
 p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def replace_field(text,label,value):
 result,count=re.subn(r'^'+re.escape(label)+r':.*$',label+': '+value,text,flags=re.M)
 assert count==1,(label,count)
 return result

def main():
 assert len(IDS)==13 and (ROOT/ACTUAL).is_file()
 assert WRONG in read(ROOT/'Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/pedido-revisao-localizadores.txt')
 plan=json.loads(read(BASE/'plano.json'))
 records={q['id']:q for q in plan['questoes']}
 delivery_paths={code:BASE/'entregas'/f'{code}.json' for code in ['01','02','03','16']}
 deliveries={code:json.loads(read(path)) for code,path in delivery_paths.items()}
 original_objects={q['id']:copy.deepcopy(q) for d in deliveries.values() for q in d['questoes']}
 original_returns=json.loads(read(BASE/'retornos-elab-a.json'))
 assert len(original_returns)==16 and all(r['versao']=='v01' for r in original_returns)
 originals={}
 prepared={}
 for qid in IDS:
  record=records[qid]
  assert record['responsavel']==OWNER
  folder=(ROOT/record['pasta']).resolve()
  assert folder.is_relative_to((ROOT/'Backend/questoes/questoes pendentes').resolve())
  assert not (folder/'v02').exists()
  source=folder/'v01'
  assert (source/'questao.txt').is_file() and (source/'gabarito-comentado.txt').is_file()
  originals[qid]={p.relative_to(ROOT).as_posix():digest(p) for p in source.iterdir() if p.is_file()}
  qtext=read(source/'questao.txt'); ktext=read(source/'gabarito-comentado.txt'); control=read(folder/'controle.txt')
  assert qtext.count('Versão: v01')==ktext.count('Versão: v01')==1
  assert WRONG not in qtext and ktext.count(WRONG)==1
  assert '- Origem verificável: ' in next(line for line in ktext.splitlines() if WRONG in line)
  newq=qtext.replace('Versão: v01','Versão: v02',1)
  newk=ktext.replace('Versão: v01','Versão: v02',1).replace(WRONG,RIGHT)
  assert newq.replace('Versão: v02','Versão: v01',1)==qtext
  assert newk.replace('Versão: v02','Versão: v01',1).replace(RIGHT,WRONG)==ktext
  reports=[]
  for p in sorted(source.glob('parecer-*.txt')):
   text=read(p)
   assert qid in text and 'v01' in text
   responsible=re.search(r'^Responsável:\s*(.+)$',text,re.M)
   result=re.search(r'^Resultado:\s*(.+)$',text,re.M)
   reports.append({'arquivo':p.relative_to(ROOT).as_posix(),'responsavel':responsible[1].strip() if responsible else 'identificação no parecer','resultado':result[1].strip() if result else 'ver parecer'})
  prepared[qid]={'folder':folder,'qtext':newq,'ktext':newk,'controlOriginal':control,'reports':reports}
 backup=BASE/'entregas-v01'; backup.mkdir(exist_ok=True)
 for code in ['01','02','03']:
  target=backup/f'{code}.json'
  assert not target.exists() or target.read_bytes()==delivery_paths[code].read_bytes()
  if not target.exists(): shutil.copy2(delivery_paths[code],target)
 old_returns=BASE/'retornos-elab-a-v01.json'
 assert not old_returns.exists() or old_returns.read_bytes()==(BASE/'retornos-elab-a.json').read_bytes()
 if not old_returns.exists(): shutil.copy2(BASE/'retornos-elab-a.json',old_returns)
 write_json(BASE/'s4-elab-a-controles-antes-revisao.json',{qid:data['controlOriginal'] for qid,data in prepared.items()})
 for qid,data in prepared.items():
  in_progress=replace_field(data['controlOriginal'],'Estado','EM_REVISAO')
  in_progress=replace_field(in_progress,'Versão em elaboração','v02')
  in_progress+='- 2026-11-30 | v02 em elaboração | Correção editorial M01 de localizador FCC solicitada pela coordenação; '+OWNER+'.\n'
  (data['folder']/'controle.txt').write_text(in_progress,encoding='utf-8')
 for qid,data in prepared.items():
  version=data['folder']/'v02'; version.mkdir()
  (version/'questao.txt').write_text(data['qtext'],encoding='utf-8')
  (version/'gabarito-comentado.txt').write_text(data['ktext'],encoding='utf-8')
  report_lines=[f"- {r['arquivo']} | {r['responsavel']} | resultado registrado: {r['resultado']}" for r in data['reports']]
  reply=[f'ID: {qid}','Versão de origem: v01','Nova versão: v02','Pareceres recebidos:',*report_lines,'','APONTAMENTO 1',f'Referência no parecer: M01 — pedido da coordenação em {REQUEST}; observações de localização nos pareceres de estilo e de redação/conformidade de v01.','Problema apontado: espaço indevido em '+WRONG+', produzindo caminho local inexistente.','Resposta do elaborador: concordo com a correção editorial. A fonte efetivamente consultada foi o arquivo sem esse espaço; a normalização de espaços do gerador inseriu o erro depois da consulta.','Alteração realizada: removido somente o espaço indevido em fontes[última].arquivo, fontes[última].localizador e referenciasEstilo[0].origem do JSON e na linha Origem verificável do gabarito. Identificação da versão e caminhos atuais passaram para v02; nenhum texto público, letra, resolução ou comentário individual foi alterado.',f'Evidência: {ACTUAL} existe como arquivo regular; SHA256 {digest(ROOT/ACTUAL)}. O PDF e o inventário Backend/Agents/conteudo/referencias-fcc/fontes.json permanecem identificando a mesma referência. Comparação literal demonstrou diferença pública vazia e apenas versão/localizador alterados.','Situação do apontamento: respondido para reavaliação dos três perfis; nenhum parecer de v01 foi transferido para v02.','','PENDÊNCIAS RESTANTES','Nenhuma de elaboração. Aguardando reauditoria independente de ESTILO_FCC, PISTAS_DE_RESPOSTA e REDACAO_E_CONFORMIDADE.','']
  (version/'resposta-a-revisao.txt').write_text('\n'.join(reply),encoding='utf-8')
  final=read(data['folder']/'controle.txt')
  for label,value in [('Estado','PENDENTE_REAUDITORIA'),('Versão atual completa','v02'),('Versão em elaboração','nenhuma'),('Enunciado atual',records[qid]['pasta']+'/v02/questao.txt'),('Gabarito atual',records[qid]['pasta']+'/v02/gabarito-comentado.txt'),('Pendências','nenhuma de elaboração; aguardando reauditoria dos três perfis.')]:
   final=replace_field(final,label,value)
  final+='- 2026-11-30 | v02 | M01 respondido; localizador corrigido, conteúdo público e fundamentos preservados; '+OWNER+'.\n'
  (data['folder']/'controle.txt').write_text(final,encoding='utf-8')
 for code in ['01','02','03']:
  for q in deliveries[code]['questoes']:
   if q['id'] not in IDS: continue
   assert q['versao']=='v01'
   for obj,key in [(q['fontes'][-1],'arquivo'),(q['fontes'][-1],'localizador'),(q['referenciasEstilo'][0],'origem')]:
    assert obj[key].count(WRONG)==1
    obj[key]=obj[key].replace(WRONG,RIGHT)
   q['versao']='v02'
  write_json(delivery_paths[code],deliveries[code])
 updated_returns=copy.deepcopy(original_returns)
 for r in updated_returns:
  qid=r['questao']
  if qid not in IDS: continue
  r.update({'versao':'v02','enunciado':records[qid]['pasta']+'/v02/questao.txt','gabaritoComentado':records[qid]['pasta']+'/v02/gabarito-comentado.txt','respostaRevisao':records[qid]['pasta']+'/v02/resposta-a-revisao.txt','resultado':'ELABORACAO_CONCLUIDA','pendencias':'nenhuma de elaboração; aguardando reauditoria dos três perfis'})
 write_json(BASE/'retornos-elab-a.json',updated_returns)
 manager=runpy.run_path(str(BASE/'gerenciar.py'),run_name='check_revision_only')
 checks=[]
 for d in deliveries.values():
  for q in d['questoes']:
   old=original_objects[q['id']]
   manager['check_question'](records[q['id']],q)
   for field in ['enunciado','alternativas','gabarito','resolucao','justificativas']:
    assert q[field]==old[field],(q['id'],field)
   if q['id'] not in IDS: assert q==old
   for s in q['fontes']:
    if s.get('arquivo'): assert (ROOT/s['arquivo']).is_file(),(q['id'],s['arquivo'])
   if q['id'] in IDS:
    assert WRONG not in json.dumps(q,ensure_ascii=False)
    for path,sha in originals[q['id']].items(): assert digest(ROOT/path)==sha,('v01 alterada',path)
    checks.append({'id':q['id'],'versao':'v02','diferencaPublicaVazia':True,'respostasResolucoesComentariosIdenticos':True,'localizadoresExistentes':True,'arquivosV01Preservados':originals[q['id']]})
 assert len(checks)==13 and sum(r['versao']=='v02' for r in updated_returns)==13
 write_json(BASE/'s4-elab-a-conferencia-localizadores-v02.json',{'simulado':'SIM-004','responsavel':OWNER,'pedido':REQUEST,'total':13,'fonteReal':ACTUAL,'fonteSha256':digest(ROOT/ACTUAL),'questoes':checks,'retornoAtual':'retornos-elab-a.json','versoesCorrentes':{'v01':3,'v02':13}})
 print('Revisão M01 concluída: 13 v02; textos públicos e respostas idênticos; todos os arquivos v01 preservados; 3 v01 inalteradas.')

if __name__=='__main__':
 main()
