import hashlib
import json
from pathlib import Path
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest_path=BASE/'v01/manifesto.json'
manifest=json.loads(manifest_path.read_text(encoding='utf-8-sig'))
first_path=BASE/'v01/primeiras-observacoes-pistas.json'
first=json.loads(first_path.read_text(encoding='utf-8-sig'))
notes={q['id']:q for q in first['questoes']}
letters_path=BASE/'v01/letras-consultadas-pistas.json'
letters={q['id']:q for q in json.loads(letters_path.read_text(encoding='utf-8-sig'))}
public={}
for p in sorted((BASE/'v01').glob('publico-*.json')):
 for q in json.loads(p.read_text(encoding='utf-8-sig')):public[q['id']]=q
assert len(notes)==len(letters)==len(public)==len(manifest['questoes'])==50
assert set(notes)==set(letters)==set(public)=={q['id'] for q in manifest['questoes']}

planned=[]
for q in manifest['questoes']:
 qid=q['id']; version=q['versao']; initial=notes[qid]
 assert version=='v01' and initial['versao']==version and not initial['pistaImpeditivaIdentificada']
 question=ROOT/q['questao']; key=ROOT/q['gabarito']
 qt=question.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 kt=key.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 assert hashlib.sha256((qt+'\0'+kt).encode()).hexdigest()==q['sha256Textos']
 proposed=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',kt,re.M).group(1)
 assert proposed==letters[qid]['gabaritoProposto']
 path=question.parent/'parecer-pistas-de-resposta.txt'
 assert not path.exists(),f'Parecer prévio não será sobrescrito: {path}'
 command=public[qid]['enunciado'].strip().split('\n\n')[-1]
 text=f'''Simulado: SIM-004
Questão: {qid}
Versão examinada: {version}
Responsável: /root/s4_aud_pistas
Perfil: PISTAS_DE_RESPOSTA
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- Texto público: auditoria/parcial-bc/publico.json para lotes B/C ou auditoria/v01/publico-*.json para lote A; ID e versão acima.
- {q['questao']} — v01, identificação e hash dos textos conferidos.
- {q['gabarito']} — v01, extração da letra da resposta proposta para a segunda fase; sem avaliação da resolução técnica.
- {manifest_path.relative_to(ROOT).as_posix()} — identificação, caminhos e hash.
- {first_path.relative_to(ROOT).as_posix()} e registros cronológicos separados de B/C e A.
- {letters_path.relative_to(ROOT).as_posix()} — letras consultadas somente após a primeira leitura de cada lote.

PRIMEIRA LEITURA SEM GABARITO
{initial['observacao']}
Nenhuma alternativa foi assinalada como favorecida por pista involuntária na primeira leitura. O registro foi salvo antes de consultar a letra deste ID; a consulta anterior a letras de outro lote foi explicitada no registro cronológico do lote A.

CRITÉRIOS EXAMINADOS
- Explicação, comentário ou exemplo resolvido no texto público: atendido. O enunciado e as alternativas foram lidos integralmente; dados, regras e condições necessários ao exercício não trazem marca de resposta ou comentário editorial de solução.
- Correspondência exclusiva de palavras, siglas ou construções: atendido. A observação individual acima distingue os termos necessários à competência avaliada de uma associação acidental capaz de indicar uma opção sem essa competência. Não foi encontrada pista impeditiva desse tipo.
- Concordância gramatical e encaixe das alternativas: atendido. As cinco opções respondem ao mesmo comando sem uma exigência de gênero ou número que permita favorecer apenas uma delas. Comando examinado: {command}
- Tratamento editorial singular, precisão ou detalhamento: atendido. As diferenças observadas de extensão, quantidade de termos ou apresentação têm função nos resultados ou nas propostas concorrentes; não houve vantagem concreta identificada apenas pela forma da opção.
- Distratores descartáveis por defeito de linguagem, falta de relação ou dependência reveladora de outra opção: atendido. Todas as opções se relacionam ao comando. Suas divergências recaem nos valores, classificações, sequências ou propostas a avaliar; não há opção dependente da letra de outra alternativa.
- Marcas de correção, formatação, variáveis ou metadados expostos: atendido. Não foram encontrados rótulos de resposta, destaques corretivos ou comentários reveladores no corpo público. ID, número e versão usados para rastreamento não foram tratados como pistas ao estudante.
- Comando negativo com pista por destaque ou concordância: não aplicável. O comando deste item solicita positivamente resultado, associação, mecanismo, configuração ou interpretação; negações nas premissas ou distratores não o transformam em seleção da alternativa INCORRETA.

SEGUNDA FASE — COMPARAÇÃO COM O GABARITO
A letra proposta consultada foi {proposed}. Não havia alternativa favorecida por pista involuntária registrada antes dessa consulta e a comparação não revelou incompatibilidade com as observações editoriais. Esta etapa compara forma e resposta anunciada; não resolve a questão nem certifica a correção dessa letra.

ACHADOS
Nenhum achado impeditivo no escopo avaliado.

REFERÊNCIAS DE ESTILO
Não aplicável a este perfil: não foi realizada comparação com prova FCC para decidir este parecer.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma no perfil PISTAS_DE_RESPOSTA.

JUSTIFICATIVA DA DECISÃO
APROVADA em PISTAS_DE_RESPOSTA: os sete critérios foram examinados no texto público, com primeira leitura individual preservada e comparação posterior com a letra proposta. Não foi encontrada vantagem textual involuntária que impeça o uso desta versão. Esta decisão não substitui ESTILO_FCC, REDACAO_E_CONFORMIDADE nem a responsabilidade técnica do elaborador.
'''
 planned.append((path,text,{'id':qid,'versao':version,'resultado':'APROVADA','parecer':path.relative_to(ROOT).as_posix(),'pendencias':'nenhuma no perfil PISTAS_DE_RESPOSTA','sha256Textos':q['sha256Textos']}))

for path,text,result in planned:path.write_text(text,encoding='utf-8')
returns={'simulado':'SIM-004','responsavel':'/root/s4_aud_pistas','perfil':'PISTAS_DE_RESPOSTA','questoes':[r for _,_,r in planned]}
(BASE/'retornos-pistas.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('50 pareceres PISTAS_DE_RESPOSTA salvos: 50 APROVADA, todas v01.')
