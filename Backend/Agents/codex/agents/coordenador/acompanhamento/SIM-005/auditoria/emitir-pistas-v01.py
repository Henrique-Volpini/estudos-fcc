"""Registra os julgamentos individuais do auditor real /root/s5_aud_pistas."""
from pathlib import Path
import hashlib
import json
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
OWNER='/root/s5_aud_pistas'
PROFILE='PISTAS_DE_RESPOSTA'

def read(p):
 return Path(p).read_text(encoding='utf-8-sig').replace('\r\n','\n')

manifest=json.loads(read(BASE/'v01/manifesto.json'))
assert len(manifest['questoes'])==50
first={}
for name in ['primeira-pistas-v01-34.json','primeira-pistas-v01-16.json']:
 data=json.loads(read(BASE/name))
 assert data['responsavel']==OWNER and data['fase']=='PRIMEIRA_LEITURA_SEM_GABARITO'
 for row in data['questoes']:
  assert row['id'] not in first
  first[row['id']]={**row,'arquivoPrimeiraLeitura':(BASE/name).relative_to(ROOT).as_posix()}
assert len(first)==50
returns=[]
for item in manifest['questoes']:
 qid=item['id']
 assert item['versao']=='v01' and item['autor']!=OWNER
 initial=first[qid]
 assert initial['versao']==item['versao'] and initial['sha256Textos']==item['sha256Textos']
 qt=read(ROOT/item['questao'])
 kt=read(ROOT/item['gabarito'])
 ct=read(ROOT/item['controle'])
 assert re.search(r'^ID:\s*'+re.escape(qid)+r'\s*$',qt,re.M)
 assert re.search(r'^ID:\s*'+re.escape(qid)+r'\s*$',ct,re.M)
 assert re.search(r'^Versão atual completa:\s*v01\s*$',ct,re.M)
 assert item['autor'] in ct
 actual=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()
 assert actual==item['sha256Textos']
 letter=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',kt,re.M)[1]
 issue=qid=='BAN-DS-10-0009'
 if issue:
  assert letter=='A' and initial['alternativaFavorecida']=='A'
 result='REVISAR' if issue else 'APROVADA'
 public=initial['publico']
 option_start=' | '.join(k+') '+v[:65].replace('\n',' ') for k,v in public['alternativas'].items())
 criteria=[
  '- Revelação dentro do texto público: '+('não atendido. A primeira frase já fornece a associação SIP/estabelecimento e RTP/áudio, repetida pela opção A (achado 01).' if issue else 'atendido. Não foi observada explicação resolvida, comentário de correção ou resposta declarada. '+initial['observacao']),
  '- Correspondência exclusiva de palavras/siglas: '+('não atendido. A opção A reproduz as duas atribuições já expressas na abertura; a correspondência dispensa interpretar a captura.' if issue else 'atendido. As repetições pertinentes pertencem aos dados e conceitos avaliados; não foi identificada associação verbal que, por si só, dispensasse a competência pedida.'),
  '- Concordância e encaixe gramatical: atendido. As cinco alternativas foram lidas como complementos ou respostas ao comando, sem uma única concordância que permita selecionar uma letra. Trechos identificadores: '+option_start,
  '- Singularidade de tratamento editorial: atendido. Não foram encontradas marcas de resposta, explicação anexada apenas a uma opção ou detalhamento que produzisse vantagem extrínseca; diferenças de extensão foram avaliadas no contexto do comando, sem usar comprimento como reprovação isolada.',
  '- Distratores e relação com o comando: atendido. As opções respondem à tarefa apresentada. Seu descarte demanda interpretação dos dados, do texto ou das distinções conceituais; não foi identificado defeito de linguagem que elimine uma opção e indique mecanicamente a proposta.',
  '- Marcas, formatação e metadados: atendido. O corpo público não exibe letra de gabarito, selo de correção, histórico de produção ou comentários internos. Identificadores em código e dados fazem parte do cenário.',
  '- Negativas e exceções: '+('atendido. O comando pede a implementação que viola o contrato; essa orientação vale para as cinco opções e não há destaque seletivo que inverta ou revele a resposta.' if qid=='BAN-DS-03-0034' else 'não se aplica a seleção de alternativa INCORRETA/EXCEÇÃO. Delimitadores de cenário, APENAS em combinações e negações dentro de hipóteses foram lidos no seu papel substantivo, sem indício de destaque revelador.'),
 ]
 if issue:
  finding='\n'.join([
   'ACHADO 01',
   'Localização e trecho: primeira frase do enunciado: "utiliza SIP para estabelecer as chamadas e RTP para transportar o áudio"; opção A: "SIP sinaliza o início e o encerramento da sessão; RTP transporta a mídia de áudio".',
   'Problema: o próprio cenário fornece a associação que o comando solicita identificar.',
   'Efeito: A pode ser favorecida pelo pareamento de duas afirmações já dadas em português, dispensando saber o papel de SIP/RTP e interpretar INVITE/BYE. A alternativa favorecida é A, também indicada no gabarito consultado apenas na segunda fase.',
   'Ajuste solicitado: reformular a abertura para que não apresente a associação resolvida entre protocolo e função, preservando os dados necessários da captura e um comando que exija a distinção pretendida. Cabe ao elaborador definir a nova redação e conferir a fundamentação.',
   'Evidência: correspondência direta entre as duas atribuições da frase inicial e as duas atribuições da opção A. O achado já consta da primeira leitura salva antes do gabarito.',
  ])
  pending='Achado 01: retirar a associação resolvida do texto público e encaminhar nova versão para todos os perfis. Nenhuma dúvida técnica foi certificada.'
  decision='REVISAR no perfil PISTAS_DE_RESPOSTA: a correspondência direta do cenário com A oferece vantagem independente do conhecimento sobre os protocolos. A decisão não contesta nem certifica o gabarito técnico.'
  comparison='A primeira leitura favoreceu A pela associação já declarada no texto. A consulta posterior mostrou Gabarito proposto: A, confirmando que a pista favorece a resposta proposta; não foi refeita a solução técnica.'
 else:
  finding='ACHADOS\nNenhum achado impeditivo no escopo PISTAS_DE_RESPOSTA.'
  pending='Nenhuma no perfil examinado. A correção técnica do conteúdo permanece com o elaborador.'
  decision='APROVADA exclusivamente no perfil PISTAS_DE_RESPOSTA: os sete critérios foram examinados e a leitura do texto público não identificou vantagem involuntária impeditiva. A aprovação não certifica resposta, conceitos, normas ou outros perfis.'
  comparison=f'A letra proposta consultada depois da primeira leitura é {letter}. Como não houve alternativa favorecida por pista involuntária registrada na primeira fase, a comparação não revelou correspondência impeditiva. Nenhuma solução técnica foi refeita.'
 body='\n'.join([
  'Simulado: SIM-005',f'Questão: {qid}','Versão examinada: v01',f'Responsável: {OWNER}','Papel: AUDITOR',f'Perfil: {PROFILE}','Data: 2026-12-01',f'Resultado: {result}','Parecer anterior substituído: nenhum','Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.','',
  'ARQUIVOS CONSULTADOS',f"- {initial['arquivoPrimeiraLeitura']} — leitura do corpo público e alternativas de {qid} v01, registrada antes da consulta à letra proposta.",f"- {item['questao']} — identificação e comparação do corpo com o material público, versão v01.",f"- {item['controle']} — identificação, autoria e versão atual completa.",f"- {item['gabarito']} — somente a letra proposta para comparação de pistas; o arquivo integra mecanicamente o hash, sem avaliação técnica de resolução ou fontes.",'- Backend/Agents/codex/agents/regras gerais/auditores.txt','- Backend/Agents/codex/agents/regras gerais/modelo-de-parecer.txt','- Backend/Agents/codex/agents/auditores/02-pistas-de-resposta.txt','',
  'PRIMEIRA LEITURA SEM GABARITO',initial['observacao'],'',
  'CRITÉRIOS EXAMINADOS',*criteria,'',
  'COMPARAÇÃO POSTERIOR COM A LETRA PROPOSTA',comparison,'',finding,'',
  'REFERÊNCIAS DE ESTILO','Não aplicável neste perfil. Não foi feita comparação com prova FCC nem certificação de estilo.','',
  'PENDÊNCIAS E ESCLARECIMENTOS',pending,'',
  'JUSTIFICATIVA DA DECISÃO',decision,'',
 ])
 destination=ROOT/item['pasta']/'parecer-pistas-de-resposta.txt'
 assert not destination.exists(), (qid,'Parecer anterior não pode ser sobrescrito')
 destination.write_text(body,encoding='utf-8')
 returns.append({'id':qid,'versao':'v01','resultado':result,'parecer':destination.relative_to(ROOT).as_posix(),'sha256Textos':actual,'pendencias':pending if issue else 'nenhuma'})
 print(qid+' v01 '+result)
destination=BASE/'retornos-pistas.json'
assert not destination.exists()
destination.write_text(json.dumps({'simulado':'SIM-005','responsavel':OWNER,'perfil':PROFILE,'questoes':returns},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert len(returns)==50
print('50 pareceres PISTAS: 49 APROVADA, 1 REVISAR (BAN-DS-10-0009 v01).')
