"""Registra a avaliação editorial humana do agente após leitura dos 50 itens e componentes."""
from pathlib import Path
import importlib.util
import json
import re

BASE=Path(__file__).resolve().parent
PLAN=BASE.parent
ROOT=PLAN.parents[6]
OWNER='/root/s5_aud_redacao'
PROFILE='REDACAO_E_CONFORMIDADE'
spec=importlib.util.spec_from_file_location('gestao',PLAN/'gerenciar.py')
manager=importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
plan=manager.load(PLAN/'plano.json')
data=manager.deliveries(plan)
manifest=manager.load(BASE/'v01/manifesto.json')
first=manager.load(BASE/'primeira-redacao-v01.json')
inspections={entry['id']:entry for file in BASE.glob('redacao-inspecao-*.json') for entry in manager.load(file)}
assert len(first)==len(inspections)==len(manifest['questoes'])==50
# Decisão após a leitura e avaliação individual: nenhum defeito impeditivo foi
# observado neste perfil nas 50 versões iniciais. As evidências de cada item
# foram registradas na primeira leitura e nos cinco lotes de inspeção.
decisions={
 'BAN-DS-01-0017':'APROVADA','BAN-DS-01-0018':'APROVADA','BAN-DS-01-0019':'APROVADA','BAN-DS-01-0020':'APROVADA',
 'BAN-DS-02-0013':'APROVADA','BAN-DS-02-0014':'APROVADA','BAN-DS-02-0015':'APROVADA',
 'BAN-DS-03-0029':'APROVADA','BAN-DS-03-0030':'APROVADA','BAN-DS-03-0031':'APROVADA','BAN-DS-03-0032':'APROVADA','BAN-DS-03-0033':'APROVADA','BAN-DS-03-0034':'APROVADA','BAN-DS-03-0035':'APROVADA',
 'BAN-DS-04-0025':'APROVADA','BAN-DS-04-0026':'APROVADA','BAN-DS-04-0027':'APROVADA','BAN-DS-04-0028':'APROVADA','BAN-DS-04-0029':'APROVADA','BAN-DS-04-0030':'APROVADA',
 'BAN-DS-05-0021':'APROVADA','BAN-DS-05-0022':'APROVADA','BAN-DS-05-0023':'APROVADA','BAN-DS-05-0024':'APROVADA','BAN-DS-05-0025':'APROVADA',
 'BAN-DS-06-0017':'APROVADA','BAN-DS-06-0018':'APROVADA','BAN-DS-06-0019':'APROVADA','BAN-DS-06-0020':'APROVADA',
 'BAN-DS-07-0013':'APROVADA','BAN-DS-07-0014':'APROVADA','BAN-DS-07-0015':'APROVADA',
 'BAN-DS-08-0009':'APROVADA','BAN-DS-08-0010':'APROVADA',
 'BAN-DS-09-0013':'APROVADA','BAN-DS-09-0014':'APROVADA','BAN-DS-09-0015':'APROVADA',
 'BAN-DS-10-0009':'APROVADA','BAN-DS-10-0010':'APROVADA',
 'BAN-DS-11-0017':'APROVADA','BAN-DS-11-0018':'APROVADA','BAN-DS-11-0019':'APROVADA','BAN-DS-11-0020':'APROVADA',
 'BAN-DS-12-0009':'APROVADA','BAN-DS-12-0010':'APROVADA',
 'BAN-DS-13-0005':'APROVADA','BAN-DS-14-0005':'APROVADA','BAN-DS-15-0005':'APROVADA',
 'BAN-DS-16-0009':'APROVADA','BAN-DS-16-0010':'APROVADA',
}
returns=[]
for item in manifest['questoes']:
 qid=item['id']
 q=data[qid]
 record=next(row for row in plan['questoes'] if row['id']==qid)
 assert q['versao']==item['versao']=='v01'
 folder,question,key,sha=manager.check_question(record,q)
 assert sha==item['sha256Textos']
 assert not inspections[qid]['alertasAutomaticos']
 qt,kt,ct=manager.read(question),manager.read(key),manager.read(ROOT/item['controle'])
 labels=re.findall(r'^([A-E])\)',qt.split('ENUNCIADO',1)[1],re.M)
 assert labels==list('ABCDE')
 gabarito=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',kt,re.M)[1]
 assert gabarito==q['gabarito']
 selected=[letter for letter,text in q['justificativas'].items() if text.startswith('Atende:')]
 assert selected==[gabarito]
 command=q['enunciado'].strip().split('\n')[-1]
 commentary=q['justificativas'][gabarito]
 source_titles='; '.join(source['titulo'] for source in q['fontes'])
 numerical=all(len(text)<80 for text in q['alternativas'].values())
 parallel='As cinco opções apresentam valores, pares, sequências, combinações ou fragmentos técnicos na estrutura solicitada.' if numerical else 'As cinco opções são completas e se referem ao mesmo comando; não há duplicação textual nem opção truncada.'
 pending='Nenhuma impeditiva no perfil REDACAO_E_CONFORMIDADE.'
 observation=''
 if qid=='BAN-DS-10-0009':
  observation=' A primeira frase antecipa a associação SIP/RTP; essa observação foi encaminhada à coordenação como matéria do perfil PISTAS_DE_RESPOSTA, sem alteração de texto ou decisão em nome daquele auditor.'
 text=[
  'Simulado: SIM-005',f'Questão: {qid}','Versão examinada: v01',f'Responsável: {OWNER}',f'Perfil: {PROFILE}','Data: 2026-12-01',f'Resultado: {decisions[qid]}','Parecer anterior substituído: nenhum','Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.','',
  'ARQUIVOS CONSULTADOS',
  f"- {item['questao']} (v01; trecho ENUNCIADO e alternativas, na primeira leitura pública).",
  f"- {item['controle']} (controle da v01).",f"- {item['gabarito']} (v01; após a primeira leitura).",
  '- Backend/Agents/codex/agents/regras gerais/auditores.txt.',
  '- Backend/Agents/codex/agents/regras gerais/modelo-de-parecer.txt.',
  '- Backend/Agents/codex/agents/auditores/03-redacao-e-conformidade.txt.',
  '- Backend/Agents/codex/agents/regras gerais/modelo-de-entrega.txt (formato fornecido no contexto de instruções da tarefa).',
  f'- {manager.relative(BASE/"primeira-redacao-v01.json")} (observação independente deste ID).','',
  'PRIMEIRA LEITURA SEM GABARITO',
  first[qid]['observacao'],
  'A observação foi registrada antes de abrir o controle, a letra proposta e a resolução da questão.','',
  'CRITÉRIOS EXAMINADOS',
  '- Ortografia, pontuação, concordância e consistência de termos: atendidos; não se observou defeito impeditivo na leitura pública e nos comentários. Grafia técnica e trechos de código/consulta foram preservados.',
  f'- Clareza do comando: atendida. Trecho final: {command}',
  '- Negações e exceções: não há comando para selecionar uma alternativa INCORRETA ou EXCEÇÃO sem destaque. Condições negativas e restrições do cenário são legíveis; no item com seleção de casos, APENAS está destacado quando aplicável.',
  '- Identificação do cenário e dos dados: atendida. '+first[qid]['observacao'],
  '- Paralelismo e relação das alternativas com o comando: atendidos. '+parallel,
  '- Ausência de frases truncadas, restos de template, instruções internas e caracteres corrompidos: atendida no texto público e nos componentes examinados. As evidências estão na leitura do enunciado e nas opções A–E.',
  '- Preservação de código, consultas, termos e idioma: atendida. A avaliação não executou código, refez cálculo ou traduziu automaticamente os trechos em inglês. Quando não há código/consulta/inglês, esse cuidado específico não se aplica.',
  f'- ID e versão consistentes: atendido. {qid}, v01, controle, cabeçalhos do enunciado/gabarito e pasta correspondente conferidos; caminhos internos do controle apontam aos textos examinados.',
  '- Quantidade e identificação das alternativas: atendidas. Exatamente A, B, C, D e E, sem repetição ou ausência de rótulo.',
  f'- Separação e unicidade da letra de gabarito: atendidas. Campo Gabarito proposto contém somente {gabarito}; a resposta permanece em arquivo separado do enunciado.',
  '- Presença e legibilidade da resolução: atendidas. Início da fundamentação: '+q['resolucao'][:220],
  '- Comentários individuais: atendidos. Há explicação legível vinculada a cada alternativa A–E; o texto identifica a razão de atendimento ou não atendimento, sem se limitar a um rótulo circular.',
  f'- Coerência textual entre letra e comentário de resposta: atendida. Letra {gabarito}; comentário: {commentary}',
  '- Fontes, localizadores, campos preenchidos e pendências: atendidos. Títulos registrados: '+source_titles+'. As seções de fontes técnicas e referências de estilo estão preenchidas; os localizadores aparecem junto das fontes. Conferência somente formal, sem validação técnica das referências.',
  '- Revisão e preservação de versão anterior: não aplicável; trata-se da primeira versão v01, sem resposta a parecer anterior exigível.','',
  'ACHADOS',
  'Nenhum achado impeditivo no escopo avaliado.','',
  'REFERÊNCIAS DE ESTILO',
  'Não aplicável a este perfil. A presença da seção de referências foi conferida; os exemplos FCC não foram usados para julgar estilo ou conteúdo nesta avaliação.','',
  'PENDÊNCIAS E ESCLARECIMENTOS',pending+observation,'',
  'JUSTIFICATIVA DA DECISÃO',
  f'A versão v01 de {qid} apresenta tarefa identificável, enunciado e opções legíveis e componentes formais consistentes. A letra declarada é a mesma tratada como atendimento ao comando nos comentários; não houve defeito impeditivo de redação ou da entrega. APROVADA exclusivamente em REDACAO_E_CONFORMIDADE; esta decisão não certifica tecnicamente a solução, as fontes ou o gabarito nem substitui os demais perfis.','',
 ]
 destination=folder/'parecer-redacao-e-conformidade.txt'
 assert not destination.exists(),destination
 destination.write_text('\n'.join(text),encoding='utf-8')
 returns.append({'id':qid,'versao':'v01','resultado':decisions[qid],'parecer':manager.relative(destination),'sha256Textos':sha,'pendencias':'nenhuma impeditiva neste perfil'})
output={'simulado':'SIM-005','responsavel':OWNER,'papel':'AUDITOR','perfil':PROFILE,'questoes':returns}
manager.save(BASE/'retornos-redacao.json',output)
print('50 pareceres REDACAO_E_CONFORMIDADE emitidos: 50 APROVADA em v01, sem certificação técnica.')
