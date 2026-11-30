import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[6]
PLAN = json.loads((BASE / 'plano.json').read_text(encoding='utf-8'))
OWNER = '/root/elab_a'
DATE = '2026-11-30'
FCC_FILE = 'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL = 'https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
EN_URL = 'https://www.qconcursos.com/questoes-de-concursos/provas/fcc-2009-trt-7-regiao-ce-analista-judiciario-tecnologia-da-informacao/questoes?discipline_ids%5B%5D=16'
QUESTIONS = {}

def src(title, url, where):
    return {'titulo': title, 'url': url, 'localizador': where + ' Consulta efetiva em 30/11/2026.'}

def style(number, page, trait, application):
    return {'orgao':'Tribunal Regional do Trabalho da 4ª Região',
        'cargo':'Analista Judiciário — Tecnologia da Informação', 'ano':2022,
        'caderno':'A14, Tipo 001','questao':number,'pagina':page,
        'origem':FCC_FILE + '; cópia secundária do PDF: ' + FCC_URL,
        'caracteristicaAplicada':trait + ' Aplicação autoral: ' + application,
        'limites':'Exemplo editorial localizado, sem afirmação de frequência; a referência não fundamenta a resposta técnica e a cópia não é apresentada como download oficial da FCC.'}

def english_style(qid, trait):
    return {'orgao':'Tribunal Regional do Trabalho da 7ª Região',
        'cargo':'Analista Judiciário — Tecnologia da Informação','ano':2009,
        'caderno':'não disponível no acervo consultado','questao':qid,'pagina':'não disponível no acervo consultado',
        'origem':EN_URL + '; nota local: Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt',
        'caracteristicaAplicada':trait,
        'limites':'Identificador do acervo Qconcursos; não se confunde com numeração original. Exemplos reais de comando e alternativas consultados em 30/11/2026; nenhum texto ou alternativa foi reproduzido.'}

def add(code, index, enunciado, alts, answer, resolution, comments, sources, references, scope, difficulty='média', objective=None):
    task=next(t for t in PLAN['elaboradores'] if t['codigo']==code)
    qid=task['ids'][index]
    pq=next(q for q in PLAN['questoes'] if q['id']==qid)
    assert len(alts)==len(comments)==5
    q={'id':qid,'numero':pq['numero'],'materia':task['materia'],'topico':task['topicos'][index],
       'versao':'v01','enunciado':enunciado,'alternativas':dict(zip('ABCDE',alts)),
       'gabarito':answer,'resolucao':resolution,'justificativas':dict(zip('ABCDE',comments)),
       'fontes':sources,'autor':OWNER,'dificuldadeEstimada':difficulty,
       'verificacoes':['Documental: consulta das fontes primárias e dos exemplos FCC indicados; versões e localizadores registrados.',
          'Analítica: resolução integral do cenário e análise das cinco alternativas; verificada resposta única nas condições expressas.',
          'Editorial: comparação com os tópicos e enunciados de SIM-001 e SIM-002 no histórico do acompanhamento; recorte autoral distinto. Não houve execução de código.'],
       'referenciasEstilo':references,'topicoConteudo':scope,'objetivo':objective or task['topicos'][index]}
    for ref in references:
        if ref['ano']==2022:
            q['fontes'].append({'titulo':'FCC — TRT4/2022, Analista Judiciário — TI, A14 Tipo 001',
                'url':FCC_URL,'arquivo':FCC_FILE,'localizador':f"{FCC_FILE}, questão {ref['questao']}, página {ref['pagina']}. {ref['caracteristicaAplicada']} Somente fundamentação editorial; consulta em 30/11/2026."})
        else:
            q['fontes'].append({'titulo':'FCC — TRT7/2009, Analista Judiciário — TI, acervo Qconcursos',
                'url':EN_URL,'localizador':f"Questão do acervo {ref['questao']}; caderno e página originais indisponíveis. {ref['caracteristicaAplicada']} Consulta efetiva em 30/11/2026. Nota: Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt."})
    QUESTIONS.setdefault(code,[]).append(q)

add('01',0,
    'Uma equipe que adota XP precisa reduzir a duplicação em duas rotinas de cálculo de tarifas. As regras vigentes e os resultados públicos das rotinas devem ser preservados. Antes da alteração, a suíte automatizada de regressão passa integralmente.\n\nA conduta compatível com a refatoração nesse contexto é',
    ['incluir a nova política de tarifas na extração do método e comparar os resultados apenas após a entrega da nova funcionalidade.',
     'reescrever as duas rotinas em um único passo e usar a redução de linhas como critério suficiente para aceitar a alteração.',
     'alterar os resultados esperados dos testes a cada mudança do código, mantendo a aprovação da suíte como objetivo principal.',
     'extrair o comportamento comum em passos pequenos e executar a suíte entre as alterações, investigando mudanças de resultado.',
     'preservar o código de produção e remover os casos de teste duplicados, considerando a limpeza da suíte equivalente à das rotinas.'],
    'D',
    'A mudança solicitada é estrutural: reduzir duplicação sem alterar o comportamento público. Pequenas transformações, acompanhadas da suíte existente, permitem detectar regressões e localizar a alteração que as introduziu. A aprovação dos testes fornece evidência limitada aos casos cobertos, sem provar ausência de defeitos. Incluir uma regra nova muda o objetivo; ajustar oráculos apenas para acompanhar o código elimina a proteção esperada.',
    ['Não atende: introduzir política nova altera comportamento, enquanto a tarefa delimita uma mudança estrutural com regras preservadas.',
     'Não atende: menos linhas não demonstram preservação de comportamento, e uma reescrita ampla dificulta localizar regressões.',
     'Não atende: o resultado esperado deve representar a regra vigente; modificá-lo para acomodar cada alteração pode ocultar regressões.',
     'Atende: os passos pequenos e a reexecução da suíte apoiam a preservação do comportamento durante a redução de duplicação.',
     'Não atende: limpar testes pode ser útil, mas não remove a duplicação das rotinas de produção solicitada no cenário.'],
    [src('Martin Fowler — Refactoring','https://refactoring.com/','Definição inicial e seção Automated tools are helpful, but not essential: transformações pequenas com preservação de comportamento e testes frequentes.'),
     src('Agile Alliance — Refactoring','https://agilealliance.org/glossary/refactoring/','What is Refactoring?; Common Pitfalls; Origins: salvaguardas de regressão e relação histórica com XP.')],
    [style(48,11,'Cenário de prática de engenharia com características delimitadas e cinco alternativas comparáveis.','selecionar a conduta que preserva o propósito da prática, em vez de identificar uma ferramenta por memorização.')],
    'métodos ágeis (Scrum, Kanban, XP e similares);')

