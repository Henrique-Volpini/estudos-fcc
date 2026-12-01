import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
observations={
 'BAN-DS-01-0017':'Cenário distingue a atividade durante a Sprint da afirmação do integrante; comando completivo e cinco frases compatíveis. Não há instruções internas expostas.',
 'BAN-DS-01-0018':'Nomes dos três casos de uso e notação origem → destino estão definidos; todas as opções apresentam duas relações na mesma ordem. Leitura do comando inequívoca.',
 'BAN-DS-01-0019':'Carga, ambiente, prazo, proporção e total de consultas são identificados; alternativas completam a avaliação do requisito e não há comando negativo.',
 'BAN-DS-01-0020':'Duas práticas são narradas em sequência; respectivamente estabelece a ordem dos pares e as alternativas preservam esse paralelismo.',
 'BAN-DS-02-0013':'A mudança de contexto e a proposta do gestor estão identificadas; comando pede orientação sobre fatores de desenho. Cinco ações redigidas no infinitivo.',
 'BAN-DS-02-0014':'O papel da área de negócios, das equipes de TI e a inexistência de fornecedor externo estão explicitados; respectivamente ordena os dois documentos.',
 'BAN-DS-02-0015':'Meta, piloto e comparação são apresentados na sequência temporal; comando seleciona uma etapa do PDCA e todas as opções nomeiam uma etapa seguida de explicação.',
 'BAN-DS-03-0029':'Programa com versão Python declarada e linhas preservadas; comando pede saída, e as opções são saídas com estrutura homogênea.',
 'BAN-DS-03-0030':'Classe, método e chamada de impressão aparecem completos; Java 17 identificado; as cinco opções correspondem ao mesmo tipo de saída textual.',
 'BAN-DS-03-0031':'Versões C# e .NET declaradas; programa legível; a convenção / separando linhas está explicada antes das alternativas.',
 'BAN-DS-03-0032':'Código C11 com includes e main; a hipótese de operações dentro do array está escrita; opções em três valores, conforme a impressão.',
 'BAN-DS-03-0033':'PHP 8.3 declarado; código e três expressões de impressão preservados; alternativas são sequências de três caracteres sem comentários misturados.',
 'BAN-DS-03-0034':'Contrato, domínio de valores e ausência de restrições adicionais estão descritos. O comando pede a implementação que viola esse contrato, sem dupla negação.',
 'BAN-DS-03-0035':'Ramos permanentes, estado de produção, funcionalidades pendentes e ausência de release estão delimitados. Todas as opções tratam origem e reintegração do hotfix.',
 'BAN-DS-04-0025':'Esquemas, dados incluindo NULL e duas consultas numeradas estão presentes; respectivamente define a ordem dos dois conjuntos de resultados.',
 'BAN-DS-04-0026':'Tabela textual e janela SQL são legíveis; ordem de apresentação definida por ORDER BY id. Cinco sequências de cinco valores atendem ao formato pedido.',
 'BAN-DS-04-0027':'DDL, estado inicial e hipótese de avaliação isolada aparecem antes do comando; cada alternativa contém um INSERT único.',
 'BAN-DS-04-0028':'Tabela, bloco DO e instante anterior ao RAISE NOTICE são identificados. Alternativas dizem respeito ao mesmo par de variáveis.',
 'BAN-DS-04-0029':'Ambiente Oracle 19c e condição de execução sem erros estão explícitos; parâmetros locais e ordem das chamadas legíveis; alternativas preservam o par solicitado.',
 'BAN-DS-04-0030':'Grão, contas, datas, objetivo de saldo em uma data e exclusão de média/movimentação estão descritos; alternativas associam número à interpretação da medida.',
 'BAN-DS-05-0021':'Versão ECMAScript 2023 e execução síncrona delimitadas; código completo para a tarefa e comando explícito sobre a e b, com cinco pares de valores.',
 'BAN-DS-05-0022':'Eixos, ausência de interferências e regras de grade estão definidos; comando pede área delimitada e mantém unidade pixels CSS e ordem largura/altura.',
 'BAN-DS-05-0023':'Versão OpenAPI 3.0.3 declarada e schema em linhas indentadas; o comando seleciona um corpo JSON, com cinco objetos legíveis.',
 'BAN-DS-05-0024':'Três casos numerados, critério/nível/versão indicados e exceções delimitadas. APENAS está destacado, com cinco combinações paralelas de casos.',
 'BAN-DS-05-0025':'Importação de ref/computed, versão Vue 3, sincronismo e ausência de efeitos colaterais explicitados. Cada alternativa apresenta a mesma sequência e interpretação da última leitura.',
 'BAN-DS-06-0017':'Uma interação, contrato estável, dois adaptadores iniciais e um adicional delimitados. Comando pede dois quantitativos na ordem portas/implementações.',
 'BAN-DS-06-0018':'Instantes de entrega, processamento independente e durações estão descritos sem referência temporal ambígua. As alternativas tratam comportamento da mesma execução.',
 'BAN-DS-06-0019':'Política de transição do circuit breaker é explícita; três instantes solicitados em sequência e todas as alternativas contêm três estados.',
 'BAN-DS-06-0020':'Reserva e liquidação são distinguidas dentro de um contexto; o problema de tradução entre reuniões/código/testes é narrado e as opções descrevem ações da equipe.',
 'BAN-DS-07-0013':'Política, conta signatária diferente e vínculo da atestação são explicitados; as alternativas são decisões com justificativas, sem comando contraditório.',
 'BAN-DS-07-0014':'Container, volume, montagem, remoção e reutilização têm nomes consistentes; hipóteses de preservação estão presentes e o comando completivo se encaixa nas cinco opções.',
 'BAN-DS-07-0015':'Cadeia A–B–C, trace e spans são definidos; o comando pede ação dos serviços para correlação e as alternativas são formas de identificar/agrupar operações.',
 'BAN-DS-08-0009':'Atualização não atômica e semântica de wait/post definidas; as cinco configurações indicam valor inicial e posição das operações, com redação paralela.',
 'BAN-DS-08-0010':'Domínio, objetos de computador, OU e versão Windows Server declarados; exceções que interfeririam no escopo são explicitamente afastadas. Opções indicam vinculação e configuração.',
 'BAN-DS-09-0013':'Endereço original está isolado e legível; comando exige simultaneamente validade sintática e identidade do endereço, sem exigir formato canônico.',
 'BAN-DS-09-0014':'Portas, VLAN, tabela inicial, origem/destino de cada quadro e ausência de outras alterações são identificados; ordem dos dois conjuntos de saídas inequívoca.',
 'BAN-DS-09-0015':'Caminhos/custos, sentido, área, convergência e limite de próximos saltos definidos; opções preservam a estrutura próximos saltos/custo.',
 'BAN-DS-10-0009':'Redação e comando de associação são claros; SIP/RTP e mensagens estão legíveis. A relação já exposta na primeira frase merece o perfil de pistas, sem prejudicar a identificação formal da tarefa.',
 'BAN-DS-10-0010':'Fluxo externo–servidor–aplicações e forma de acesso dos clientes estão delimitados; cinco papéis de servidor com descrições comparáveis, sem instrução interna.',
 'BAN-DS-11-0017':'Usuários, papéis, permissões e ausência de hierarquia/cache/exceções identificados; comando restringe consequência às novas autorizações.',
 'BAN-DS-11-0018':'F, S e F2 são nomeados distintamente; transformação LF/CRLF e hipótese sobre bytes/normalização explicitadas. Comando completa verificação e as opções usam sucesso/falha com causa.',
 'BAN-DS-11-0019':'Contexto de falha de uma barreira e permanência da estratégia são identificados; as cinco decisões relacionam controles e resposta sem instrução contraditória.',
 'BAN-DS-11-0020':'Nonce enviado/recebido identificados por N1/N2, com demais verificações e sessão delimitadas. Comando pede conduta do cliente para vinculação da resposta.',
 'BAN-DS-12-0009':'Ações I e II distinguem tamanho e quantidade; configuração original/final explicitada. Respectivamente ordena as duas classificações.',
 'BAN-DS-12-0010':'Contrato delimita atribuições de provedor/instituição; proposta de equipe é atribuída ao personagem. Cinco respostas completam o que a instituição deve fazer.',
 'BAN-DS-13-0005':'Ramo selecionado, commit local/remoto, ancestralidade e refspec são declarados; comando restringe operação a fetch e pede os dois destinos na ordem estabelecida.',
 'BAN-DS-14-0005':'Pseudocódigo numerado e denominadores das duas métricas explicitados; teste único identificado, sem ambiguidade de quais linhas contam como instruções.',
 'BAN-DS-15-0005':'Política define as atribuições dos dois papéis para este cenário; a mudança proposta e ausência de aprovação estão identificadas. Comando solicita encaminhamento conforme essa distribuição.',
 'BAN-DS-16-0009':'Texto em inglês autoral e comando em português claramente separados; referente pacote anterior é explícito e as opções apresentam finalidades em forma paralela.',
 'BAN-DS-16-0010':'Texto em inglês distingue orientações e o comando em português pede aderência a elas; cinco alternativas são frases completas comparáveis, sem solicitar tradução indevida.',
}
destination=BASE/'primeira-redacao-v01.json'
previous=json.loads(destination.read_text(encoding='utf-8')) if destination.exists() else {}
for qid, observation in observations.items():
 previous.setdefault(qid, {'versao':'v01','observacao':observation,'fase':'Leitura de enunciado e alternativas, antes do gabarito e controle.'})
destination.write_text(json.dumps(previous,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(previous)} primeiras leituras registradas.')
