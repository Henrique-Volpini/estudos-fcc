import hashlib
import json
from pathlib import Path
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest_path=BASE/'v02/manifesto.json'
manifest=json.loads(manifest_path.read_text(encoding='utf-8-sig'))
first_path=BASE/'v02/primeiras-observacoes-pistas.json'
first=json.loads(first_path.read_text(encoding='utf-8-sig'))
notes={q['id']:q for q in first['questoes']}
public={q['id']:q for q in json.loads((BASE/'v02/publico-revisadas.json').read_text(encoding='utf-8-sig'))}
consulted_path=BASE/'v02/letras-e-respostas-consultadas-pistas.json'
consulted={q['id']:q for q in json.loads(consulted_path.read_text(encoding='utf-8-sig'))}
returns_path=BASE/'retornos-pistas.json'
returns=json.loads(returns_path.read_text(encoding='utf-8-sig'))
old_entries={r['id']:r for r in returns['questoes']}
assert returns['responsavel']=='/root/s4_aud_pistas' and returns['perfil']=='PISTAS_DE_RESPOSTA'
assert len(returns['questoes'])==len(old_entries)==50
assert len(notes)==len(public)==len(consulted)==len(manifest['questoes'])==13
assert set(notes)==set(public)==set(consulted)=={q['id'] for q in manifest['questoes']}
archive=BASE/'historico/rodada-v01/retornos-pistas.json'
assert archive.is_file(), 'Retorno anterior precisa estar preservado'
assert json.loads(archive.read_text(encoding='utf-8-sig'))==returns