add('01',1,
    'Em um modelo UML 2.5, Dossie é o todo em uma composição com objetos do tipo Anexo. Um objeto Anexo pode ser destacado do seu Dossie antes da exclusão deste, e as demais restrições do modelo permitem que o objeto destacado permaneça existente.\n\nConsidere a sequência: o objeto a1 é destacado de d1; a2 continua como parte de d1; d1 é excluído. Não ocorrem outras operações de exclusão. De acordo com a semântica da composição,',
    ['a1 e a2 são excluídos com d1, pois qualquer vínculo de composição anterior torna permanente a dependência de existência.',
     'a2 é excluído com d1, enquanto a1 não é excluído por essa operação, pois já havia sido removido da composição.',
     'a1 é excluído com d1, enquanto a2 permanece existente, pois somente partes destacadas participam da exclusão em cascata.',
     'a1 e a2 permanecem existentes, pois a composição restringe apenas a navegação entre as classes relacionadas.',
     'a2 só é excluído com d1 se também pertencer, nesse instante, a outro Dossie por uma segunda composição.'],
    'B',
    'Na composição, uma parte pertence a no máximo um todo composto por vez. Ao excluir o todo, suas partes ainda pertencentes à composição são excluídas. A UML admite retirar uma parte antes dessa exclusão; sob a permissão expressa do cenário, a1 escapa desse efeito. Já a2 continua parte de d1 e acompanha sua exclusão. Não se presume que a parte destacada precise ser apagada ou associada a outro todo.',
    ['Não atende: a regra se aplica às partes que ainda integram o todo; o vínculo passado não basta para excluir a1.',
     'Atende: a2 ainda é parte de d1 e é excluído com ele; a1 foi destacado sob condições que permitem sua continuidade.',
     'Não atende: inverte o efeito da exclusão: a parte ainda composta é a2, não a1.',
     'Não atende: composição tem semântica de todo e parte, incluindo o efeito da exclusão; não se limita à navegabilidade.',
     'Não atende: a2 não pode ser parte de dois todos compostos simultaneamente; a exclusão com d1 não depende de outro vínculo.'],
    [src('OMG — Unified Modeling Language, versão 2.5, março de 2015','https://www.omg.org/spec/UML/2.5/PDF','Seção 9.5.3, página impressa 110 (página 152 do PDF): composite aggregation, exclusão das partes e nota sobre retirada anterior de uma parte.')],
    [style(32,8,'Contexto técnico seguido de alternativas declarativas sobre o comportamento de um mecanismo.','avaliar o efeito de uma sequência explícita sobre objetos de um modelo UML.')],
    'UML 2.5;',difficulty='difícil')

add('01',2,
    'Uma área de negócio criou, em plataforma low-code, um aplicativo de aprovação de reembolsos. As telas e os fluxos foram construídos visualmente; a integração com o cadastro corporativo utiliza um conector desenvolvido em código por uma equipe técnica. A aplicação será disponibilizada a outros departamentos e tratará dados com acesso restrito.\n\nQuanto às responsabilidades nesse desenvolvimento, é adequado',
    ['definir responsáveis pelas regras e pela manutenção da solução, incluindo revisão de permissões, integrações e critérios de publicação.',
     'transferir à equipe do conector a responsabilidade por todas as regras de negócio, pois ela escreveu o único código textual da solução.',
     'considerar a publicação uma atribuição exclusiva dos criadores das telas, dispensando a participação dos responsáveis pelos dados.',
     'tratar a revisão de acessos como uma característica do conector, pois componentes visuais não precisam integrar o processo de avaliação.',
     'classificar a solução como desenvolvimento convencional após a criação do conector, encerrando a participação dos usuários de negócio.'],
    'A',
    'O uso de componentes visuais não elimina a gestão da solução durante seu ciclo de vida. Uma aplicação pode combinar trabalho de usuários de negócio e extensões técnicas; essa combinação requer atribuições claras e controles de publicação e acesso. O cenário não atribui a um único grupo todas as regras nem autoriza excluir os responsáveis pelos dados. A orientação de Power Platform é usada como exemplo documentado de governança de low-code, sem impor um produto ao enunciado.',
    ['Atende: integra a autoria visual e a extensão técnica a uma definição de responsabilidades e a controles de publicação e acesso.',
     'Não atende: escrever o conector não torna a equipe técnica responsável por definir todas as regras de reembolso da área.',
     'Não atende: a ampliação do público e os dados restritos exigem coordenação; criar telas não concede autoridade exclusiva de publicação.',
     'Não atende: permissões e exposição de dados também dependem do aplicativo e dos fluxos, além do conector.',
     'Não atende: uma extensão em código não elimina o caráter low-code nem torna dispensável a contribuição dos usuários de negócio.'],
    [src('Microsoft — Define roles and responsibilities, Power Platform adoption guidance','https://learn.microsoft.com/en-us/power-platform/guidance/adoption/roles','Introdução; Goal clarity; Role clarity e tabela de funções: responsabilidades, governança e colaboração com citizen makers.')],
    [style(32,8,'Cenário de TI com comando único e cinco afirmações no mesmo nível de análise.','comparar atribuições de responsabilidade numa solução visual com extensão técnica.')],
    'desenvolvimento low-code e no-code;')

