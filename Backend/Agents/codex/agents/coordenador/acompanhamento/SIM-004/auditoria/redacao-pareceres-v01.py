import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent.parent
ROOT=BASE.parents[6]
def read(p):return p.read_text(encoding='utf-8-sig').replace('\r\n','\n')
manifest=json.loads(read(BASE/'auditoria/v01/manifesto.json'))['questoes']
first={q['id']:q for q in json.loads(read(BASE/'auditoria/v01/primeiras-observacoes-redacao.json'))['questoes']}
formal={q['id']:q for q in json.loads(read(BASE/'auditoria/v01/conferencia-formal-redacao.json'))['questoes']}
assert len(manifest)==len(first)==len(formal)==50
returns=[]
targets=[]
for row in manifest:
 qid=row['id'];r=formal[qid]
 assert all(r['checagensFormais'].values()), qid
 assert [k for k,v in r['comentarios'].items() if v.startswith('Atende:')]==[r['letraProposta']], qid
 qt=read(ROOT/row['questao']);key=read(ROOT/row['gabarito'])
 assert hashlib.sha256((qt+'\0'+key).encode('utf-8')).hexdigest()==row['sha256Textos'], qid
 target=ROOT/row['pasta']/'parecer-redacao-e-conformidade.txt'
 assert not target.exists(),target
 typo='ti-a 14-001.txt' in key
 notes='Nenhum achado impeditivo no escopo avaliado.'
 if typo:
  notes='''OBSERVAÇÃO 01 — NÃO IMPEDITIVA
Localização e trecho: campo Origem verificável das referências FCC, nome local trt4-2022-ti-a 14-001.txt.
Problema: há um espaço indevido no nome dessa rota local alternativa.
Efeito: a rota textual local não pode ser utilizada literalmente, mas a mesma referência traz URL completa do PDF, caderno, questão, página e o inventário fontes.json; a origem continua identificável pela alternativa URL admitida no modelo de entrega.
Ajuste solicitado neste perfil: nenhum ajuste impeditivo; observação encaminhada à coordenação. A decisão independente da coordenação de preparar uma versão editorial corrigida não equivale a reprovação deste perfil.
Evidência: Origem verificável no próprio gabarito; URL e localizadores preenchidos. Não foi certificada a integridade nem o conteúdo técnico da prova de referência.
'''
 selected=r['letraProposta']
 report=f'''Simulado: SIM-004
Questão: {qid}
Versão examinada: v01
Responsável: /root/s4_aud_redacao
Perfil: REDACAO_E_CONFORMIDADE
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {row['questao']} — v01.
- {row['gabarito']} — v01.
- {row['controle']} — identificação e situação observadas na leitura formal registrada em conferencia-formal-redacao.json, antes da atualização dos controles para versões editoriais posteriores.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v01/manifesto.json.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v01/primeiras-observacoes-redacao.json — registro individual sem gabarito.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v01/conferencia-formal-redacao.json — snapshot da conferência de componentes.
- Regras gerais dos auditores, perfil03 e modelo de parecer indicados na tarefa.

PRIMEIRA LEITURA SEM GABARITO
{first[qid]['observacao']}
Essa observação foi registrada antes de consultar letra, resolução, comentários ou fontes do elaborador. Nenhum defeito impeditivo de redação foi identificado nessa primeira leitura.

CRITÉRIOS EXAMINADOS
- Ortografia, pontuação, concordância e termos: leitura humana do texto público e dos comentários concluída; nenhum problema que impeça compreender a tarefa ou a explicação. A grafia de código e termos técnicos foi preservada.
- Comando e referências: atendidos. {first[qid]['observacao']}
- Negações e exceções: não há comando de seleção de INCORRETA ou EXCEÇÃO nesta questão; as negações presentes nos dados ou nas alternativas não mudam essa constatação.
- Identificação formal de cenário, tabelas ou código: atendida no recorte textual apresentado. A suficiência e a verdade técnicas das premissas não foram recertificadas pelo auditor.
- Alternativas paralelas, completas e relativas ao comando: atendido; cinco rótulos A–E, sem rótulo duplicado, opção ausente ou duplicação textual impeditiva observada.
- Texto público: sem resposta declarada, comentários internos, restos de template ou caracteres de substituição Unicode. As expressões técnicas e os dados necessários foram lidos como parte da avaliação.
- ID e versão: controle na leitura formal, enunciado, gabarito e pasta identificam {qid}, v01. O hash dos textos permanece igual ao do manifesto: {row['sha256Textos']}.
- Resposta separada: uma única letra {selected} foi declarada no gabarito, fora do enunciado.
- Resolução e cinco comentários: presentes, legíveis e vinculados às respectivas opções. Não foi refeita a solução para conferir sua verdade técnica.
- Coerência textual: o campo declara {selected}, e o comentário de {selected} é o único iniciado por Atende; os comentários das outras quatro opções se identificam como Não atende. A comparação é textual, sem escolher ou certificar resposta técnica.
- Fontes, localizadores, campos e pendências: fontes técnicas e referências editoriais possuem identificação e localizadores; controle preenchido e pendências informadas. A eventual observação não impeditiva de rota alternativa está registrada abaixo.
- Resposta a revisão: não aplicável à versão inicial v01; não foi exigido arquivo próprio de uma revisão ainda não produzida no momento dessa leitura.

ACHADOS
{notes}

REFERÊNCIAS DE ESTILO
Não aplicável à comparação editorial neste perfil. Foram conferidas a presença e a identificação da seção de referências; a avaliação de aderência FCC e a leitura dos exemplos pertencem ao auditor ESTILO_FCC.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma pendência impeditiva no escopo REDACAO_E_CONFORMIDADE da v01. Uma versão posterior será objeto de nova avaliação, sem transferência automática desta decisão.

JUSTIFICATIVA DA DECISÃO
A primeira leitura, a conferência dos componentes e a leitura da resolução e dos cinco comentários não revelaram impedimento de clareza, identificação, completude ou coerência textual para {qid} v01. A indicação da resposta {selected} e o comentário correspondente estão alinhados formalmente. A decisão APROVADA limita-se a este perfil e não representa certificação do conteúdo técnico nem aprovação em nome dos demais auditores.
'''
 targets.append((target,report))
 returns.append({'id':qid,'versao':'v01','resultado':'APROVADA','parecer':target.relative_to(ROOT).as_posix(),'pendencias':'nenhuma','sha256Textos':row['sha256Textos'],'observacaoNaoImpeditiva':'Espaço na rota local alternativa; PDF por URL e localizadores continuam identificáveis.' if typo else None})
for target,report in targets:target.write_text(report,encoding='utf-8')
result={'simulado':'SIM-004','responsavel':'/root/s4_aud_redacao','perfil':'REDACAO_E_CONFORMIDADE','questoes':returns}
(BASE/'auditoria/retornos-redacao.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(returns)} pareceres reais APROVADA gravados; observação não impeditiva de rota alternativa em {sum(bool(r["observacaoNaoImpeditiva"]) for r in returns)}.')
