from pathlib import Path
import importlib.util
import json
import re
import shutil

BASE=Path(__file__).resolve().parent
PLAN=BASE.parent
ROOT=PLAN.parents[6]
qid='BAN-DS-10-0009'
spec=importlib.util.spec_from_file_location('gestao',PLAN/'gerenciar.py')
manager=importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
plan=manager.load(PLAN/'plano.json')
record=next(q for q in plan['questoes'] if q['id']==qid)
q=manager.deliveries(plan)[qid]
item=next(q for q in manager.load(BASE/'v01/manifesto.json')['questoes'] if q['id']==qid)
folder,question,key,sha=manager.check_question(record,q)
assert q['versao']==item['versao']=='v02'
assert sha==item['sha256Textos']
previous_folder=folder.parent/'v01'
response=folder/'resposta-a-revisao.txt'
first=manager.load(BASE/'primeira-redacao-v02.json')
assert first['versao']=='v02'
for p in [previous_folder/'questao.txt',previous_folder/'gabarito-comentado.txt',previous_folder/'parecer-redacao-e-conformidade.txt',previous_folder/'parecer-pistas-de-resposta.txt',response]:
 assert p.is_file()
qt,kt,ct=manager.read(question),manager.read(key),manager.read(ROOT/record['controle'])
assert re.findall(r'^([A-E])\)',qt.split('ENUNCIADO',1)[1],re.M)==list('ABCDE')
assert re.search(r'^Gabarito proposto:\s*A\s*$',kt,re.M)
assert q['gabarito']=='A'
assert [letter for letter,text in q['justificativas'].items() if text.startswith('Atende:')]==['A']
assert 'Versão de origem: v01' in manager.read(response) and 'Nova versão: v02' in manager.read(response)
for text in [qt,kt,ct,manager.read(response)]:
 assert '\ufffd' not in text