add('01',3,
    'Duas equipes recebem a mesma coluna prazo em um arquivo de integração. Uma interpreta o valor 15 como quinze dias corridos; a outra, como quinze dias úteis. O arquivo contém números inteiros e o problema não decorre de falha de transmissão.\n\nPara documentar o atributo e evitar essa divergência de interpretação, o registro mais adequado no dicionário de dados é',
    ['nome: prazo; tipo: inteiro; tamanho: quatro dígitos; exemplo: 15; responsável técnico: equipe de integração.',
     'nome: prazo; origem: sistema de contratos; destino: portal de consulta; horário de envio: 22 horas; exemplo: 15.',
     'nome: prazo; tipo: inteiro; intervalo observado: de 1 a 90; média histórica: 18; total de registros: 2.000.',
     'nome: prazo; tipo: inteiro; valor padrão: 15; forma de exibição: alinhamento à direita; separador de campos: ponto e vírgula.',
     'nome: prazo; significado: quantidade de dias corridos após a emissão; unidade: dia corrido; domínio: inteiros não negativos; nulo: não permitido.'],
    'E',
    'A divergência é semântica, não de representação numérica ou transporte. O registro E identifica o evento de referência, a unidade e o significado do atributo, além de explicitar domínio e nulidade. Os demais registros trazem metadados úteis para outras finalidades, mas não esclarecem a contagem de dias corridos ou úteis. O exemplo não pretende impor uma estrutura única de dicionário; seleciona o registro que resolve a ambiguidade informada.',
    ['Não atende: tipo, tamanho e exemplo não estabelecem se a contagem usa dias corridos ou úteis.',
     'Não atende: origem, destino e horário descrevem a integração, sem definir o significado da quantidade transmitida.',
     'Não atende: estatísticas dos valores observados não definem unidade nem regra de contagem.',
     'Não atende: valor padrão e apresentação não esclarecem a unidade temporal nem o marco da contagem.',
     'Atende: a definição inclui dias corridos e o marco de emissão, resolvendo diretamente as interpretações divergentes.'],
    [src('W3C — Metadata Vocabulary for Tabular Data, Recommendation de 17/12/2015','https://www.w3.org/TR/tabular-metadata/','Introdução; seções 5.6 Columns, 5.7 Inherited Properties e 5.11 Datatypes: descrição, tipo e restrições como metadados interpretativos.'),
     src('Government Data Quality Hub — The Government Data Quality Framework: guidance','https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework-guidance','Seção Metadata: importância da informação sobre estrutura, conteúdo e processos para interpretar os dados.')],
    [style(32,8,'Contexto delimitado e alternativas que descrevem propriedades comparáveis.','contrastar cinco registros documentais de um atributo, com um único problema semântico a solucionar.')],
    'boas práticas de documentação técnica, dicionário de dados e rastreabilidade de requisitos;')

add('02',0,
    'Uma entidade calcula o custo total de propriedade (TCO) bruto de uma solução de TI por quatro anos. Para esse exercício, incluem-se aquisição, operação e encerramento, sem desconto a valor presente, tributos adicionais ou receitas de alienação. Os valores, em milhares de reais, são:\n\n• contrato inicial de licença e implantação: 72, já incluindo 8 de capacitação;\n• operação e suporte: 9 por ano, durante os quatro anos;\n• atualização extraordinária no terceiro ano: 11, não incluída no suporte;\n• migração de saída: 6, ao final do quarto ano;\n• descarte seguro: 2, ao final do quarto ano.\n\nSem contar uma mesma despesa duas vezes, o TCO informado é de',
    ['R$ 116 mil.','R$ 119 mil.','R$ 127 mil.','R$ 135 mil.','R$ 118 mil.'],
    'C',
    'A operação acumulada é 4 × 9 = 36. Somando as despesas independentes: 72 + 36 + 11 + 6 + 2 = 127, em milhares de reais. Os 8 de capacitação já integram os 72 do contrato e não são adicionados outra vez. Os custos finais pertencem ao horizonte e ao escopo expressos. Trata-se de soma bruta de custos, sem aplicação de ROI ou desconto financeiro.',
    ['Não atende: 116 resulta de omitir a atualização extraordinária de 11.',
     'Não atende: 119 resulta de excluir os 8 de encerramento, formados por migração e descarte.',
     'Atende: 72 + (4 × 9) + 11 + 6 + 2 = 127 mil, sem duplicar a capacitação.',
     'Não atende: 135 adiciona novamente os 8 de capacitação que já estavam no contrato inicial.',
     'Não atende: 118 corresponde à operação por três anos, omitindo uma das quatro parcelas anuais de 9.'],
    [src('Defense Security Cooperation Agency — Life Cycle Cost, DSCA Manual 5105.38-M','https://samm.dsca.mil/glossary/life-cycle-cost','Definition: custos de aquisição e propriedade durante a vida útil, incluindo suporte e descarte quando aplicável. Fundamentação conceitual do ciclo de custos; valores e escopo bruto são definidos no próprio exercício.'),
     src('U.S. Department of State — 5 FAM 910, IT Acquisition Policies','https://fam.state.gov/FAM/05FAM/05FAM0910.html','Seções 912.1 e 914.1: ciclo de vida de TI, custos totais de operação e consideração do custo de propriedade e de mudança de fornecedor. Não é regra jurídica aplicável ao concurso.')],
    [style(57,13,'Contexto técnico seguido de comando para identificar valor e cinco alternativas numéricas.','dados financeiros fictícios completamente explicitados e seleção de total único.')],
    'gestão financeira de TI (TCO, ROI, CAPEX, OPEX e FinOps);')

