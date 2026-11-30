import json
from pathlib import Path
BASE=Path(__file__).resolve().parent
public=json.loads((BASE/'v02/publico-revisadas.json').read_text(encoding='utf-8-sig'))
notes={
1:'Nova leitura: os dois modelos, o disparo e os dois efeitos solicitados continuam identificados; as cinco opções completam o comando sem ambiguidade gramatical.',
2:'Nova leitura: a sequência e o fragmento estão apresentados em ordem, e cada alternativa fornece uma sequência completa comparável.',
3:'Nova leitura: I–III mantêm descrições separadas e ordem clara para a classificação; não há trecho truncado nem rótulo ausente.',
4:'Nova leitura: a descrição dos dois trabalhos e o comando respectivamente mantêm correspondência inequívoca com os pares de opções.',
5:'Nova leitura: a integração da gestão de riscos é o objetivo declarado e todas as frases completam de forma gramatical o arranjo solicitado.',
6:'Nova leitura: os conjuntos I/II e a ordem de agrupamentos solicitada continuam legíveis e identificados.',
8:'Nova leitura: programa, versão e chamada print estão legíveis; as cinco alternativas conservam o mesmo formato de três valores.',
9:'Nova leitura: a classe, seus métodos e o main estão apresentados; cada opção tem a estrutura tamanho:booleano solicitada.',
10:'Nova leitura: os recursos e a ordem de chamadas estão nomeados, com premissa de liberação normal e opções de cadeias completas.',
11:'Nova leitura: escapes e formatos de saída C foram preservados; o comando solicita um par de valores em todas as opções.',
12:'Nova leitura: parâmetros, chamada e concatenação PHP estão identificados; as alternativas apresentam triplas completas.',
13:'Nova leitura: contexto e evento BDD estão separados, e todas as opções têm formato de uma expectativa Then.',
14:'Nova leitura: o estado ainda não validado da sugestão e o pedido de evidência independente estão explícitos; as opções são ações completas e paralelas.'
}
assert len(public)==len(notes)==13
assert all(q['versao']=='v02' and set(q)=={'id','numero','versao','enunciado','alternativas'} for q in public)
record={'simulado':'SIM-004','responsavel':'/root/s4_aud_redacao','perfil':'REDACAO_E_CONFORMIDADE','fase':'PRIMEIRA_LEITURA_V02_SEM_NOVOS_GABARITOS','data':'2026-11-30','limite':'O auditor já conhece a análise anterior das v01; esta é uma nova leitura do texto público v02 antes de consultar os respectivos novos gabaritos, referências e respostas à revisão.','questoes':[{'id':q['id'],'numero':q['numero'],'versao':'v02','observacao':notes[q['numero']],'achadoImpeditivoInicial':None} for q in public]}
target=BASE/'v02/primeiras-observacoes-redacao.json'
assert not target.exists()
target.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('13 primeiras leituras v02 registradas antes dos novos gabaritos.')
