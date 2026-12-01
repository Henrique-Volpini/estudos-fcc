from pathlib import Path
import hashlib
import json
import re
import shutil

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
item=next(q for q in manifest['questoes'] if q['id']=='BAN-DS-10-0009')
assert item['versao']=='v02'
folder=ROOT/item['pasta']
qt=(folder/'questao.txt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
kt=(folder/'gabarito-comentado.txt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
sha=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()
assert sha==item['sha256Textos']
assert re.search(r'^Gabarito proposto:\s*A\s*$',kt,re.M)
initial=json.loads((BASE/'primeira-pistas-v02.json').read_text(encoding='utf-8-sig'))['questoes'][0]
assert initial['sha256Textos']==sha and initial['alternativaFavorecida'] is None
assert re.split(r'^ENUNCIADO\s*$',qt,flags=re.M)[1].strip()==initial['corpoPublico']
old=folder.parent/'v01/parecer-pistas-de-resposta.txt'
assert 'Resultado: REVISAR' in old.read_text(encoding='utf-8-sig')
answer=folder/'resposta-a-revisao.txt'
assert 'APONTAMENTO 1' in answer.read_text(encoding='utf-8-sig')
relative=lambda p:p.relative_to(ROOT).as_posix()
body='\n'.join([
'Simulado: SIM-005',
'Questão: BAN-DS-10-0009',
'Versão examinada: v02',
'Responsável: /root/s5_aud_pistas',
'Papel: AUDITOR',
'Perfil: PISTAS_DE_RESPOSTA',
'Data: 2026-12-01',
'Resultado: APROVADA',
'Parecer anterior substituído: nenhum nesta versão.',
'Parecer de origem reavaliado: '+relative(old)+' — v01, REVISAR, preservado integralmente.',
'Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.',
'',
'ARQUIVOS CONSULTADOS',
'- '+relative(BASE/'primeira-pistas-v02.json')+' — primeira leitura de enunciado e alternativas v02 registrada antes da letra proposta e da resposta do elaborador.',
'- '+item['questao']+' — corpo público, identificação e cotejo com registro da primeira leitura.',
'- '+item['controle']+' — identificação, responsável e versão atual completa v02.',
'- '+item['gabarito']+' — somente a letra proposta para comparação posterior; arquivo integrante do hash mecânico, sem certificação de resolução ou fontes.',
'- '+relative(answer)+' — resposta ao achado 01 de v01.',
'- '+relative(old)+' — achado 01 e decisão da versão de origem.',
'- Backend/Agents/codex/agents/regras gerais/auditores.txt',
'- Backend/Agents/codex/agents/regras gerais/modelo-de-parecer.txt',
'- Backend/Agents/codex/agents/auditores/02-pistas-de-resposta.txt',
'',
'PRIMEIRA LEITURA SEM GABARITO',
initial['observacao'],
'',
'CRITÉRIOS EXAMINADOS',
'- Revelação dentro do texto público: atendido. A abertura apenas enumera os protocolos e elementos da captura; não atribui sinalização ao SIP ou áudio ao RTP e não contém uma solução em comentário.',
'- Correspondência exclusiva de palavras ou siglas: atendido. SIP e RTP figuram em todas as opções. INVITE e BYE fazem parte dos dados a interpretar, sem definição que permita selecionar uma alternativa por pareamento da resposta já dada.',
'- Concordância gramatical: atendido. A descrição correta dessas funções é admite as cinco opções como respostas completas; não há concordância exclusiva.',
'- Tratamento editorial singular: atendido. A–E associam funções a protocolos com estruturas e níveis de detalhe comparáveis, sem marca ou explicação suplementar exclusiva de correção.',
'- Construção dos distratores: atendido. As cinco opções tratam de sinalização, mídia ou garantias na comunicação descrita. O descarte depende do conhecimento das funções dos protocolos, sem frase truncada ou defeito gramatical revelador.',
'- Marcas de correção, formatação e metadados: atendido. O corpo ENUNCIADO e as alternativas não expõem letra proposta, histórico, comentário interno ou sinal de correção. Os campos anteriores a ENUNCIADO permanecem fora da primeira leitura como candidato.',
'- Negativas e exceções: não aplicável a comando INCORRETA/EXCEÇÃO; o comando é afirmativo e uniforme para as cinco opções, sem negação seletiva.',
'',
'COMPARAÇÃO POSTERIOR COM A LETRA PROPOSTA',
'A letra proposta consultada depois da primeira leitura é A. Nenhuma alternativa foi registrada como favorecida na primeira fase de v02; A já não reproduz uma associação fornecida na abertura. Não foi refeita a solução técnica nem auditada a validade das fontes.',
'',
'REAVALIAÇÃO DO ACHADO 01 DE v01',
'O elaborador concordou com a devolução e retirou a atribuição de funções do primeiro período, além de retirar a frase de exclusão de encapsulamento. O novo cenário informa observações de uma captura, mantendo a identificação dos protocolos e o comando de classificação. A inspeção independente de v02 confirma a retirada da correspondência que permitia favorecer A sem conhecimento. Achado 01 resolvido no perfil PISTAS_DE_RESPOSTA. Os outros critérios foram integralmente reavaliados; não se herdou aprovação de v01.',
'',
'ACHADOS',
'Nenhum achado impeditivo na versão v02 no escopo PISTAS_DE_RESPOSTA.',
'',
'REFERÊNCIAS DE ESTILO',
'Não aplicável neste perfil; nenhuma comparação com prova FCC ou certificação de estilo foi feita.',
'',
'PENDÊNCIAS E ESCLARECIMENTOS',
'Nenhuma neste perfil. A decisão não substitui as reauditorias dos demais perfis nem certifica o conteúdo técnico.',
'',
'JUSTIFICATIVA DA DECISÃO',
'APROVADA exclusivamente no perfil PISTAS_DE_RESPOSTA. A leitura independente de v02, registrada antes do gabarito e da resposta à revisão, não encontrou pista involuntária impeditiva; a comparação posterior e o exame da alteração confirmam a solução do achado 01. Parecer e textos v01 permanecem preservados.',
'',
])
destination=folder/'parecer-pistas-de-resposta.txt'
assert not destination.exists()
destination.write_text(body,encoding='utf-8')
returnsfile=BASE/'retornos-pistas.json'
data=json.loads(returnsfile.read_text(encoding='utf-8-sig'))
assert data['responsavel']=='/root/s5_aud_pistas' and len(data['questoes'])==50
oldreturns=[q for q in data['questoes'] if q['id']!='BAN-DS-10-0009']
previous=next(q for q in data['questoes'] if q['id']=='BAN-DS-10-0009')
assert previous['versao']=='v01' and previous['resultado']=='REVISAR'
backup=BASE/'retornos-pistas-antes-v02.json'
assert not backup.exists()
shutil.copy2(returnsfile,backup)
index=next(i for i,q in enumerate(data['questoes']) if q['id']=='BAN-DS-10-0009')
data['questoes'][index]={'id':'BAN-DS-10-0009','versao':'v02','resultado':'APROVADA','parecer':relative(destination),'sha256Textos':sha,'pendencias':'nenhuma'}
assert [q for q in data['questoes'] if q['id']!='BAN-DS-10-0009']==oldreturns
returnsfile.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('BAN-DS-10-0009 v02 APROVADA no perfil PISTAS_DE_RESPOSTA; outros49 retornos preservados.')