add('02',1,
    'Um comitê selecionará iniciativas de um portfólio digital usando exclusivamente a regra de decisão aprovada a seguir: maximizar a soma dos pontos de contribuição estratégica, respeitando orçamento total de 5 unidades. As iniciativas são indivisíveis, não têm dependências entre si e seus pontos são aditivos. Não há outros custos ou restrições.\n\nIniciativa | Custo | Pontos\nAlfa | 4 | 8\nBeta | 3 | 5\nGama | 2 | 4\n\nA seleção que atende à regra definida é',
    ['Alfa, isoladamente.','Alfa e Beta.','Alfa e Gama.','Beta e Gama.','Gama, isoladamente.'],
    'D',
    'Alfa oferece a maior pontuação individual, mas o problema exige avaliar o conjunto viável. Alfa sozinha custa 4 e produz 8 pontos. Beta e Gama custam 3 + 2 = 5 e produzem 5 + 4 = 9 pontos. As combinações de Alfa com Beta ou Gama excedem o orçamento. Beta isolada produz 5 e Gama isolada produz 4, inferiores a 9. Logo Beta e Gama formam o conjunto ótimo sob a regra local declarada, que não é apresentada como regra universal de portfólio.',
    ['Não atende: embora viável e a melhor iniciativa isolada, Alfa rende 8 pontos, abaixo dos 9 de Beta e Gama.',
     'Não atende: custo 4 + 3 = 7, superior ao teto de 5.',
     'Não atende: custo 4 + 2 = 6, superior ao teto de 5.',
     'Atende: custo total 5 e contribuição de 9 pontos, maior soma entre os conjuntos viáveis.',
     'Não atende: Gama custa 2 e rende 4 pontos; é viável, mas não maximiza a contribuição estratégica.'],
    [src('PMI — Portfolio Management Practices, Disciplined Agile','https://www.pmi.org/disciplined-agile/process/portfolio-management/portfolio-management-practices','Decision points 2, 4, 5 e 10: capacidade, priorização com orçamento limitado e governança do portfólio. A pontuação e a otimização aditiva são critérios fictícios dados no enunciado, não regra atribuída ao PMBOK.')],
    [style(57,13,'Dados de cenário e cinco resultados candidatos, com um único valor ou escolha atendendo ao comando.','comparar conjuntos de iniciativas pela regra local de decisão e pela restrição declarada.')],
    'gestão de portfólio de projetos e produtos digitais;',difficulty='difícil')

add('02',2,
    'Na implantação de um portal corporativo, a diretoria precisa acompanhar benefícios e decidir sobre riscos que excedem a alçada do projeto. Os atendentes precisam aprender o novo fluxo antes da entrada em produção. Já a equipe de suporte precisa conhecer procedimentos de diagnóstico e escalonamento. A comunicação atual limita-se ao envio, para todos, de uma lista semanal de tarefas concluídas.\n\nPara atender às necessidades apresentadas, a gestão da comunicação deve',
    ['manter a lista única e acrescentar os detalhes de diagnóstico, considerando a ampliação do volume suficiente para atender aos três públicos.',
     'mapear as necessidades de cada público e definir conteúdo, canal, momento e responsável, incluindo meios de obter retorno sobre a compreensão.',
     'substituir a lista semanal por uma reunião na entrada em produção, concentrando decisões, capacitação e diagnóstico no mesmo encontro.',
     'priorizar os relatórios de benefícios à diretoria e deixar o treinamento e o diagnóstico para serem comunicados após os primeiros chamados.',
     'atribuir a cada público a seleção de informações nos registros técnicos do projeto, mantendo a equipe sem um planejamento comum de comunicação.'],
    'B',
    'Os públicos têm finalidades e momentos diferentes: decisão de governança, preparação operacional e suporte. Um plano de comunicação relaciona stakeholders, necessidades, atividades e fases do projeto. O planejamento deve permitir retorno para verificar compreensão e ajustar a abordagem. Apenas aumentar o conteúdo comum, concentrar tudo em um encontro tardio ou distribuir a busca por informações não atende às necessidades explicitadas.',
    ['Não atende: aumentar a lista técnica não adapta a comunicação aos objetivos e momentos distintos dos públicos.',
     'Atende: relaciona necessidades, conteúdo, meios, tempo, atribuição e retorno, permitindo preparar cada grupo para sua participação.',
     'Não atende: a entrada em produção já é tardia para preparar os atendentes, e um único encontro não supre os diferentes propósitos.',
     'Não atende: posterga a preparação operacional e de suporte até ocorrerem problemas, contrariando as necessidades indicadas.',
     'Não atende: a pesquisa individual em registros técnicos não substitui a coordenação das comunicações necessárias ao projeto.'],
    [src('Governo de Victoria — Stakeholder engagement plan, HCD Playbook','https://www.vic.gov.au/stakeholder-engagement-plan','Output, Outcomes, Use when e Key terminology: planejar como, quando e por que envolver e comunicar stakeholders, articulando atividades às fases e necessidades.'),
     src('Government Data Quality Hub — The Government Data Quality Framework','https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework','Práticas 2.1 e 3.2: compreender necessidades e manter canais de comunicação com stakeholders ao longo do ciclo. Apoio à comunicação com retorno; sem atribuir exigência a versão de guia não consultada.')],
    [style(32,8,'Situação de trabalho em TI e cinco alternativas declarativas respondendo a um mesmo comando.','selecionar a resposta de planejamento que atende aos públicos e aos momentos descritos.')],
    'gestão de stakeholders e comunicação;')