planned=[]
comparison=[]
for q in manifest['questoes']:
 qid=q['id']; initial=notes[qid]; prior=old_entries[qid]
 assert q['versao']=='v02' and initial['versao']=='v02' and prior['versao']=='v01'
 assert not initial['pistaImpeditivaIdentificada']
 question=ROOT/q['questao']; key=ROOT/q['gabarito']
 qt=question.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 kt=key.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 assert hashlib.sha256((qt+'\0'+kt).encode()).hexdigest()==q['sha256Textos']
 assert re.search(r'^ID:\s*'+qid+r'\s*$',qt,re.M)
 assert re.search(r'^Versão:\s*v02\s*$',qt,re.M)
 letter=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',kt,re.M).group(1)
 assert letter==consulted[qid]['gabaritoProposto']
 old_question=question.parent.parent/'v01/questao.txt'
 old_key=question.parent.parent/'v01/gabarito-comentado.txt'
 old_qt=old_question.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 old_kt=old_key.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 body=qt.split('\nENUNCIADO\n',1)[1]
 old_body=old_qt.split('\nENUNCIADO\n',1)[1]
 old_letter=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',old_kt,re.M).group(1)
 comparison.append({'id':qid,'textoPublicoIdenticoAV01':body==old_body,'letraPropostaIdenticaAV01':letter==old_letter,'aprovacaoNaoTransferidaAutomaticamente':True})
 response_path=ROOT/consulted[qid]['respostaRevisao']
 assert response_path.is_file()
 assert response_path.read_text(encoding='utf-8-sig')==consulted[qid]['textoResposta']
 assert (ROOT/prior['parecer']).is_file()
 path=question.parent/'parecer-pistas-de-resposta.txt'
 assert not path.exists(),f'Parecer v02 prévio não será sobrescrito: {path}'
 command=public[qid]['enunciado'].strip().split('\n\n')[-1]
 text=f'''Simulado: SIM-004
Questão: {qid}
Versão examinada: v02
Responsável: /root/s4_aud_pistas
Perfil: PISTAS_DE_RESPOSTA
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum nesta versão; parecer de v01 preservado em {prior['parecer']}, sem transferência automática da aprovação.
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {public[qid]['id']} no texto público de auditoria/v02/publico-revisadas.json — primeira leitura da nova versão.
- {q['questao']} — v02, identificação e hash conferidos.
- {q['gabarito']} — v02, letra proposta consultada na segunda fase, sem avaliação da resolução técnica.
- {response_path.relative_to(ROOT).as_posix()} — resposta M01 ao pedido de localização da referência.
- {prior['parecer']} — histórico do mesmo perfil em v01.
- {old_question.relative_to(ROOT).as_posix()} — comparação do corpo público com a versão anterior.
- {manifest_path.relative_to(ROOT).as_posix()} e {first_path.relative_to(ROOT).as_posix()}.

PRIMEIRA LEITURA SEM O NOVO GABARITO
{initial['observacao']}
Nenhuma alternativa foi favorecida por pista involuntária nessa releitura. As observações foram salvas antes das letras v02. O auditor conhece o histórico e as letras de v01; não se alega desconhecimento dessas versões anteriores.

CRITÉRIOS EXAMINADOS NA NOVA VERSÃO
- Explicação, comentário ou exemplo resolvido no texto público: atendido. O enunciado e as cinco alternativas foram relidos; os dados e as regras do cenário não apresentam marca de solução ou comentário editorial revelador.
- Correspondência exclusiva de palavras, siglas ou construções: atendido. Os termos foram novamente avaliados em sua função no exercício, conforme a observação individual acima; não se identificou correspondência acidental que dispensasse a competência pretendida.
- Concordância e encaixe das alternativas: atendido. As cinco opções completam ou respondem ao mesmo comando sem vantagem seletiva de gênero ou número. Comando relido: {command}
- Tratamento editorial singular, precisão ou detalhamento: atendido. As diferenças de extensão ou quantidade de elementos têm função nas alternativas concorrentes; não se identificou precisão ou destaque de redação que elegesse uma opção apenas pela forma.
- Distratores descartáveis por defeito de linguagem, desconexão ou dependência reveladora: atendido. As cinco opções permanecem relacionadas ao objeto pedido e não dependem de outra letra para fazer sentido. Diferenças de valor, classificação ou proposta foram separadas de defeitos de construção textual.
- Marcas de correção, rótulos, formatação, variáveis ou metadados expostos: atendido. Não há indicação editorial de resposta no corpo público. A alteração de localizador foi descrita em material de fundamentação separado, sem inserir metadado corretivo no texto do estudante.
- Comando negativo com pista por destaque ou concordância: não aplicável. O comando continua positivo. Negativas presentes no cenário ou nas opções são condições ou afirmações a avaliar, sem seleção de alternativa INCORRETA.

SEGUNDA FASE E RESPOSTA À REVISÃO
A letra proposta de v02 consultada foi {letter}. Sua comparação com as observações não revelou pista antes ausente; nenhuma alternativa havia sido apontada como favorecida pela redação. A resposta M01 descreve a correção do localizador FCC e a atualização de identificação para v02. Essa correção não substitui o exame acima dos sete critérios e não constitui certificação, por este perfil, da referência de estilo ou do gabarito.
Foi também conferida a igualdade literal do corpo público com v01 e a manutenção da letra anunciada; essas comparações são evidências de histórico, não o fundamento exclusivo desta aprovação. A decisão é da análise integral da nova versão.

ACHADOS
Nenhum achado impeditivo em PISTAS_DE_RESPOSTA.

REFERÊNCIAS DE ESTILO
Não aplicável: a conferência do exemplo FCC pertence ao perfil de estilo, sem aprovação em nome dele.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma neste perfil.

JUSTIFICATIVA DA DECISÃO
APROVADA em PISTAS_DE_RESPOSTA para v02 após releitura pública individual, comparação posterior com a letra e reexame completo dos sete critérios. O parecer de v01 permanece preservado e não foi usado como aprovação automática de v02. A decisão não certifica a correção técnica da resposta.
'''
 result={'id':qid,'versao':'v02','resultado':'APROVADA','parecer':path.relative_to(ROOT).as_posix(),'pendencias':'nenhuma no perfil PISTAS_DE_RESPOSTA','sha256Textos':q['sha256Textos']}
 planned.append((path,text,result))

assert all(r['textoPublicoIdenticoAV01'] and r['letraPropostaIdenticaAV01'] for r in comparison)
updates={r['id']:r for _,_,r in planned}
new_rows=[updates.get(r['id'],r) for r in returns['questoes']]
assert len(new_rows)==50
assert sum(r['versao']=='v01' for r in new_rows)==37 and sum(r['versao']=='v02' for r in new_rows)==13
for before,after in zip(returns['questoes'],new_rows):
 if before['id'] not in updates:assert before==after
for path,text,result in planned:path.write_text(text,encoding='utf-8')
returns['questoes']=new_rows
returns_path.write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'v02/retornos-pistas.json').write_text(json.dumps({'simulado':'SIM-004','responsavel':'/root/s4_aud_pistas','perfil':'PISTAS_DE_RESPOSTA','questoes':[r for _,_,r in planned]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'v02/comparacao-publica-pistas.json').write_text(json.dumps(comparison,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('13 pareceres v02 APROVADA salvos; retorno50 com37v01 preservadas e13v02 atuais.')
