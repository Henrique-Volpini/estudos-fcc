import json
from pathlib import Path
BASE=Path(__file__).resolve().parent
public=json.loads((BASE/'publico-revisadas.json').read_text(encoding='utf-8-sig'))
notes={
'BAN-DS-01-0013':'Releitura v02: comparação dos efeitos em dois modelos e cinco proposições paralelas. O comando continua apoiado no cenário e não apresenta novo desvio editorial.',
'BAN-DS-01-0014':'Releitura v02: interação textual completa, seguida de cinco sequências homogêneas de mensagens. Nenhuma dependência de figura ausente ou mudança pública de formato identificada.',
'BAN-DS-01-0015':'Releitura v02: I–III organizam os conjuntos e o comando solicita classificação na ordem. Cinco trios mantêm a mesma construção de correspondência.',
'BAN-DS-01-0016':'Releitura v02: atividades I/II identificadas e caracterização por pares. A delimitação da execução permanece integrada à descrição, com cinco respostas do mesmo tipo.',
'BAN-DS-02-0010':'Releitura v02: cenário de governança, orientação e cinco proposições institucionais. Mantido o registro formal e a relação das alternativas com o arranjo solicitado.',
'BAN-DS-02-0011':'Releitura v02: dois conjuntos de atividades e resposta em pares de grupos de fases, com ordem explicitada. Vocabulário e forma de apresentação permanecem uniformes.',
'BAN-DS-03-0022':'Releitura v02: código Python curto com versão e comando de saída; cinco sequências numéricas paralelas. Não foi identificado novo defeito de construção.',
'BAN-DS-03-0023':'Releitura v02: programa Java completo e saída candidata no formato número:booleano em todas as opções. A extensão do fragmento permanece funcional à leitura.',
'BAN-DS-03-0024':'Releitura v02: programa C# completo, hipótese de operação normal e cinco sequências de saída. Código e comando estão separados e legíveis.',
'BAN-DS-03-0025':'Releitura v02: fragmento C preserva literal e separador de saída; alternativas são pares numéricos. Nenhum tratamento editorial novo que altere a leitura do literal.',
'BAN-DS-03-0026':'Releitura v02: código PHP com valores iniciais e chamada, seguido de cinco triplas de saída. O formato continua integral e homogêneo.',
'BAN-DS-03-0027':'Releitura v02: cenário de negócio e pedido de formulação Then com cinco sentenças completas. O registro técnico e a comparação entre propostas permanecem claros.',
'BAN-DS-03-0028':'Releitura v02: cenário profissional de validação e cinco procedimentos propostos. Comando de evidência e alternativas seguem a mesma construção, sem mudança pública de objetivo.',
}
assert len(public)==13 and set(notes)=={q['id'] for q in public}
rows=[{'id':q['id'],'numero':q['numero'],'versao':'v02','responsavel':'/root/s4_aud_estilo','fase':'PRIMEIRA_LEITURA_V02_ANTES_DOS_NOVOS_GABARITOS','limite':'O auditor já examinou v01; esta releitura de v02 ocorreu antes dos novos comentários e referências, sem pretensão de apagar o conhecimento da versão anterior.','observacao':notes[q['id']]} for q in public]
target=BASE/'primeiras-observacoes-estilo.json';assert not target.exists()
target.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('13 primeiras releituras v02 registradas antes de novos gabaritos e referencias.')
