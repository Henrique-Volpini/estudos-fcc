from pathlib import Path
from datetime import datetime, timezone, timedelta
import json

BASE=Path(__file__).resolve().parent
NOTES={
'BAN-DS-01-0017':'As cinco opções descrevem a natureza ou o efeito do refinamento. A atividade narrada contextualiza a alegação a avaliar; a opção que combina continuidade e seleção no Planning contém mais informações, mas responde às duas partes da controvérsia e não traz marca de correção ou concordância exclusiva.',
'BAN-DS-01-0018':'As cinco opções são pares de relações e direções, em forma paralela; ponto de extensão e reutilização obrigatória são dados de UML, sem resolver o sentido das setas nas alternativas.',
'BAN-DS-01-0019':'As opções trazem julgamento e razão. Os valores de tempo e as quantidades são dados do cálculo de atendimento ao requisito; nenhum percentual-alvo aparece destacado junto de uma alternativa.',
'BAN-DS-01-0020':'Os pares de nomes de práticas têm forma homogênea. A narrativa não emprega os rótulos programação em pares ou propriedade coletiva, que precisam ser associados às ações descritas.',
'BAN-DS-02-0013':'As alternativas são orientações sobre desenho/prioridades de governança. A mudança de contexto é a hipótese substantiva; a opção de reexame não possui forma singular que a identifique sem avaliar a ideia de fatores de desenho.',
'BAN-DS-02-0014':'Os documentos são caracterizados pelos participantes da relação, sem siglas no enunciado. As cinco opções trazem nomes e razões; o detalhamento da opção sobre cliente interno é pertinente ao objetivo e não uma marca exclusiva de resposta.',
'BAN-DS-02-0015':'Todas as opções combinam etapa do PDCA e justificativa. Há duas ocorrências de Plan, mas são justificativas diferentes e não denunciam a resposta. A comparação de resultado é o cenário a classificar.',
'BAN-DS-03-0029':'As saídas têm a mesma estrutura numérica/listas, sem comentários resolvidos no programa; o nome gerador descreve o objeto, não o momento de avaliação ou a alternativa.',
'BAN-DS-03-0030':'Cinco saídas textuais com separador comum; os métodos de String são dados do programa e não há rótulo de imutabilidade ou valor final no enunciado.',
'BAN-DS-03-0031':'Todas as opções apresentam três linhas com o mesmo separador convencional. ToList e as mutações não possuem comentário com a consequência; o julgamento depende da execução adiada/materialização.',
'BAN-DS-03-0032':'As cinco opções são trincas de números; a garantia de operações dentro do array elimina hipótese indefinida sem favorecer uma das trincas pela forma.',
'BAN-DS-03-0033':'As cinco opções são cadeias de três dígitos, sem diferença editorial; operadores == e === são o conteúdo que deve ser interpretado.',
'BAN-DS-03-0034':'O comando pede a implementação que viola um contrato e mantém a mesma gramática para todas as opções. Quatro opções preservam aspectos e uma acrescenta recusa: a oposição é substantiva ao objetivo contratual, sem comentário externo de correção, destaque seletivo ou inversão involuntária da negativa.',
'BAN-DS-03-0035':'As cinco opções descrevem origem e destinos do ramo hotfix. A proibição de incluir funcionalidades e a necessidade de integrar a correção são requisitos do fluxo; as diferenças são operacionais, sem marca textual de resposta.',
'BAN-DS-16-0009':'O texto em inglês é o próprio objeto de compreensão; as cinco opções em português são finalidades concorrentes. A correspondência do propósito exige compreender so that e a condição, não interpretar metadados ou expressão revelada em português.',
'BAN-DS-16-0010':'As cinco opções em português distribuem obrigação/recomendação/faculdade em estruturas comparáveis. As reformulações do texto inglês integram a compreensão solicitada; não são tradução explicativa adicionada ao comando.',
}
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
public={q['id']:q for f in (BASE/'v01').glob('publico-*.json') for q in json.loads(f.read_text(encoding='utf-8-sig'))}
rows=[]
for item in manifest['questoes']:
 if item['id'] in NOTES:
  rows.append({'id':item['id'],'versao':item['versao'],'sha256Textos':item['sha256Textos'],'publico':public[item['id']],'observacao':NOTES[item['id']],'alternativaFavorecida':None})
assert len(rows)==16
destination=BASE/'primeira-pistas-v01-16.json'
assert not destination.exists()
destination.write_text(json.dumps({'simulado':'SIM-005','responsavel':'/root/s5_aud_pistas','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','registradoEm':datetime.now(timezone(timedelta(hours=-3))).isoformat(),'questoes':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('16 primeiras leituras registradas; total 50 antes dos gabaritos.')