old=manager.load(BASE/'retornos-redacao.json')
assert len(old['questoes'])==50
current=next(row for row in old['questoes'] if row['id']==qid)
assert current['versao']=='v01'
assert current['sha256Textos']==manager.digest(previous_folder/'questao.txt',previous_folder/'gabarito-comentado.txt')
preserved=[row for row in old['questoes'] if row['id']!=qid]
text=f'''Simulado: SIM-005
Questão: {qid}
Versão examinada: v02
Responsável: /root/s5_aud_redacao
Perfil: REDACAO_E_CONFORMIDADE
Data: 2026-12-01
Resultado: APROVADA
Parecer anterior substituído: nenhum na mesma versão; parecer v01 preservado em {manager.relative(previous_folder/'parecer-redacao-e-conformidade.txt')}
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {item['questao']} (primeiro somente ENUNCIADO e alternativas, v02).
- {record['controle']} (versão atual completa v02, após a primeira leitura).
- {item['gabarito']} (v02, após a primeira leitura).
- {manager.relative(response)} (origem v01 e nova versão v02).
- {manager.relative(previous_folder/'parecer-redacao-e-conformidade.txt')} (histórico deste perfil, v01).
- {manager.relative(previous_folder/'parecer-pistas-de-resposta.txt')} (achado 01 recebido pelo elaborador, v01).
- {manager.relative(BASE/'primeira-redacao-v02.json')} (registro independente anterior ao acesso aos demais componentes).
- Backend/Agents/codex/agents/regras gerais/auditores.txt; modelo-de-parecer.txt na mesma pasta.
- Backend/Agents/codex/agents/auditores/03-redacao-e-conformidade.txt.

PRIMEIRA LEITURA SEM GABARITO
{first['observacao']}
Essa observação foi salva antes da consulta ao controle, ao gabarito e à resposta à revisão. A aprovação anterior da v01 não foi usada como aprovação automática da v02.

CRITÉRIOS EXAMINADOS
- Ortografia, pontuação, concordância e termos: atendidos. A nova abertura identifica a equipe e a captura; SIP, RTP, INVITE e BYE conservam grafia técnica. Não foram encontrados defeitos de escrita impeditivos no enunciado ou nos comentários.
- Clareza do comando: atendida. “A descrição correta dessas funções é” solicita selecionar uma descrição referente aos protocolos da captura.
- Negativas e exceções: não há seleção de alternativa INCORRETA/EXCEÇÃO; critério de destaque de comando negativo não aplicável. Não há dupla negação que prejudique a leitura.
- Identificação do cenário e dos dados: atendida. A chamada de telefonia IP, os protocolos, as mensagens e as amostras de voz estão identificados. Não se exige identificação de um elemento sem referente textual.
- Alternativas paralelas, completas e pertinentes: atendidas. As cinco opções descrevem funções atribuídas aos protocolos e respondem ao mesmo comando; não há duplicação textual, frase incompleta ou opção desvinculada do cenário.
- Ausência de template, instruções internas, caracteres corrompidos e trechos desconexos: atendida na leitura da v02 e dos componentes.
- Preservação de termos, código e idioma: atendida para os nomes técnicos. Não há bloco de código, consulta ou texto inglês de compreensão a alterar/traduzir neste item. Não houve execução de ambiente nem certificação do significado técnico dos termos.
- ID e versão: atendidos. BAN-DS-10-0009 e v02 constam dos cabeçalhos dos dois textos, do controle e da pasta examinada; os caminhos atuais do controle apontam aos textos v02.
- Cinco alternativas A–E: atendido. Exatamente A, B, C, D e E, sem rótulos ausentes ou repetidos.
- Letra única e gabarito separado: atendido. Gabarito proposto: A; o enunciado termina na alternativa E e não inclui resolução/comentários.
- Resolução presente e legível: atendido. A fundamentação apresenta a distinção das funções e trata das garantias mencionadas nas opções, sem texto truncado. Sua validade técnica não foi certificada por este perfil.
- Comentários de A–E: atendidos. A explica a associação proposta; B descreve a inversão; C, D e E identificam a atribuição que o elaborador considera inadequada. São explicações vinculadas às opções, sem rótulo circular isolado.
- Coerência textual da letra: atendida. A é a única alternativa tratada como “Atende” e o campo de gabarito também indica A. As demais são descritas como “Não atende”.
- Fontes/localizadores e campos: atendidos. Fontes RFC 3261 e RFC 3550 têm URLs e seções; a referência editorial FCC e a delimitação de escopo estão preenchidas. Pendências de elaboração explicitamente indicadas como nenhuma. A avaliação não validou tecnicamente essas fontes.
- Resposta à revisão: atendida. O arquivo identifica a v01, a v02, o parecer real de pistas e o achado 01; descreve a reformulação da abertura, a preservação da ordem das alternativas e o ajuste da fundamentação. Na comparação textual, a nova abertura deixa de atribuir previamente cada função ao protocolo. A decisão sobre a retirada da pista pertence ao auditor de pistas.
- Preservação da versão anterior: atendida. Enunciado, gabarito e pareceres v01 continuam disponíveis; o parecer deste perfil na v01 foi lido e preservado. A v02 recebeu avaliação completa própria.

ACHADOS
Nenhum achado impeditivo no escopo REDACAO_E_CONFORMIDADE.

REFERÊNCIAS DE ESTILO
Não aplicável a este perfil. Conferida apenas a presença dos componentes de referência na entrega.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma impeditiva neste perfil. As decisões de ESTILO_FCC e PISTAS_DE_RESPOSTA devem ser emitidas pelos respectivos responsáveis para a v02.

JUSTIFICATIVA DA DECISÃO
APROVADA em REDACAO_E_CONFORMIDADE: a nova versão mantém tarefa clara, opções legíveis e paralelas e componentes com identificação/caminhos consistentes. A resposta ao achado anterior está presente e as versões foram preservadas. A letra declarada e o tratamento textual nos comentários coincidem. A aprovação restringe-se a este perfil e não certifica tecnicamente conceitos, fontes, resolução ou gabarito.
'''
destination=folder/'parecer-redacao-e-conformidade.txt'
assert not destination.exists()
destination.write_text(text,encoding='utf-8')
history=BASE/'retornos-redacao-v01-historico.json'
if not history.exists():
 shutil.copy2(BASE/'retornos-redacao.json',history)
current.update({'versao':'v02','resultado':'APROVADA','parecer':manager.relative(destination),'sha256Textos':sha,'pendencias':'nenhuma impeditiva neste perfil'})
assert [row for row in old['questoes'] if row['id']!=qid]==preserved
manager.save(BASE/'retornos-redacao.json',old)
print('BAN-DS-10-0009 v02: APROVADA em REDACAO_E_CONFORMIDADE; 49 retornos v01 preservados.')