add('03',0,
    'Em Python 3.12, considere o código, sem entrada externa:\n\ndados = [4, 7, 10, 13, 16, 19, 22]\nrecorte = dados[6:0:-2]\nprint(recorte[1:])\n\nO valor exibido é',
    ['[19, 13, 7]','[22, 16, 10]','[16, 10]','[22, 16, 10, 4]','[16, 10, 4]'],
    'C',
    'O primeiro fatiamento começa no índice 6, avança de dois em dois no sentido decrescente e exclui o limite 0. Os índices visitados são 6, 4 e 2, produzindo [22, 16, 10]. Sobre essa nova lista, [1:] seleciona do índice 1 até o fim: [16, 10]. A origem não é modificada.',
    ['Não atende: a primeira seleção começa no índice 6, cujo valor é 22, e não no índice 5, cujo valor é 19.',
     'Não atende: essa é a lista recorte antes do segundo fatiamento [1:].',
     'Atende: recorte é [22, 16, 10]; removendo o primeiro elemento pelo fatiamento, obtém-se [16, 10].',
     'Não atende: inclui o índice 0 apesar do limite exclusivo e ainda ignora o fatiamento final.',
     'Não atende: inclui o valor 4, do índice 0, que está excluído pelo limite da primeira seleção.'],
    [src('Python Software Foundation — Built-in Types, Python 3.12','https://docs.python.org/3.12/library/stdtypes.html#common-sequence-operations','Common Sequence Operations, tabela s[i:j:k] e notas 3 a 5: origem zero, limite final exclusivo e passo negativo.')],
    [style(43,10,'Fragmento técnico explícito seguido de cinco representações de resultado.','apresentar código completo e escolher uma entre cinco saídas textuais; não se reproduzem dados ou expressões da referência.')],
    'conhecimento das linguagens PHP, Python, C, Java e C#;')

add('03',1,
    'Considere o programa Java 21, sem outras threads ou interrupção externa:\n\npublic class Fluxo {\n    static int calcular() {\n        int n = 4;\n        try {\n            throw new IllegalArgumentException();\n        } catch (IllegalArgumentException e) {\n            return n++;\n        } finally {\n            n += 3;\n            System.out.print(n + ":");\n        }\n    }\n    public static void main(String[] args) {\n        System.out.print(calcular());\n    }\n}\n\nA saída produzida é',
    ['7:4','8:8','4:8','4:4','8:4'],
    'E',
    'A exceção explícita seleciona o catch. A expressão de retorno n++ produz o valor 4 e deixa n igual a 5. Antes de concluir o retorno, o finally soma 3 a n, que passa a 8, e imprime 8:. Como o finally termina normalmente, continua o retorno já determinado, de valor 4. O main o imprime, formando 8:4.',
    ['Não atende: ignora o incremento de n++ ao calcular o n usado no finally; ele já é 5 antes da soma de 3.',
     'Não atende: o finally modifica n, mas não recalcula a expressão de retorno já avaliada no catch.',
     'Não atende: o finally imprime antes de calcular() devolver o controle ao print do main, e o valor retornado é 4.',
     'Não atende: ignora os efeitos do incremento e da soma que antecedem a impressão no finally.',
     'Atende: o finally imprime 8: e, em seguida, o main imprime o valor 4 reservado pelo return.'],
    [src('Oracle — Java Language Specification, Java SE 21','https://docs.oracle.com/javase/specs/jls/se21/html/jls-14.html#jls-14.20.2','Seções 14.17 Return e 14.20.2: execução de catch e finally, expressão de retorno avaliada antes da execução do finally que termina normalmente.'),
     src('Oracle — Java Language Specification, Java SE 21, capítulo 15','https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.14.2','Seção 15.14.2: valor da expressão pós-incremento é o valor anterior da variável; incremento posterior à obtenção desse valor.')],
    [style(43,10,'Fragmento técnico e cinco resultados escritos com estrutura semelhante.','programa pequeno, comando para saída e alternativas com dois números na mesma notação.')],
    'tratamento de exceções;',difficulty='difícil')

add('03',2,
    'Em C# 12 com .NET 8, considere o programa:\n\nusing System;\n\ninterface ILeitura {\n    int Ler();\n}\nclass Caixa : ILeitura {\n    public int Ler() => 7;\n    int ILeitura.Ler() => 3;\n}\nclass Programa {\n    static void Main() {\n        Caixa c = new Caixa();\n        ILeitura i = c;\n        Console.Write($"{c.Ler()}:{i.Ler()}");\n    }\n}\n\nA saída produzida é',
    ['7:3','3:7','7:7','3:3','O programa não compila por declarar as duas implementações de Ler.'],
    'A',
    'A chamada c.Ler() encontra o método público de Caixa e retorna 7. Já a chamada i.Ler(), por uma referência ILeitura, utiliza a implementação explícita ILeitura.Ler e retorna 3. A implementação explícita pode coexistir com um método público de mesmo nome; seu acesso ocorre pela interface correspondente. Logo a saída é 7:3.',
    ['Atende: a referência de classe usa o método público (7) e a de interface usa a implementação explícita (3).',
     'Não atende: troca as implementações selecionadas pelas referências de classe e interface.',
     'Não atende: a implementação explícita fornece a execução de ILeitura.Ler; a chamada via interface não usa o método público.',
     'Não atende: o método explícito não substitui a chamada pública c.Ler(), que continua retornando 7.',
     'Não atende: o nome qualificado ILeitura.Ler identifica uma implementação explícita válida, que pode coexistir com Caixa.Ler.'],
    [src('Microsoft — Explicit Interface Implementation, C# Programming Guide','https://learn.microsoft.com/en-us/dotnet/csharp/programming-guide/interfaces/explicit-interface-implementation','Parágrafos sobre implementação explícita e acesso pela interface; exemplos de membros implementados de modo separado; aplicação documental ao caso de método público coexistente.')],
    [style(43,10,'Material técnico delimitado e cinco representações alternativas.','seleção da saída de duas chamadas no código, com implementação explicitamente declarada.')],
    'definição de classes, interfaces, métodos e atributos;')

