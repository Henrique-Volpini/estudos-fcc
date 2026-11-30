import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
NOTES={
1:'Cenário de refatoração distingue preservação de comportamento e mudança funcional; comando afirmativo e cinco ações completas.',
2:'Objetos a1/a2 e sequência de operações identificados; Dossie é identificador do modelo, sem correção ortográfica aplicável.',
3:'Cenário low-code identifica atores e integração; comando de responsabilidades claro, alternativas respondem ao mesmo pedido.',
4:'Ambiguidade de domínio é o objeto explícito do exercício; solicita registro do dicionário, com alternativas de estrutura comparável.',
5:'Horizonte de quatro anos, unidade monetária e capacitação já incluída declarados; nenhuma instrução conflitante.',
6:'Tabela custo/pontos legível; regra de seleção, orçamento e indivisibilidade delimitados, comando singular.',
7:'Três públicos e suas necessidades nomeados; pedido de conduta de comunicação compreensível, sem referências pronominais indefinidas.',
8:'Código Python indentado e versão identificada; solicita valor exibido, opções no formato de listas.',
9:'Programa Java completo e formatado; condições de execução e pedido de saída explícitos, opções na mesma notação.',
10:'Programa C# com interfaces e classes identificado; comando de saída admite opção que alega não compilação, sem frase truncada.',
11:'Programa C11 e fluxo de repetição legíveis; saída pedida como par separado por dois-pontos, alternativas comparáveis.',
12:'Código PHP e versão delimitados; alternativas são textos exibidos com separadores preservados.',
13:'Dependência atual e objetivo de reorganização explícitos; cinco propostas completas relacionadas ao mesmo módulo.',
14:'Datas anteriores, iguais e posteriores delimitam cenário de teste; comando pede isolamento da dependência, sem dupla instrução.',
15:'Tabela de movimento, consulta e ordenação completos; alternativas apresentam linhas retornadas com mesma notação.',
16:'Dados de cliente/pagamento e consulta correlacionada identificados; comando pede valores e preserva distinção textual de multiplicidade.',
17:'CTE recursiva formatada, hierarquia sem ciclos e par solicitado explícitos; alternativas em ordem quantidade/nível.',
18:'Bloco PL/SQL com subbloco e tratamento legíveis; estado inicial e DBMS_OUTPUT habilitado informados.',
19:'DDL, linhas iniciais e exclusão identificados; pedido de contagens na ordem equipe/tarefa inequívoco.',
20:'Atributos, chave e dependências funcionais apresentados; comando restringe decomposição sem novos atributos e com vínculo preservado.',
21:'Formulário HTML mantém atributos significativos; ação do usuário e ausência de scripts delimitadas; alternativas em pares nome/valor.',
22:'Grid Bootstrap com classes completas e larguras de viewport explícitas; tripla de quantidades solicitada na ordem indicada.',
23:'Módulo Node.js inclui importação e await; erro ENOENT dado como premissa; alternativas descrevem comportamento do programa.',
24:'Objetivo de associação explícita por label/for delimitado; cinco fragmentos completos e legíveis, IDs sem duplicação declarados.',
25:'XML bem delimitado e dois alvos da pergunta identificados; alternativas na ordem namespace do elemento/atributo.',
26:'Raiz, itens e limite do agregado identificados; comando pede organização que preserve responsabilidade, alternativas paralelas.',
27:'Fila, transação e momento de falha descritos; comando pede impedir segundo efeito, mantendo reentrega. Sem problema de linguagem.',
28:'Política de três camadas fechadas é explícita; solicita fluxo de chamadas diretas com nomes e setas consistentes.',
29:'Etapas numeradas, falha definitiva e regra de liberação identificadas; pedido de atuação da saga claro.',
30:'Estado aprovado versus alteração direta distinguidos; pedido de tratamento de divergência inequívoco.',
31:'Dockerfile e hipóteses de cache apresentados; pronome instrução posterior remete claramente ao RUN após COPY src/.',
32:'Critérios de erro/latência e regra de decisão expressos; dados das duas versões claramente separados, sem comando negativo.',
33:'Ordem inicial, quantum, CPU, custo e retorno à fila informados; pedido de instantes em ordem P/Q/R explícito.',
34:'Duas alternativas de isolamento e exclusão de hipervisor para containers delimitadas; pergunta sobre kernel clara.',
35:'Endereços, rota e ausência de ARP especificados; pergunta distingue primeiro quadro de dados e datagrama final.',
36:'Sequência inicial, tamanhos e exclusão de SYN/FIN declarados; solicita campo específico sem ambiguidade textual.',
37:'Aplicação e capacidades de buffer descritas; pergunta circunscrita ao serviço UDP, alternativas com afirmações completas.',
38:'Configurações I/II com comportamentos distintos identificadas; comando pede classificação na mesma ordem.',
39:'Dois serviços de e-mail descritos separadamente; alternativas são pares de protocolos na ordem solicitada.',
40:'Cenário delimita camada do firewall e acesso ao HTTP decifrado; comando de acréscimo de controle explícito.',
41:'Política e alteração de postura do dispositivo delimitadas; pergunta de decisão clara, alternativas gramaticalmente completas.',
42:'Posições e capacidades dos sensores X/Y explícitas; comando limitado às instalações descritas, sem pressuposto linguístico oculto.',
43:'Exposições de configuração listadas e objetivo de redução direta indicado; cinco ações completas, sem instrução interna.',
44:'Iniciativas I/II descritas e classificação solicitada na mesma ordem; termos técnicos preservados.',
45:'Contrato de entrega e falha descritos; pedido de prevenção de segunda cobrança claro. Observação de coordenação: objetivo semelhante ao número 27, fora do defeito formal desta questão.',
46:'Histórico A—B—C, commit alvo, estado limpo e preservação exigida explícitos; alternativas são comandos Git.',
47:'Serviços, campo, unidade e objetivo de evidência de integração delimitados; cobrança de teste distingue-se de cobrança real na redação.',
48:'Mecanismos I/II/III têm sujeitos e funções identificáveis; comando e alternativas preservam ordem tripla.',
49:'Texto inglês e comando português coerentes; negação se não selecionar é condição do caso, não pedido de alternativa INCORRETA.',
50:'Texto inglês oferece contexto do verbo; comando pede significado contextual e alternativas completam a mesma expressão.'}

public=[]
for path in sorted((BASE/'v01').glob('publico-*.json')):
    public.extend(json.loads(path.read_text(encoding='utf-8-sig')))
assert len(public)==50 and len({q['id'] for q in public})==50
records=[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'responsavel':'/root/aud_redacao','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','observacao':NOTES[q['numero']],'defeitoImpeditivoObservado':False} for q in public]
target=BASE/'v01'/'primeiras-observacoes-redacao.json'
assert not target.exists()
target.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('50 observações iniciais de redação registradas antes de consulta ao gabarito.')
