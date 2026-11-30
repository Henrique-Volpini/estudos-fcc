import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
NOTES=[
 'Os dois modelos, os valores de cancelActivity e o instante solicitado estão separados; as opções descrevem os dois efeitos pedidos sem referência ambígua.',
 'A ordem abrir/fragmento/fechar e a ausência de desvios estão expressas; todas as opções são sequências completas do mesmo tipo.',
 'Os conjuntos I–III estão numerados, com critérios de organização próprios; as cinco classificações respondem na mesma ordem.',
 'Os trabalhos I e II distinguem leitura de diff e execução; o comando solicita duas caracterizações, com opções paralelas.',
 'O objetivo de integração à organização está expresso, e todas as alternativas completam gramaticalmente o comando em que.',
 'Os conjuntos I e II e os grupos de fases são identificados; respectivamente remete sem dúvida à ordem dos dois conjuntos.',
 'Custos diretos, compartilhamento restrito a A/B, base de rateio e arredondamento estão delimitados; o comando pede uma única medida monetária.',
 'O programa e os literais estão legíveis, a versão é declarada e todas as opções têm três campos de saída comparáveis.',
 'A classe e o main estão completos para a leitura da tarefa; as cinco opções apresentam a mesma forma tamanho:booleano.',
 'A declaração do ambiente, a liberação normal e o ponto de observação da saída estão claros; opções são cadeias homogêneas.',
 'O literal com escape e os formatos de saída estão preservados; o comando pede uma saída, e as cinco opções são pares do mesmo tipo.',
 'Os parâmetros, a chamada e a concatenação de saída estão identificados; as alternativas apresentam três valores na mesma ordem.',
 'Given, When e resultado de negócio estão identificados; as cinco propostas têm forma de Then e respondem ao mesmo pedido.',
 'O contrato ainda não confirmado e o requisito de evidência independente estão explícitos; alternativas iniciam ações comparáveis.',
 'A tabela possui cabeçalho e linhas legíveis, e a consulta define a ordem observada; as opções são cinco sequências com o mesmo tamanho.',
 'As duas origens e as consultas I/II estão separadas; a palavra respectivamente fixa a correspondência dos pares numéricos.',
 'Os sete passos distinguem sessões, confirmações e nova transação; o comando indica exatamente os três passos de leitura a considerar.',
 'A definição da tabela e a execução isolada de cada alternativa estão expressas; cinco comandos SQL completos respondem à mesma pergunta.',
 'Dados da tabela, ambiente e bloco PL/SQL estão legíveis; o comando pede apenas o valor numérico exibido.',
 'A hierarquia e a ordem expandir/retornar estão identificadas; as exclusões de outras operações tornam o comando conceitual claro.',
 'O trecho TypeScript e as condições de emissão/execução estão separados; as opções são frases completas sobre compilação e comportamento.',
 'Montagem, commits, desmontagem e conclusão prévia dos efeitos estão explicitados; as cinco opções são sequências do mesmo registro.',
 'Dimensões, eixos e origem das coordenadas são identificados; cada opção apresenta os três topos e a esquerda comum solicitados.',
 'O contrato do cursor e a ausência de snapshot são dados públicos; inserções e ordem temporal estão delimitadas, com opções de pares de IDs.',
 'Leitura anterior, alteração concorrente e PUT condicionado estão separados; as opções combinam código de resposta e efeito sobre a alteração.',
 'As instâncias e as duas noções de comparação estão nominadas; as alternativas mantêm a ordem a/b, a/c e p1/p2.',
 'As exigências de sessão no servidor e atendimento por qualquer instância estão claras; as cinco opções propõem organizações completas.',
 'As necessidades dos três serviços e as duas instâncias de Auditoria estão distinguidas; o comportamento do intermediário delimita a tarefa.',
 'O orçamento, reservas, espera entre tentativas e inclusão da primeira tentativa estão explicitados; o comando pede quantidade máxima.',
 'D1, D2, tag e identidade do conteúdo homologado estão identificados; todas as opções completam o verbo deve com ações de publicação.',
 'Os quatro jobs e a alteração restrita a needs estão identificados; cinco configurações do mesmo campo respondem à tarefa.',
 'Capacidade ainda disponível e requisitos do novo Pod estão separados; o comando limita a análise aos dois recursos apresentados.',
 'Os descritores iniciais, o programa e as duas execuções independentes são identificados; as opções mantêm a ordem I/II e os destinos das linhas.',
 'A tabela de tradução possui rótulos de página e quadro, unidade de byte e origem dos quadros; pede-se um endereço físico decimal.',
 'Dados, cabeçalho, MTU, DF e condição do último fragmento estão apresentados; as opções têm quatro parcelas correspondentes ao comando.',
 'O cenário distingue estações, canal e PPDU; as opções são descrições completas de mecanismos, sem frase truncada.',
 'A orientação topo/fundo e a tabela de encaminhamento estão legíveis; cada opção informa pilha e interface no formato solicitado.',
 'Duração, precisão da varredura e contagens do ensaio estão explícitas; cada opção contém taxa e percentual na ordem pedida.',
 'Autenticidade, integridade e leitura da PDU são requisitos identificáveis; as opções descrevem configurações de nível e credenciais.',
 'Conjunto permitido de servidores e conexões internas indevidas estão delimitados; o comando solicita controles sobre destinos, e as opções são ações completas.',
 'Aplicativo, código, método S256 e etapa de troca são distinguidos; os nomes code_verifier/code_challenge são preservados nas opções.',
 'O destinatário e o objetivo de confidencialidade estão explícitos; as opções descrevem sequências para arquivo e chave, sem agente pronominal indefinido.',
 'Atividades de correlação e isolamento estão separadas; SOC, SIEM e EDR aparecem como agentes/recursos nominados em todas as opções.',
 'Horários, transações recuperadas e limites dos objetivos estão identificados; cada alternativa contém medidas e conclusão correspondentes.',
 'As interfaces I–III estão numeradas e a exclusão de gateways delimita a leitura; as alternativas são classificações na mesma ordem.',
 'Réplicas, limites inteiros e instante sem Pods em terminação estão explícitos; o comando delimita a condição enquanto o novo Pod não está disponível.',
 'Domínio inteiro, partições e regra de dois valores estão expressos; o comando pede conjunto mínimo para duas fronteiras, e todos os conjuntos têm quatro valores.',
 'Os quatro achados estão numerados e tratados como independentes; o comando pede quatro dimensões na ordem I–IV.',
 'O texto inglês está completo e o comando delimita a relação de contraste iniciada por Although; as alternativas são pares de fatos do texto.',
 'O texto inglês identifica relatório e checklist em frases separadas; o comando e as alternativas preservam a ordem dos dois agentes solicitados.'
]
public=[]
for filename in sorted((BASE/'v01').glob('publico-*.json')):
 public.extend(json.loads(filename.read_text(encoding='utf-8-sig')))
assert len(public)==len(NOTES)==50
assert [q['numero'] for q in public]==list(range(1,51))
assert all(set(q)=={'id','numero','versao','enunciado','alternativas'} for q in public)
result={'simulado':'SIM-004','responsavel':'/root/s4_aud_redacao','perfil':'REDACAO_E_CONFORMIDADE','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','data':'2026-11-30','declaracao':'Observações registradas após ler os cinco lotes públicos, antes de consultar letra, resolução, comentários ou fontes dos elaboradores. Não constituem aprovação formal final.','questoes':[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'observacao':note,'achadoImpeditivoInicial':None} for q,note in zip(public,NOTES)]}
target=BASE/'v01/primeiras-observacoes-redacao.json'
assert not target.exists()
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Primeira leitura das 50 registrada antes dos gabaritos.')