add('03',3,
    'Considere o programa C11, sem entrada externa:\n\n#include <stdio.h>\n\nint main(void) {\n    int soma = 0;\n    int i;\n    for (i = 1; i <= 7; i++) {\n        if (i % 3 == 0) {\n            continue;\n        }\n        soma += i / 2;\n    }\n    printf("%d:%d", soma, i);\n    return 0;\n}\n\nA saída produzida é',
    ['11:8','8:7','9:8','8:8','1:3'],
    'D',
    'Os valores 3 e 6 acionam continue e não contribuem para soma. Para i igual a 1, 2, 4, 5 e 7, a divisão inteira por 2 produz, respectivamente, 0, 1, 2, 2 e 3, totalizando 8. Depois da iteração com i = 7, o incremento leva i a 8; o teste 8 <= 7 é falso. A impressão é 8:8. Todos os operandos são pequenos e não há divisão por zero ou estouro.',
    ['Não atende: 11 inclui indevidamente uma contribuição excluída pelo continue; a soma efetiva é 0 + 1 + 2 + 2 + 3.',
     'Não atende: a soma está correta, mas i é incrementado a 8 antes de o teste encerrar o laço.',
     'Não atende: a divisão inteira descarta a parte fracionária em cada parcela; a soma das parcelas é 8.',
     'Atende: os múltiplos de 3 são ignorados, a soma é 8 e o controle termina com i igual a 8.',
     'Não atende: esse resultado corresponde a tratar continue como break no primeiro múltiplo de 3; continue prossegue o laço.'],
    [src('WG14 — N1570, Committee Draft de C11, 12/04/2011','https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf','Seções 6.5.5 (divisão e resto inteiros), 6.8.5.3 (for) e 6.8.6.2 (continue). Rascunho do comitê consultado como fonte pública, sem apresentá-lo como exemplar comercial da norma.')],
    [style(43,10,'Fragmento técnico completo e alternativas com representações comparáveis.','laço e expressão inteiros com saída única e cinco resultados candidatos.')],
    'estruturas de controle e repetição;')

add('03',4,
    'Em PHP 8.2, considere o código:\n\n<?php\n$cfg = ["limite" => 0, "modo" => null];\necho ($cfg["limite"] ?? 9) . ":";\necho ($cfg["modo"] ?? "P") . ":";\necho ($cfg["ausente"] ?? "X");\n?>\n\nO texto exibido pelas instruções echo é',
    ['9:P:X','0:P:X','0::X','9::X','0:P:'],
    'B',
    'O operador ?? usa o operando da direita quando o valor da esquerda é nulo ou não existe. O valor inteiro 0 de limite existe e não é null, logo é preservado. modo tem null e produz P; ausente não é uma chave definida e produz X. As concatenações explícitas acrescentam os dois sinais de dois-pontos, resultando em 0:P:X.',
    ['Não atende: 0 não é null; trocá-lo por 9 confundiria coalescência nula com uma seleção baseada em valor falso.',
     'Atende: preserva o zero, substitui o null por P e a chave não definida por X.',
     'Não atende: modo é null, portanto a expressão com ?? resulta em P, não em conteúdo vazio.',
     'Não atende: além de substituir indevidamente o zero, deixa de aplicar P ao valor null.',
     'Não atende: a chave ausente ativa o valor alternativo X, que deve aparecer após o segundo separador.'],
    [src('PHP Group — PHP Manual, Comparison Operators','https://www.php.net/manual/en/language.operators.comparison.php','Seção Null Coalescing Operator, exemplo 7 e explicação: ?? usa o segundo operando para null e para chaves inexistentes, sem warning por essa ausência.')],
    [style(43,10,'Fragmento técnico com cinco alternativas de estrutura uniforme.','comparar saídas de expressões de uma linguagem, com valores e chaves declarados no próprio código.')],
    'operadores e precedência;')

add('03',5,
    'A classe de domínio EmissorDeAvisos referencia diretamente a biblioteca ClienteSmtpAcme. Uma troca do provedor de e-mail exige recompilar o módulo de domínio. A equipe pretende aplicar o princípio da inversão de dependência para que esse módulo permaneça independente da biblioteca do provedor.\n\nA reorganização compatível com esse objetivo é',
    ['mover ClienteSmtpAcme para um subdiretório do módulo de domínio e manter EmissorDeAvisos chamando diretamente seus métodos.',
     'substituir as chamadas a ClienteSmtpAcme por métodos estáticos de uma classe UtilSmtp que continua pertencendo à biblioteca do provedor.',
     'definir no módulo de domínio uma abstração de envio e implementá-la em um adaptador de infraestrutura que referencia a biblioteca do provedor.',
     'definir uma interface na biblioteca ClienteSmtpAcme e fazer o módulo de domínio referenciar essa mesma biblioteca para utilizá-la.',
     'fazer ClienteSmtpAcme herdar de EmissorDeAvisos e manter o módulo de domínio responsável por construir a classe concreta do provedor.'],
    'C',
    'O módulo de domínio passa a expressar a necessidade de envio em uma abstração sob seu controle. A implementação de infraestrutura depende dessa abstração e da biblioteca concreta. Assim, trocar o provedor afeta o adaptador, preservado o contrato, sem tornar o domínio dependente da biblioteca. Mudar diretórios, usar métodos estáticos ou inserir uma interface ainda localizada na biblioteca concreta não elimina a dependência indicada.',
    ['Não atende: o local do arquivo não altera a referência do domínio à classe concreta do provedor.',
     'Não atende: a utilidade estática permanece na biblioteca de infraestrutura, à qual o domínio continua acoplado.',
     'Atende: a abstração pertence ao domínio e o adaptador depende dela, invertendo a direção da dependência em relação ao detalhe.',
     'Não atende: o domínio ainda depende da biblioteca do provedor para obter sua interface, contrariando a independência solicitada.',
     'Não atende: a construção da classe concreta mantém o conhecimento do provedor no domínio; a herança proposta não elimina essa dependência.'],
    [src('Microsoft — Architectural principles, Architect Modern Web Applications with ASP.NET Core and Azure','https://learn.microsoft.com/en-us/dotnet/architecture/modern-web-apps-azure/architectural-principles','Seção Dependency inversion: interfaces controladas pela camada de nível mais alto e implementações de detalhes dependentes dessas abstrações.')],
    [style(32,8,'Cenário de sistema e cinco afirmações de comportamento ou configuração.','avaliar cinco reorganizações de uma dependência concreta à luz do objetivo único expresso.')],
    'princípios de orientação a objetos e princípios SOLID;')

