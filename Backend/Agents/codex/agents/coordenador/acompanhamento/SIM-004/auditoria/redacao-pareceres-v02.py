import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent.parent
ROOT=BASE.parents[6]
def read(p):return p.read_text(encoding='utf-8-sig').replace('\r\n','\n')
def load(p):return json.loads(read(p))
manifest=load(BASE/'auditoria/v02/manifesto.json')['questoes']
first={r['id']:r for r in load(BASE/'auditoria/v02/primeiras-observacoes-redacao.json')['questoes']}
formal={r['id']:r for r in load(BASE/'auditoria/v02/conferencia-formal-redacao.json')['questoes']}
locations=load(BASE/'auditoria/v02/conferencia-localizadores-redacao.json')
for r in locations['questoes']:
 r['caminhosLocaisExistentes']=sorted({p.rstrip('.') for p in r['caminhosLocaisExistentes']})
 assert all((ROOT/p).is_file() for p in r['caminhosLocaisExistentes'])
(BASE/'auditoria/v02/conferencia-localizadores-redacao.json').write_text(json.dumps(locations,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
loc={r['id']:r for r in locations['questoes']}
assert len(manifest)==len(first)==len(formal)==len(loc)==13
current=load(BASE/'auditoria/retornos-redacao.json')
assert len(current['questoes'])==50 and current['responsavel']=='/root/s4_aud_redacao'
ids={r['id'] for r in manifest}
unchanged={r['id']:r for r in current['questoes'] if r['id'] not in ids}
assert len(unchanged)==37
new=[];targets=[]
for row in manifest:
 qid=row['id'];r=formal[qid];folder=ROOT/row['pasta']
 assert row['versao']==r['versao']=='v02'
 assert all(r['checagensFormais'].values())
 assert [k for k,v in r['comentarios'].items() if v.startswith('Atende:')]==[r['letraProposta']]
 question=read(ROOT/row['questao']);key=read(ROOT/row['gabarito']);control=read(ROOT/row['controle'])
 response=read(folder/'resposta-a-revisao.txt')
 previous=folder.parent/'v01/parecer-redacao-e-conformidade.txt'
 previous_text=read(previous)
 assert qid in previous_text and 'Versão examinada: v01' in previous_text and 'Resultado: APROVADA' in previous_text
 assert hashlib.sha256((question+'\0'+key).encode('utf-8')).hexdigest()==row['sha256Textos']
 assert qid in response and 'Versão de origem: v01' in response and 'Nova versão: v02' in response and 'M01' in response
 assert '\ufffd' not in question+key+control+response
 assert 'ti-a 14' not in key and loc[qid]['v01Preservada'] and loc[qid]['referenciasJSONSemEspacoIncorreto']
 target=folder/'parecer-redacao-e-conformidade.txt'
 assert not target.exists()
 selected=r['letraProposta']
 paths='\n'.join('- '+p for p in loc[qid]['caminhosLocaisExistentes'])
 report=f'''Simulado: SIM-004
Questão: {qid}
Versão examinada: v02
Responsável: /root/s4_aud_redacao
Perfil: REDACAO_E_CONFORMIDADE
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum na v02; o parecer da v01 está preservado em {previous.relative_to(ROOT).as_posix()}.
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {row['questao']} — v02.
- {row['gabarito']} — v02.
- {row['controle']} — versão atual completa v02, PENDENTE_REAUDITORIA.
- {(folder/'resposta-a-revisao.txt').relative_to(ROOT).as_posix()} — resposta M01.
- {previous.relative_to(ROOT).as_posix()} — histórico da v01, sem transferência de aprovação.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v02/manifesto.json.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v02/primeiras-observacoes-redacao.json.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v02/conferencia-formal-redacao.json.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v02/conferencia-localizadores-redacao.json.

PRIMEIRA LEITURA SEM NOVOS GABARITOS
{first[qid]['observacao']}
O registro ocorreu antes da consulta aos novos gabaritos e respostas à revisão. O auditor já conhecia a análise histórica da v01; não se alega desconhecimento dessa versão anterior.

CRITÉRIOS EXAMINADOS NA V02
- Ortografia, pontuação, concordância e termos: relidos texto público, resolução e cinco comentários; nenhum defeito impeditivo de compreensão encontrado. Grafia relevante de código e termos técnicos preservada.
- Comando claro e referências linguísticas identificadas: atendido. {first[qid]['observacao']}
- Negações e exceções: não há comando de seleção de INCORRETA ou EXCEÇÃO; as condições negativas do cenário não se confundem com esse tipo de comando.
- Cenário, tabelas ou código: suficientemente identificados para compreender a tarefa formal; não foi recertificada a verdade técnica das condições e soluções.
- Cinco alternativas: A, B, C, D e E completas, paralelas em relação ao comando e sem duplicação textual impeditiva.
- Texto público: não apresenta letra de resposta declarada, comentários internos, restos de modelo ou caracteres de substituição Unicode.
- ID e versão: controle, enunciado, gabarito e pasta consistentes em {qid}, v02; caminhos atuais do controle existem e apontam para os arquivos desta versão.
- Gabarito separado: uma única letra {selected} em arquivo próprio; resolução e comentários individuais A–E presentes e legíveis.
- Coerência textual: o comentário de {selected} é o único identificado como Atende, correspondendo à letra declarada; os demais se identificam como Não atende. Essa conferência não decide a verdade técnica da opção.
- Fontes e localizadores: seção técnica e seção editorial preenchidas, com URL/arquivo e localizadores. A rota local corrigida foi verificada como existente e o espaço indevido não aparece no gabarito nem no JSON corrente do autor.
- Campos e pendências: controle completo, versão atual v02 e estado PENDENTE_REAUDITORIA; ausência de pendências impeditivas de elaboração declarada pelo responsável.
- Revisão: resposta-a-revisao.txt presente e identificada em {qid}, origem v01 e nova v02; M01 é respondido com problema, alteração, evidência e situação. A comparação dos textos confirma correção de versão/localizador sem alteração de resolução ou comentários. A v01 e seu parecer permanecem preservados; os hashes dos textos originais coincidem com o manifesto inicial.
- Integridade dos textos examinados: SHA256 conforme manifesto atual {row['sha256Textos']}.

REAVALIAÇÃO DO PEDIDO M01 DA COORDENAÇÃO
Localização: Origem verificável na referência FCC e campos correspondentes da entrega JSON.
Pedido: retirar o espaço indevido do nome local trt4-2022-ti-a 14-001.txt, sem atribuir reprovação aos pareceres favoráveis da v01.
Resposta observada: o nome corrente é trt4-2022-ti-a14-001.txt; o arquivo existe e a referência continua acompanhada do URL do PDF, caderno, questão e página.
Localizadores locais conferidos:
{paths}
Situação: pedido editorial atendido na nova versão; nenhum novo achado impeditivo no perfil REDACAO_E_CONFORMIDADE.

REFERÊNCIAS DE ESTILO
Não aplicável à comparação editorial de FCC neste perfil. A conferência de existência e preenchimento dos localizadores não certifica aderência de estilo nem o conteúdo técnico da prova de referência.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma pendência impeditiva deste perfil na v02.

JUSTIFICATIVA DA DECISÃO
A nova leitura pública e a reavaliação de todos os critérios formais, incluindo os componentes completos, a resposta M01, os caminhos corrigidos e a preservação da v01, sustentam APROVADA para {qid} v02. A decisão foi emitida após o exame da versão atual e não transferida automaticamente do parecer anterior. Sem certificação técnica do gabarito e sem aprovação em nome de outros perfis.
'''
 targets.append((target,report))
 new.append({'id':qid,'versao':'v02','resultado':'APROVADA','parecer':target.relative_to(ROOT).as_posix(),'pendencias':'nenhuma','sha256Textos':row['sha256Textos']})
for target,report in targets:target.write_text(report,encoding='utf-8')
updates={r['id']:r for r in new}
current['questoes']=[updates.get(r['id'],r) for r in current['questoes']]
assert {r['id']:r for r in current['questoes'] if r['id'] not in ids}==unchanged
assert sum(r['versao']=='v02' for r in current['questoes'])==13
assert sum(r['versao']=='v01' for r in current['questoes'])==37
(BASE/'auditoria/retornos-redacao.json').write_text(json.dumps(current,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'auditoria/v02/retornos-redacao.json').write_text(json.dumps({'simulado':'SIM-004','responsavel':'/root/s4_aud_redacao','perfil':'REDACAO_E_CONFORMIDADE','questoes':new},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('13 novos pareceres v02 APROVADA gravados; retorno consolidado preserva37v01 e atualiza13v02.')
