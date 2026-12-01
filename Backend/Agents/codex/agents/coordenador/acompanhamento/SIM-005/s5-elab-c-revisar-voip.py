"""Revisão autoral v02 de BAN-DS-10-0009; preserva v01 e os demais itens."""
import copy
import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
QID='BAN-DS-10-0009'
OWNER='/root/s5_elab_c'
FOLDER=ROOT/'Backend/questoes/questoes pendentes/10-servicos-e-gerenciamento-de-redes'/QID
AUDIT=FOLDER/'v01/parecer-pistas-de-resposta.txt'
CONTROL=FOLDER/'controle.txt'
VERSION=FOLDER/'v02'
assert AUDIT.is_file() and not VERSION.exists()
original={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in (FOLDER/'v01').iterdir() if p.is_file()}
delivery=json.loads((BASE/'entregas/10.json').read_text(encoding='utf-8-sig'))
other=[copy.deepcopy(q) for q in delivery['questoes'] if q['id']!=QID]
q=next(q for q in delivery['questoes'] if q['id']==QID)
assert q['versao']=='v01' and q['autor']==OWNER
returns=json.loads((BASE/'retornos-elab-c.json').read_text(encoding='utf-8-sig'))
other_returns=[copy.deepcopy(r) for r in returns if r['questao']!=QID]
ct=CONTROL.read_text(encoding='utf-8-sig')
ct=ct.replace('Estado: PENDENTE_AUDITORIA','Estado: EM_REVISAO').replace('Versão em elaboração: nenhuma','Versão em elaboração: v02')
ct+='- 2026-12-01 | v01 | '+OWNER+' | Recebido achado 01 de /root/s5_aud_pistas: associação protocolo/função revelada na abertura; preparação de v02.\n'
CONTROL.write_text(ct,encoding='utf-8')
q['versao']='v02'
q['enunciado']='Uma equipe analisa uma captura de tráfego de uma chamada de telefonia IP. Foram identificados os protocolos SIP e RTP, mensagens INVITE e BYE e um fluxo contínuo de pacotes com amostras de voz. A equipe precisa distinguir as funções dos protocolos nessa comunicação.\n\nA descrição correta dessas funções é'
q['resolucao']='SIP realiza a sinalização da sessão; INVITE e BYE são mensagens desse protocolo. RTP transporta a mídia em tempo real. RTP não fornece, isoladamente, reserva de recursos, garantia de entrega ou atraso constante; tais garantias não decorrem da adoção desses dois protocolos.'
q['justificativas']['A']='Atende: atribui a sinalização de sessão ao SIP e o transporte da mídia ao RTP.'
q['verificacoes'].append('Revisão v02: retirada da abertura a associação entre cada protocolo e sua função, conforme achado 01 de /root/s5_aud_pistas. O cenário mantém os protocolos e elementos observados sem oferecer a associação solicitada. Cinco alternativas e fundamentação reconferidas analiticamente; não houve execução ou captura real de rede.')
VERSION.mkdir()
qt='\n'.join(['ID: '+QID,'Versão: v02','Matéria: '+q['materia'],'Tópico: '+q['topico'],'','ENUNCIADO',q['enunciado'],'',*[f'{k}) {q["alternativas"][k]}' for k in 'ABCDE']])+'\n'
(VERSION/'questao.txt').write_text(qt,encoding='utf-8')
oldkey=(FOLDER/'v01/gabarito-comentado.txt').read_text(encoding='utf-8-sig')
oldq=next(x for x in json.loads((BASE/'entregas/10.json').read_text(encoding='utf-8-sig'))['questoes'] if x['id']==QID)
newkey=oldkey.replace('Versão: v01','Versão: v02',1).replace(oldq['resolucao'],q['resolucao'],1).replace('A) '+oldq['justificativas']['A'],'A) '+q['justificativas']['A'],1)
newkey=newkey.replace('\nPENDÊNCIAS\n','\n'+q['verificacoes'][-1]+'\n\nPENDÊNCIAS\n',1)
(VERSION/'gabarito-comentado.txt').write_text(newkey,encoding='utf-8')
auditpath=AUDIT.relative_to(ROOT).as_posix()
reply='\n'.join([
 'ID: '+QID,
 'Versão de origem: v01',
 'Nova versão: v02',
 'Pareceres recebidos: '+auditpath+'; /root/s5_aud_pistas; perfil PISTAS_DE_RESPOSTA; resultado REVISAR.',
 '',
 'APONTAMENTO 1',
 'Referência no parecer: ACHADO 01; primeira frase do enunciado v01 e alternativa A.',
 'Problema apontado: a abertura associa SIP ao estabelecimento das chamadas e RTP ao transporte de áudio, repetindo a associação solicitada pelo comando e presente em A.',
 'Resposta do elaborador: concordo. A informação que deveria ser recuperada pelo conhecimento dos protocolos havia sido fornecida na abertura, favorecendo a alternativa proposta pela correspondência verbal.',
 'Alteração realizada: o enunciado v02 informa apenas quais protocolos e elementos foram identificados na captura. Foram retiradas as atribuições de função e a frase que excluía encapsulamento de mídia no SIP. O comando solicita identificar as funções. As alternativas permanecem na ordem original; a resolução e o comentário de A foram ajustados à nova redação e as cinco alternativas foram novamente examinadas.',
 'Evidência: comparação entre v01/questao.txt e v02/questao.txt: nenhum protocolo recebe uma função na abertura de v02. Fundamentação técnica mantida por RFC 3261, Abstract e seção 2, e RFC 3550, Abstract e seção 1, efetivamente consultadas na elaboração; os localizadores completos continuam no gabarito de v02.',
 'Situação do apontamento: respondido para reavaliação independente nos três perfis. O elaborador não emite aprovação de auditoria.',
 '',
 'PENDÊNCIAS RESTANTES',
 'Nenhuma de elaboração. Aguardando reauditoria de ESTILO_FCC, PISTAS_DE_RESPOSTA e REDACAO_E_CONFORMIDADE para v02.',
])+'\n'
(VERSION/'resposta-a-revisao.txt').write_text(reply,encoding='utf-8')
ct=ct.replace('Estado: EM_REVISAO','Estado: PENDENTE_REAUDITORIA').replace('Versão atual completa: v01','Versão atual completa: v02').replace('Versão em elaboração: v02','Versão em elaboração: nenhuma')
ct=ct.replace('/'+QID+'/v01/questao.txt','/'+QID+'/v02/questao.txt').replace('/'+QID+'/v01/gabarito-comentado.txt','/'+QID+'/v02/gabarito-comentado.txt')
ct=ct.replace('Pendências: nenhuma de elaboração; aguardando três auditorias independentes.','Pendências: nenhuma de elaboração; aguardando três reauditorias independentes da v02.')
ct+='- 2026-12-01 | v02 | '+OWNER+' | Achado 01 respondido; abertura reformulada, cinco alternativas e gabarito reconferidos; v01 e seus pareceres preservados.\n'
CONTROL.write_text(ct,encoding='utf-8')
(BASE/'entregas/10.json').write_text(json.dumps(delivery,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
r=next(x for x in returns if x['questao']==QID)
r['versao']='v02'
r['enunciado']=(VERSION/'questao.txt').relative_to(ROOT).as_posix()
r['gabaritoComentado']=(VERSION/'gabarito-comentado.txt').relative_to(ROOT).as_posix()
r['pendencias']='nenhuma de elaboração; aguardando três reauditorias da v02'
r['respostaRevisao']=(VERSION/'resposta-a-revisao.txt').relative_to(ROOT).as_posix()
(BASE/'retornos-elab-c.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert other==[x for x in delivery['questoes'] if x['id']!=QID]
assert other_returns==[x for x in returns if x['questao']!=QID]
assert all(hashlib.sha256((ROOT/p).read_bytes()).hexdigest()==sha for p,sha in original.items())
print(json.dumps({'simulado':'SIM-005','responsavel':OWNER,'papel':'ELABORADOR','questao':QID,'versao':'v02','resultado':'ELABORACAO_CONCLUIDA','controle':CONTROL.relative_to(ROOT).as_posix(),'enunciado':r['enunciado'],'gabaritoComentado':r['gabaritoComentado'],'respostaRevisao':r['respostaRevisao'],'pendencias':r['pendencias'],'v01Preservada':True,'demaisEntregasPreservadas':True},ensure_ascii=True))