add('03',6,
    'Um método calcula se uma parcela está vencida comparando sua data de vencimento com a data atual obtida do relógio do sistema. A equipe quer testar a regra para datas anteriores, iguais e posteriores ao vencimento, com resultados repetíveis e sem alterar a data do computador.\n\nPara isolar essa dependência nos testes unitários, a equipe deve',
    ['executar o método em três dias consecutivos e usar a diferença entre os resultados como substituta das datas de teste.',
     'incluir uma espera de 24 horas entre os testes e manter o acesso direto do método ao relógio real.',
     'repetir cada teste até obter a data necessária e considerar válida a primeira execução que produzir o resultado esperado.',
     'usar a data real como resultado esperado de todos os testes, removendo os cenários cuja execução dependa de outra data.',
     'fornecer ao método uma abstração de relógio e, nos testes, usar uma implementação controlada com a data de cada cenário.'],
    'E',
    'A dependência relevante é a obtenção da data atual. Ao recebê-la por uma abstração substituível, o método pode usar o relógio real em produção e datas fixas durante os testes. Isso permite avaliar os três limites com repetibilidade e sem modificar o sistema operacional. A implementação controlada fornece dados de teste; ela não deve substituir a regra de vencimento que se deseja verificar.',
    ['Não atende: depender de dias reais torna os cenários lentos e sujeitos ao calendário, sem controle unitário da dependência.',
     'Não atende: uma espera temporal não assegura os valores específicos nem a repetibilidade exigida.',
     'Não atende: repetir até passar oculta falhas e mantém a dependência externa que deveria ser controlada.',
     'Não atende: eliminar cenários reduz a cobertura da regra, e usar a data real não garante resultados repetíveis.',
     'Atende: controla a fonte de tempo e preserva a regra sob teste, permitindo executar os três casos de forma determinística.'],
    [src('Microsoft — Unit testing best practices for .NET','https://learn.microsoft.com/en-us/dotnet/core/testing/unit-testing-best-practices','Characteristics of good unit tests: Isolated e Repeatable; seção Stub static references: isolamento de DateTime.Now por interface e implementação controlada.')],
    [style(49,11,'Problema de testabilidade descrito em cenário, seguido de cinco alternativas de abordagem.','identificar a forma de controlar uma dependência de tempo preservando a unidade sob teste.')],
    'testes automatizados unitários e de integração;')

add('16',0,
    'Considere o texto autoral abaixo.\n\nThe dashboard keeps a local copy of the latest report. Unless the operator selects Refresh, the dashboard will continue to show that copy, even if a newer report is available on the server. Selecting Refresh requests the newer report; it does not change the report stored on the server.\n\nDe acordo com o texto, se o operador não selecionar Refresh, o painel',
    ['continuará exibindo a cópia local, mesmo que exista um relatório mais recente no servidor.',
     'solicitará o relatório mais recente assim que o servidor o disponibilizar.',
     'deixará de mostrar a cópia local quando o servidor receber um relatório novo.',
     'substituirá o relatório do servidor pela cópia que estiver armazenada localmente.',
     'exibirá a cópia local apenas depois de solicitar o relatório mais recente.'],
    'A',
    'Unless introduz a condição de exceção: o painel continua mostrando a cópia local se não ocorrer a seleção de Refresh. A expressão even if acrescenta que a disponibilidade de relatório novo no servidor não altera essa consequência. A última frase distingue solicitar uma versão nova de modificar o relatório no servidor. A leitura decorre inteiramente do texto, sem exigir conhecimento prévio de implementação de cache.',
    ['Atende: expressa a consequência da ausência de Refresh e preserva a concessão indicada por even if.',
     'Não atende: atribui atualização automática ao painel; o texto vincula a solicitação à seleção de Refresh.',
     'Não atende: contradiz will continue to show that copy, inclusive quando houver versão mais recente.',
     'Não atende: o texto afirma que a solicitação não altera o relatório armazenado no servidor.',
     'Não atende: transforma a solicitação de relatório novo em condição da exibição local, relação que não aparece no texto.'],
    [src('Merriam-Webster — unless','https://www.merriam-webster.com/dictionary/unless','Conjunction, sentido except on the condition that e except under the circumstances that. Aplicação ao período autoral; texto técnico fictício redigido pelo elaborador.')],
    [english_style('Q128173','Comando de compreensão em português a partir de texto inglês, com cinco consequências possíveis. Aplicação: identificar a consequência de uma condição negativa explícita; texto de cache integralmente autoral.')],
    'INGLÊS TÉCNICO.')

