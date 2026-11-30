import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
notes={
    'BAN-DS-04-0018':'Enunciado e alternativas mantêm a identificação de atributos, dependências e objetivo de decomposição. Não há frase truncada, negação de comando ou opção duplicada. A primeira leitura não acessou comentários da nova versão.',
    'BAN-DS-05-0011':'Comando passou a pedir o conteúdo completo da lista, construção que comporta listas com um ou vários pares sem discordância de número. HTML, condições e cinco opções continuam identificados e legíveis.',
    'BAN-DS-11-0012':'Cenário identifica três exposições e os ambientes. Cinco conjuntos de medidas têm forma paralela e respondem ao mesmo comando afirmativo; diferenças de conteúdo não foram julgadas tecnicamente.',
    'BAN-DS-12-0006':'Novo cenário delimita falhas persistentes de interpretação, consumidores saudáveis, ausência de dependência de ordem e recursos de limite/DLQ. Objetivos de continuidade, investigação e possível reprocessamento claros; opções são políticas completas.'}
public=json.loads((BASE/'v02/publico-revisadas.json').read_text(encoding='utf-8-sig'))
assert {q['id'] for q in public}==set(notes)
records=[{'id':q['id'],'numero':q['numero'],'versao':'v02','responsavel':'/root/aud_redacao','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','observacao':notes[q['id']],'defeitoImpeditivoObservado':False} for q in public]
target=BASE/'v02/primeiras-observacoes-redacao.json'
assert not target.exists()
target.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Quatro primeiras observações v02 registradas antes dos novos gabaritos.')