add('16',1,
    'Considere o texto autoral abaixo.\n\nWhen the monitoring tool reaches its storage limit, it removes the oldest routine messages. However, it retains messages marked as critical until a reviewer closes the incident. These retained messages remain available for investigation even when newer routine messages have already been removed.\n\nNo contexto, o verbo retains significa',
    ['classifica como rotineiras.','transfere para o revisor.','elimina por antiguidade.','mantém armazenadas.','reescreve com dados novos.'],
    'D',
    'O contraste com removes, introduzido por However, e a informação de que as mensagens continuam disponíveis para investigação mostram que retains significa conserva ou mantém. O texto distingue a remoção por limite de armazenamento da manutenção de mensagens críticas até o encerramento pelo revisor. Não afirma que as mensagens são transferidas ao revisor, reclassificadas ou reescritas.',
    ['Não atende: critical identifica a classificação já atribuída; retains não significa converter essas mensagens em rotineiras.',
     'Não atende: o revisor encerra o incidente, mas não é indicado como destino de uma transferência de mensagens.',
     'Não atende: eliminação contraria remain available e a oposição introduzida por However.',
     'Atende: mantém armazenadas corresponde ao sentido contextual de conservar as mensagens disponíveis.',
     'Não atende: a chegada de mensagens novas não indica alteração do conteúdo das mensagens críticas.'],
    [src('Merriam-Webster — retain','https://www.merriam-webster.com/dictionary/retain','Transitive verb, sentidos to keep in possession or use e to keep in mind or memory; aplica-se aqui o de conservar, apoiado pelo contexto autoral.')],
    [english_style('Q128171','Pergunta em português sobre o significado contextual de verbo presente em texto inglês, com cinco alternativas em português. Aplicação: inferir retains por contraste e pela continuidade da disponibilidade dos registros; texto autoral.')],
    'INGLÊS TÉCNICO.')

def question_txt(q):
    header=f"ID: {q['id']}\nVersão: {q['versao']}\nMatéria: {q['materia']}\nTópico: {q['topico']}\n\nENUNCIADO\n{q['enunciado']}\n\n"
    return header+'\n'.join(f'{k}) {v}' for k,v in q['alternativas'].items())+'\n'

def answer_txt(q):
    text=f"ID: {q['id']}\nVersão: {q['versao']}\nGabarito proposto: {q['gabarito']}\nO que o comando pede: selecionar a única alternativa que atende ao comando do enunciado.\n\nRESOLUÇÃO\n{q['resolucao']}\n\nANÁLISE INDIVIDUAL DAS ALTERNATIVAS\n"
    text+='\n'.join(f'{k}) {v}' for k,v in q['justificativas'].items())
    text+='\n\nFONTES TÉCNICAS CONSULTADAS\n'
    for s in q['fontes']:
        text+=f"- {s['titulo']}. {s.get('url','')} {s['localizador']}\n"
    text+='\nREFERÊNCIAS REAIS DE ESTILO FCC\n'
    for s in q['referenciasEstilo']:
        text+=f"- Órgão, cargo e ano: {s['orgao']}; {s['cargo']}; {s['ano']}.\n- Caderno, questão e página: {s['caderno']}; {s['questao']}; {s['pagina']}.\n- Origem verificável: {s['origem']}\n- Característica observada e aplicação nesta questão autoral: {s['caracteristicaAplicada']}\n- Limites da referência: {s['limites']}\n"
    return text+'\nVERIFICAÇÕES REALIZADAS\n'+'\n'.join('- '+x for x in q['verificacoes'])+'\n\nPENDÊNCIAS\nNenhuma.\n'

def write_all():
    returns=[]
    for code,qs in QUESTIONS.items():
        task=next(t for t in PLAN['elaboradores'] if t['codigo']==code)
        assert len(qs)==task['quantidade']
        for q in qs:
            pq=next(p for p in PLAN['questoes'] if p['id']==q['id'])
            folder=ROOT/pq['pasta']
            version=folder/'v01'
            version.mkdir(parents=True,exist_ok=False)
            qpath=(version/'questao.txt').relative_to(ROOT).as_posix()
            apath=(version/'gabarito-comentado.txt').relative_to(ROOT).as_posix()
            (version/'questao.txt').write_text(question_txt(q),encoding='utf-8')
            (version/'gabarito-comentado.txt').write_text(answer_txt(q),encoding='utf-8')
            control=f"ID: {q['id']}\nMatéria: {code} - {q['materia']}\nArquivo do elaborador: {task['perfil']}\nTópico do conteúdo: {q['topicoConteudo']}\nObjetivo da questão: {q['objetivo']}\nTarefa de origem: SIM-003\nResponsável pela elaboração: {OWNER}\nDificuldade estimada: {q['dificuldadeEstimada']}\nEstado: PENDENTE_AUDITORIA\nVersão atual completa: v01\nVersão em elaboração: nenhuma\nEnunciado atual: {qpath}\nGabarito atual: {apath}\nPendências: nenhuma na elaboração; aguardando os três auditores de conformidade.\nHistórico:\n- {DATE}, v01, elaboração autoral concluída por {OWNER}; fontes consultadas, resolução e análise individual de A a E documentadas; encaminhada à auditoria sem autoaprovação.\n"
            (folder/'controle.txt').write_text(control,encoding='utf-8')
            returns.append({'Simulado':'SIM-003','Responsável':OWNER,'Papel':'ELABORADOR','Questão':q['id'],'Versão':'v01','Resultado':'ELABORACAO_CONCLUIDA','Controle':pq['controle'],'Enunciado':qpath,'Gabarito comentado':apath,'Pendências':'nenhuma na elaboração; aguarda auditoria'})
        (BASE/f'entregas/{code}.json').write_text(json.dumps({'elaborador':code,'responsavel':OWNER,'questoes':qs},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    assert len(returns)==16
    (BASE/'retornos-elab-a.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'responsavel':OWNER,'total':len(returns),'ids':[r['Questão'] for r in returns],'estado':'ELABORACAO_CONCLUIDA'},ensure_ascii=True))

if __name__=='__main__':
    write_all()
