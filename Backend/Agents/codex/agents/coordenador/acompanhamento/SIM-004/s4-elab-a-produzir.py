"""Elaboração autoral do lote A do SIM-004; não emite pareceres."""
from pathlib import Path
from collections import Counter
import json

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
OWNER='/root/s4_elab_a'
DATE='2026-11-30'
PLAN=json.loads((BASE/'plano.json').read_text(encoding='utf-8-sig'))
RECORDS={q['id']:q for q in PLAN['questoes'] if q['responsavel']==OWNER}
TASKS={t['codigo']:t for t in PLAN['elaboradores'] if t['responsavel']==OWNER}
CONTENT='Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'
FCC_TXT='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a 14-001.txt'
FCC_URL='https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
ENGLISH_URL='https://www.qconcursos.com/questoes-de-concursos/provas/fcc-2009-trt-7-regiao-ce-analista-judiciario-tecnologia-da-informacao/questoes?discipline_ids%5B%5D=16'
Q=[]
DETAILS={}

def source(title,url,locator):
 return {'titulo':title,'url':url,'localizador':locator+' Consulta efetiva em 2026-11-30.'}

def fcc(number,page,application):
 return {'orgao':'Tribunal Regional do Trabalho da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo 001','questao':number,'pagina':page,'origem':f'{FCC_TXT}, seção === PAGINA {page} ===; PDF {FCC_URL}; cópia secundária identificada em Backend/Agents/conteudo/referencias-fcc/fontes.json.','caracteristicaAplicada':application,'limites':'Comparação editorial com exemplo efetivamente lido; a referência não fundamenta tecnicamente o conteúdo autoral, não demonstra incidência nem impõe um formato universal.'}

def english_ref(application):
 return {'orgao':'Tribunal Regional do Trabalho da 7ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2009,'caderno':'tipo não obtido na consulta','questao':'Q128174, identificador do acervo; número original não obtido','pagina':'paginação original não obtida','origem':ENGLISH_URL+'; nota Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt; texto associado também conferido visualmente em Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/auditoria/v01/referencia-ingles-trt7-2009.jpg.','caracteristicaAplicada':application,'limites':'Acervo secundário consultado diretamente, com identificação da FCC/órgão/cargo/ano; não foi obtido o caderno original. A comparação é de compreensão de inglês em contexto, sem reproduzir a passagem de imprensa nem suas alternativas.'}

def style_source(ref):
 if ref['ano']==2022:
  return {'titulo':'FCC — TRT4/2022 — Analista Judiciário, Tecnologia da Informação, A14, Tipo 001','url':FCC_URL,'arquivo':FCC_TXT,'localizador':f"{FCC_TXT}, questão {ref['questao']}, página {ref['pagina']}. {ref['caracteristicaAplicada']} Consulta em 2026-11-30; apenas estilo."}
 if ref['ano']==2007:
  path='Backend/Agents/conteudo/referencias-fcc/trf4-2007-informatica-i001.txt'
  return {'titulo':'FCC — TRF4/2007 — Analista Judiciário, Informática, Cargo I, Tipo 001','url':'https://www.trf4.jus.br/trf4/upload/arquivos/conc_servidores/gabaritos/Prova-I-Tipo-001.pdf','arquivo':path,'localizador':f"{path}, questão 18, página 4. {ref['caracteristicaAplicada']} Consulta em 2026-11-30; apenas formato quantitativo."}
 return {'titulo':'FCC — TRT7/2009 — Analista Judiciário, Tecnologia da Informação — Inglês','url':ENGLISH_URL,'localizador':ref['origem']+' Q128173/Q128174 e texto associado lidos. '+ref['caracteristicaAplicada']+' Consulta em 2026-11-30; apenas estilo.'}

def add(qid,statement,options,key,resolution,comments,sources,ref,base_topic,objective,difficulty='média',verification=None):
 record=RECORDS[qid]
 assert len(options)==len(comments)==5 and len(set(options))==5
 assert key in 'ABCDE' and all(s.strip() for s in options+comments)
 csource={'titulo':'Conteúdo programático local — Conhecimentos específicos de Desenvolvimento de Sistemas','arquivo':CONTENT,'localizador':CONTENT+'; '+base_topic+' Delimitação do conteúdo.'}
 verifications=['Documental: fontes primárias indicadas efetivamente consultadas nos localizadores registrados; versões do cenário distinguidas das versões exigidas pelo conteúdo-base.','Analítica: solução obtida a partir das condições expressas, com exame individual das cinco alternativas e unicidade da resposta.','Editorial: exemplo FCC identificado efetivamente lido; enunciado, dados, comandos e alternativas autorais; objetivo comparado aos 150 itens de questoes-anteriores.json do SIM-004.']
 verifications.append(verification or 'Não houve execução do cenário ou do código desta questão; a conferência técnica foi documental e analítica.')
 q={'id':qid,'numero':record['numero'],'materia':record['materia'],'topico':record['topicoAtribuido'],'versao':'v01','enunciado':statement.strip(),'alternativas':dict(zip('ABCDE',options)),'gabarito':key,'justificativas':dict(zip('ABCDE',comments)),'resolucao':resolution,'fontes':sources+[csource,style_source(ref)],'autor':OWNER,'dificuldadeEstimada':difficulty,'verificacoes':verifications,'referenciasEstilo':[ref]}
 Q.append(q)
 DETAILS[qid]={'comando':objective,'trecho':base_topic,'tecnicas':sources+[csource]}

add('BAN-DS-01-0013',
'''Uma atividade de conferência é representada em dois modelos BPMN 2.0.2 independentes. Em cada modelo, há um temporizador de borda de ocorrência única, ligado a um fluxo que inicia a tarefa Enviar aviso. No modelo 1, cancelActivity é true; no modelo 2, é false.

Considere que, em cada execução, o temporizador dispara enquanto a atividade de conferência ainda está em andamento. Não há outros eventos, cancelamentos nem repetição do temporizador. Imediatamente após esse disparo,''',
['a conferência é interrompida nos dois modelos, e o fluxo de Enviar aviso é iniciado apenas no modelo 1.',
 'a conferência continua ativa nos dois modelos, e o fluxo de Enviar aviso é iniciado nos dois modelos.',
 'a conferência é interrompida no modelo 1 e continua ativa no modelo 2, e o fluxo de Enviar aviso é iniciado apenas no modelo 1.',
 'a conferência é interrompida no modelo 1 e continua ativa no modelo 2, e o fluxo de Enviar aviso é iniciado nos dois modelos.',
 'a conferência continua ativa no modelo 1 e é interrompida no modelo 2, e o fluxo de Enviar aviso é iniciado nos dois modelos.'],
'D',
'O temporizador de borda com cancelActivity=true é interruptivo: seu disparo termina a atividade à qual está anexado e produz o fluxo de tratamento. Com cancelActivity=false, a atividade permanece ativa e o fluxo de tratamento é produzido em paralelo. Logo, somente a conferência do modelo 1 é interrompida, mas Enviar aviso pode ser iniciada a partir da borda em ambas as execuções. Isso não significa que a atividade principal do modelo 2 já tenha terminado.',
['Não atende: o temporizador não interruptivo do modelo 2 não cancela a conferência e também produz seu fluxo de borda.',
 'Não atende: cancelActivity=true interrompe a conferência do modelo 1; somente no modelo 2 ela continua ativa.',
 'Não atende: a descrição das conferências está adequada, mas o evento não interruptivo também gera o fluxo para Enviar aviso.',
 'Atende: associa true à interrupção, false à continuação da atividade e reconhece o fluxo de borda em ambos os casos.',
 'Não atende: inverte o efeito de cancelActivity sobre a atividade de conferência.'],
[source('OMG — Business Process Model and Notation, versão 2.0.2, formal/2013-12-09','https://www.omg.org/spec/BPMN/2.0.2/PDF','Handling Events attached to an Activity, página impressa 276, página 306 do PDF: distinção entre borda interruptiva e não interruptiva e geração de fluxo; tabela 10.91, atributo cancelActivity.')],
fcc(32,8,'Contexto técnico delimitado seguido de cinco afirmações sobre o comportamento de um mecanismo; aqui são comparados dois modelos com condições explícitas.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — BPMN;',
'Identificar conjuntamente o estado da atividade e a produção do fluxo de borda nos dois modelos.')

add('BAN-DS-01-0014',
'''Em um diagrama de sequência UML 2.5, uma interação contém, nesta ordem: a mensagem abrir, um fragmento combinado identificado por loop(2), e a mensagem fechar. O fragmento contém somente a mensagem consultar. Não há expressão booleana adicional, outro fragmento, desvio ou exceção; todas as mensagens são concluídas normalmente.

A sequência completa de mensagens compatível com essa interação é''',
['abrir → consultar → fechar.',
 'abrir → consultar → consultar → fechar.',
 'abrir → consultar → fechar → consultar.',
 'abrir → consultar → consultar → consultar → fechar.',
 'abrir → fechar.'],
'B',
'Na notação de loop da UML 2.5, quando é informado apenas um limite inteiro, esse valor representa simultaneamente o mínimo e o máximo de iterações. Assim, loop(2) repete duas vezes seu único operando. A mensagem abrir precede o fragmento e fechar o sucede; ambas ocorrem uma vez. A sequência é abrir, consultar, consultar, fechar.',
['Não atende: contém uma única execução do operando, abaixo do mínimo de duas indicado por loop(2).',
 'Atende: executa abrir uma vez, o operando consultar duas vezes e fechar uma vez, na ordem definida.',
 'Não atende: coloca fechar entre as iterações, embora essa mensagem esteja fora e depois do fragmento.',
 'Não atende: contém três execuções de consultar e ultrapassa o máximo de duas iterações.',
 'Não atende: omite o operando, embora o limite mínimo do fragmento seja dois, e não zero.'],
[source('OMG — Unified Modeling Language, versão 2.5, formal/2015-03-01','https://www.omg.org/spec/UML/2.5/PDF','Seções 17.6.3.17, Loop, página impressa 582, e 17.6.4.9, Loop interactionOperator, página impressa 584 (páginas 624 e 626 do PDF). Um único limite significa minint=maxint.')],
fcc(43,10,'Material estruturado completo no enunciado, seguido de alternativas que representam a interpretação do fragmento; aplicado a uma interação UML descrita textualmente.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — UML 2.5;',
'Determinar a ordem das mensagens e a quantidade de repetições do fragmento loop.')

add('BAN-DS-01-0015',
'''Um projeto precisa representar três conjuntos de dados:

I. Registros de funcionários com os mesmos campos previamente definidos e tipados: matrícula, data de admissão e salário.
II. Documentos JSON com chaves e estruturas aninhadas, nos quais diferentes registros podem apresentar conjuntos distintos de atributos, sem um esquema tabular comum previamente imposto.
III. Gravações de conversas, consideradas pelo conteúdo de áudio, sem transcrição ou extração de campos de negócio.

Quanto à organização lógica descrita, a classificação dos conjuntos I, II e III é, respectivamente,''',
['semiestruturados; estruturados; não estruturados.',
 'estruturados; não estruturados; semiestruturados.',
 'não estruturados; semiestruturados; estruturados.',
 'semiestruturados; não estruturados; estruturados.',
 'estruturados; semiestruturados; não estruturados.'],
'E',
'I utiliza campos e tipos definidos por um esquema comum, caracterizando dados estruturados. II apresenta organização identificável por chaves e aninhamento, mas admite estruturas variáveis entre documentos: trata-se de dados semiestruturados no cenário. III consiste no conteúdo de áudio sem uma representação em campos de negócio, caracterizando dados não estruturados. A classificação é lógica; a existência de cabeçalhos técnicos no arquivo de áudio não o converte em tabela de informações de negócio.',
['Não atende: I já tem esquema comum e campos tipados; II admite estrutura variável e não corresponde ao modelo tabular fixo descrito em I.',
 'Não atende: II possui chaves e aninhamento que organizam o conteúdo, enquanto III não foi representado em campos ou documentos autodescritivos.',
 'Não atende: os campos fixos de I não são conteúdo livre, e a gravação de III não possui a organização de campos atribuída a dados estruturados.',
 'Não atende: troca as três classificações relevantes: I tem esquema fixo, II tem estrutura variável identificável e III é áudio sem extração de campos.',
 'Atende: relaciona o esquema fixo de I, a organização flexível de II e o conteúdo de áudio de III às três classes correspondentes.'],
[source('AWS — Structured Data vs Unstructured Data','https://aws.amazon.com/compare/the-difference-between-structured-data-and-unstructured-data/','Seções What is structured data?, What is unstructured data? e Summary of differences: esquema previamente definido versus conteúdo não organizado nesse modelo.'),
 source('AWS — Semi-structured data in Amazon Redshift','https://docs.aws.amazon.com/redshift/latest/dg/super-overview.html','Introdução e Concepts for SUPER data type use: JSON com estruturas aninhadas e atributos variáveis como dados semiestruturados. A questão não cobra configuração do Redshift.')],
fcc(33,8,'Comando que relaciona elementos descritos a classificações em ordem e alternativas com combinações paralelas; aqui a correspondência envolve três conjuntos de dados.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — modelagem de dados estruturados, semiestruturados (XML, JSON) e não estruturados;',
'Classificar a organização lógica dos três conjuntos sem confundir o formato físico do arquivo com um esquema de negócio.')

add('BAN-DS-01-0016',
'''Uma equipe registra os seguintes trabalhos sobre uma alteração de software:

I. Um revisor lê o diff, compara a lógica com os requisitos e relaciona comentários a trechos do código. O autor responde aos comentários e registra as correções. Nenhuma execução do programa ocorre nesse trabalho.
II. Um processo automatizado executa o programa com entradas previamente definidas e compara os resultados obtidos com os esperados.

A caracterização adequada dos trabalhos I e II é, respectivamente,''',
['revisão estática de código por pares e teste dinâmico do software.',
 'teste dinâmico do software e revisão estática de código por pares.',
 'revisão estática de código por pares e revisão estática dos requisitos.',
 'teste de carga do software e teste de aceitação do usuário.',
 'revisão estática dos requisitos e teste de desempenho do software.'],
'A',
'O primeiro trabalho examina o código por leitura e comparação, com comentários e correções rastreáveis, sem executar o programa: é uma revisão de código por pares de caráter estático nesse caso. O segundo observa o comportamento durante a execução e compara resultados, caracterizando teste dinâmico. Não foram fornecidos objetivo de carga, desempenho ou aceitação nem condições que permitam atribuir esses subtipos ao segundo trabalho.',
['Atende: descreve o exame por leitura do código em I e a avaliação mediante execução em II, sem inventar um subtipo de teste.',
 'Não atende: inverte as características: I não executa o programa, enquanto II o executa.',
 'Não atende: a primeira classificação é adequada, mas II observa resultados de execução, não se limita à leitura dos requisitos.',
 'Não atende: I não aplica carga ao software; II não foi identificado como aceitação por usuário nem recebeu esse objetivo.',
 'Não atende: I examina o diff do código, usando requisitos como referência, e II não tem objetivo de desempenho declarado.'],
[source('Google Engineering Practices — What to look for in a code review','https://google.github.io/eng-practices/review/reviewer/looking-for.html','Seções Design, Functionality e Tests: leitura de código, comparação do comportamento pretendido, revisão e testes como atividades complementares.'),
 source('Google Engineering Practices — How to write code review comments','https://google.github.io/eng-practices/review/reviewer/comments.html','Seções Explain Why e Giving Guidance: fundamentação dos comentários e responsabilidade do autor por corrigir a alteração. O caso declara expressamente ausência de execução em I.'),
 source('ISTQB — Certified Tester Foundation Level Syllabus, versão 4.0.1, 15/09/2024','https://www.istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf','Seção 1.1, página 15: teste dinâmico envolve execução, teste estático não; revisões estão incluídas no teste estático. A referência apoia a distinção terminológica, sem impor certificação ao elaborador ou ao candidato.')],
fcc(33,8,'Cenário com duas descrições e pedido de identificação correta e respectiva; alternativas comparáveis como pares de termos.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — revisão de código (code review).',
'Distinguir uma revisão por leitura e registro de correções de uma avaliação que executa o programa.')

add('BAN-DS-02-0010',
'''Uma organização pretende integrar a gestão de riscos de TI às decisões de suas áreas, em alinhamento às diretrizes da ISO 31000:2018. A gestão de riscos não deve ficar restrita ao preenchimento de um inventário por especialistas.

O arranjo compatível com essa orientação é aquele em que''',
['a unidade especializada recebe autoridade exclusiva sobre todos os riscos das áreas, enquanto os gestores dos processos deixam de participar de seu gerenciamento.',
 'a auditoria assume as decisões operacionais sobre riscos, enquanto as áreas de negócio recebem apenas os resultados das verificações realizadas anualmente.',
 'a alta administração explicita seu compromisso, atribui responsabilidades nos níveis apropriados e destina recursos para integrar a gestão de riscos às atividades da organização.',
 'a elaboração do inventário inicial encerra o trabalho de gestão de riscos, enquanto novos projetos passam a usar esse registro como referência definitiva.',
 'a obtenção de um certificado de conformidade ISO 31000 constitui a etapa obrigatória que antecede a atribuição de responsabilidades pela gestão de riscos.'],
'C',
'A orientação de 2018 enfatiza o envolvimento da alta administração e a integração da gestão de riscos à estrutura, aos processos, à estratégia e às atividades. Isso envolve compromisso, responsabilidades em níveis apropriados e recursos. A brochura oficial da ISO também esclarece que a ISO 31000 fornece diretrizes e não foi destinada à certificação. A questão usa esses fundamentos públicos da edição de 2018, sem atribuir requisitos ou procedimentos não consultados ao texto integral da ABNT NBR ISO 31000:2018.',
['Não atende: a exclusão dos gestores dos processos contraria a integração descrita; o conhecimento especializado não substitui a participação dos níveis apropriados da organização.',
 'Não atende: restringe a atuação das áreas a receber resultados anuais e desloca decisões operacionais para a auditoria, em vez de integrar o gerenciamento às atividades dos responsáveis pelos processos.',
 'Atende: reúne os três elementos explicitados na orientação oficial de 2018: compromisso da alta administração, atribuição apropriada de responsabilidades e alocação de recursos para integração.',
 'Não atende: transforma o inventário inicial em encerramento definitivo, incompatível com gestão de riscos integrada a atividades e melhoria contínua.',
 'Não atende: a ISO 31000 é apresentada pela própria ISO como diretriz não destinada a certificação; não existe a condição obrigatória indicada para atribuir responsabilidades.'],
[source('ISO — ISO 31000 Risk management, brochura oficial ©2018, ISBN 978-92-67-10784-4','https://www.iso.org/files/live/sites/isoorg/files/store/en/PUB100426.pdf','Páginas 2–4 do PDF: integração à governança e atividades; diferenças da edição 2018, compromisso, responsabilidades e recursos; esclarecimento sobre certificação. Foi consultada a brochura oficial, não o texto integral da tradução ABNT NBR; não houve substituição pela edição 2009.')],
fcc(32,8,'Contexto de adoção de uma referência e cinco afirmações completas sobre seu uso; alternativas de organização do trabalho relacionadas ao mesmo comando.'),
'GESTÃO E GOVERNANÇA DE TECNOLOGIA DA INFORMAÇÃO — gestão de riscos de TI baseada na ABNT NBR ISO 31000:2018;',
'Reconhecer a integração da gestão de riscos à governança, às responsabilidades apropriadas e aos recursos; recorte refinado com autorização da coordenação.')

add('BAN-DS-02-0011',
'''Em um trabalho de arquitetura corporativa orientado pelo TOGAF, foram separados dois conjuntos de atividades:

I. Desenvolver as arquiteturas de negócio, de sistemas de informação e de tecnologia.
II. Planejar transições, governar a implementação e apoiar a realização da arquitetura.

Considerando os agrupamentos de fases do Architecture Development Method (ADM), esses conjuntos correspondem, correta e respectivamente, aos grupos''',
['E, F e G; B, C e D.',
 'A, B e C; F, G e H.',
 'B, C e D; A, B e C.',
 'F, G e H; E, F e G.',
 'B, C e D; E, F e G.'],
'E',
'O material público do próprio The Open Group associa as fases B, C e D ao desenvolvimento das arquiteturas de negócio, sistemas de informação e tecnologia. Associa E, F e G ao planejamento de transições, à governança da implementação e à realização da arquitetura. Assim, o conjunto I corresponde a B/C/D e o conjunto II a E/F/G. O recorte não pressupõe leitura dos capítulos fechados nem cobra os passos detalhados de cada fase.',
['Não atende: inverte os dois agrupamentos; E/F/G trata do conjunto de implementação indicado, enquanto B/C/D desenvolve as arquiteturas.',
 'Não atende: A está associada à visão da arquitetura e H à gestão de mudanças; esses grupos não correspondem aos dois conjuntos apresentados.',
 'Não atende: B/C/D corresponde a I, mas A/B/C não é o grupo de planejamento de transições e governança da implementação de II.',
 'Não atende: E/F/G corresponde a II, mas F/G/H não é o grupo de desenvolvimento das três arquiteturas descritas em I.',
 'Atende: mantém a correspondência dos dois conjuntos aos agrupamentos B/C/D e E/F/G publicados pelo The Open Group.'],
[source('The Open Group — Competency-to-Role Mapping: TOGAF Enterprise Architecture Practitioner','https://help.opengroup.org/hc/en-us/articles/32127544219026-Competency-to-Role-Mapping-TOGAF-Enterprise-Architecture-Practitioner','Tabela pública, linhas Implementing ADM Phases B, C, and D (Developing Architectures), Implementing ADM Phases E, F, and G (Implementing Architectures), Architecture Vision e Architecture Change Management.'),
 source('The Open Group — Understanding the TOGAF Standard','https://help.opengroup.org/hc/en-us/articles/32726995273362-Understanding-the-TOGAF-Standard','Seções What is the TOGAF Standard? e What Documents Comprise...: método, conceitos e Architecture Development Method. A tentativa de acesso ao capítulo completo redirecionou a login; esse capítulo não é apresentado como lido.')],
fcc(33,8,'Enunciado com duas descrições a relacionar corretamente e respectivamente; cinco pares de respostas com a mesma estrutura.'),
'GESTÃO E GOVERNANÇA DE TECNOLOGIA DA INFORMAÇÃO — fundamentos conceituais de arquitetura corporativa com base no TOGAF.',
'Relacionar objetivos de trabalho aos grupos de fases do ADM; recorte refinado com autorização da coordenação.')

finref={'orgao':'Tribunal Regional Federal da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Informática','ano':2007,'caderno':'Cargo I, Tipo 001','questao':18,'pagina':4,'origem':'Backend/Agents/conteudo/referencias-fcc/trf4-2007-informatica-i001.txt, seção === PAGINA 4 ===; PDF em https://www.trf4.jus.br/trf4/upload/arquivos/conc_servidores/gabaritos/Prova-I-Tipo-001.pdf; origem e hash em fontes.json.','caracteristicaAplicada':'Problema quantitativo com dados e condições explícitos, pedido de um valor determinado e cinco alternativas numéricas; aplicado a rateio e custo unitário de um serviço de TI.','limites':'A questão 18 é de raciocínio quantitativo em prova de Informática de 2007; sustenta o formato de cálculo, não conceitos FinOps nem frequência atual da FCC.'}
add('BAN-DS-02-0012',
'''Uma equipe de FinOps calcula o custo médio por requisição das aplicações A e B em um mês. A aplicação A tem custo direto de R$ 8.400,00. Há ainda R$ 3.600,00 de custos compartilhados apenas pelas duas aplicações, a serem distribuídos proporcionalmente ao número de requisições de cada uma.

Nesse mês, A processou 60.000 requisições e B, 40.000. Não há outros custos a considerar. Depois do rateio, sem arredondamentos intermediários, o custo médio por requisição de A é''',
['R$ 0,1400.', 'R$ 0,1760.', 'R$ 0,2000.', 'R$ 0,1056.', 'R$ 0,1700.'],
'B',
'A participação de A no total de requisições é 60.000/(60.000+40.000)=0,60. Sua parcela dos custos compartilhados é 3.600×0,60=2.160 reais. Somando o custo direto, o custo atribuído a A é 8.400+2.160=10.560 reais. O custo médio por requisição de A é 10.560/60.000=0,1760 real. O denominador é o volume de A, depois de receber apenas sua parcela do custo compartilhado.',
['Não atende: 8.400/60.000=0,1400 considera somente o custo direto e omite o rateio dos custos compartilhados.',
 'Atende: inclui 60% dos custos compartilhados e divide o custo atribuído a A pelas suas 60.000 requisições, obtendo 0,1760.',
 'Não atende: (8.400+3.600)/60.000=0,2000 atribui todo o custo compartilhado a A, embora B também deva participar do rateio.',
 'Não atende: 10.560/100.000=0,1056 usa o total de requisições das duas aplicações para dividir um custo atribuído somente a A.',
 'Não atende: (8.400+1.800)/60.000=0,1700 divide o custo compartilhado em metades, contrariando o rateio proporcional ao consumo declarado.'],
[source('FinOps Foundation — FinOps Terminology','https://www.finops.org/assets/terminology/','Entradas Cost-weighted allocation, Unit Economics, Unit Cost e Shared Costs: rateio por métrica ponderada e custo atribuído a uma unidade mensurável. A regra e os valores do exercício são autorais e estão expressos no enunciado.')],
finref,
'GESTÃO E GOVERNANÇA DE TECNOLOGIA DA INFORMAÇÃO — gestão financeira de TI (TCO, ROI, CAPEX, OPEX e FinOps);',
'Calcular o custo médio por requisição de uma aplicação após rateio proporcional dos custos compartilhados.')

add('BAN-DS-03-0022',
'''Em Python 3.14, considere o programa, sem entrada externa:

dados = [("x", 2), ("y", 5), ("x", 7), ("z", 0)]
d = {chave: valor + 1 for chave, valor in dados if valor > 0}
print(len(d), d["x"], d["y"])

A saída produzida é''',
['2 8 6', '3 8 6', '2 3 6', '2 7 5', '4 8 6'],
'A',
'O filtro mantém os três pares com valores positivos e descarta ("z",0). A primeira ocorrência de x insere o valor 3, e y recebe 6. A segunda ocorrência de x substitui o valor anteriormente associado a essa chave por 8. O dicionário final tem as chaves x e y, com valores 8 e 6. Assim, len(d)=2 e a saída é 2 8 6. A ordem de iteração do dicionário não interfere, pois os acessos são feitos explicitamente pelas chaves.',
['Atende: há duas chaves distintas após o filtro, x tem o último valor associado,8, e y tem 6.',
 'Não atende: conta três pares positivos como três chaves distintas, mas as duas ocorrências de x ocupam uma única entrada.',
 'Não atende: conserva o primeiro valor de x,3; em uma compreensão de dicionário, o valor posterior para a mesma chave prevalece.',
 'Não atende: ignora a transformação valor+1 e apresenta os valores originais 7 e 5.',
 'Não atende: usa o número de registros de entrada como tamanho do dicionário, ignorando o filtro e a substituição da chave repetida.'],
[source('Python Software Foundation — Python 3.14 Language Reference, Expressions','https://docs.python.org/3.14/reference/expressions.html#dictionary-displays','Seções Displays for lists, sets and dictionaries e Dictionary displays: cláusulas for/if e prevalência do último valor em chaves repetidas. A documentação consultada se identifica como Python 3.14.10.')],
fcc(43,10,'Fragmento completo e alternativas textuais que representam resultados possíveis da transformação de dados; aqui a execução é determinada pela semântica da compreensão.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; estruturas de controle e repetição;',
'Determinar o resultado de filtro, transformação e substituição de chaves em uma compreensão de dicionário.',
verification='Execução real complementar: CPython 3.14.10, Windows, sem entrada externa, com exatamente as três instruções do enunciado; saída observada: 2 8 6. Conferidas documentalmente as regras e analiticamente os cinco resultados propostos.')

add('BAN-DS-03-0023',
'''Considere o programa Java 21, sem entrada externa:

import java.util.HashSet;

public class Exemplo {
    static final class Chave {
        final int numero;
        Chave(int numero) { this.numero = numero; }
        @Override public boolean equals(Object o) {
            return o instanceof Chave && numero == ((Chave) o).numero;
        }
        @Override public int hashCode() { return numero; }
    }
    public static void main(String[] args) {
        HashSet<Chave> itens = new HashSet<>();
        itens.add(new Chave(4));
        itens.add(new Chave(4));
        itens.add(new Chave(9));
        System.out.print(itens.size() + ":" + itens.contains(new Chave(4)));
    }
}

A saída produzida é''',
['3:false', '3:true', '2:false', '2:true', '1:true'],
'D',
'As duas instâncias construídas com numero=4 são iguais segundo equals e retornam o mesmo hashCode. A segunda inserção não cria outra entrada no HashSet. A instância com numero=9 é distinta e adiciona a segunda entrada. O novo objeto criado na consulta contains também é igual à chave 4 já presente. Como numero é final e não sofre alteração, a coleção permanece consistente com esses valores. O resultado é 2:true; não é necessário supor qualquer ordem de iteração do conjunto.',
['Não atende: supõe que as três construções de objetos produzam três entradas e que contains dependa da identidade da referência, ignorando equals.',
 'Não atende: contains realmente encontra uma chave igual a 4, mas o conjunto elimina a duplicidade lógica das duas primeiras inserções e tem tamanho 2.',
 'Não atende: o tamanho 2 está adequado, mas uma nova instância pode ser encontrada quando é igual, por equals, à instância já armazenada.',
 'Atende: há duas chaves logicamente distintas e a consulta por uma instância igual à chave 4 retorna true.',
 'Não atende: numero=9 não é igual a numero=4; o conjunto conserva duas classes de igualdade, e não apenas uma.'],
[source('Oracle — Java SE 21 API, java.util.HashSet','https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/HashSet.html','Métodos add, contains e size: presença definida pela igualdade dos elementos; uma inserção de elemento já presente não altera o conjunto.'),
 source('Oracle — Java SE 21 API, java.lang.Object','https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/lang/Object.html','Contratos de equals e hashCode, especialmente igualdade de objetos implicando igualdade dos códigos hash. No exemplo, os dois métodos são sobrescritos de modo coerente.')],
fcc(43,10,'Enunciado com material de linguagem completo e cinco representações alternativas de um resultado; a comparação é editorial, sem equiparar a referência XML/JSON à semântica de Java.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; definição de classes, interfaces, métodos e atributos; sobrecarga e sobrescrita de métodos;',
'Determinar tamanho e resultado de busca em HashSet com equals/hashCode coerentes e campos imutáveis.')

add('BAN-DS-03-0024',
'''Em C# 12 com .NET 8, considere o programa:

using System;

sealed class Recurso : IDisposable {
    private readonly string nome;
    public Recurso(string nome) { this.nome = nome; }
    public void Dispose() { Console.Write(nome); }
}
class Programa {
    static int Calcular() {
        using Recurso a = new Recurso("A");
        using Recurso b = new Recurso("B");
        Console.Write("X");
        return 5;
    }
    static void Main() {
        Console.Write(Calcular());
    }
}

Admitindo que a criação e a liberação dos recursos ocorram normalmente, a saída produzida é''',
['XAB5', 'X5BA', 'XBA5', '5XBA', 'X5AB'],
'C',
'Calcular escreve X e prepara o retorno 5. As declarações using liberam os recursos ao sair do escopo, na ordem inversa à aquisição: primeiro b escreve B e depois a escreve A. Isso acontece antes de Calcular retornar efetivamente ao chamador. Somente então o Console.Write de Main recebe 5 e o escreve. A concatenação observada é XBA5. O retorno antecipado não dispensa Dispose nem faz a impressão do chamador ocorrer antes da liberação.',
['Não atende: usa a ordem de aquisição A/B para a liberação, mas recursos de declarações using no mesmo escopo são liberados em ordem inversa.',
 'Não atende: antecipa a impressão do retorno 5 para antes da liberação, embora Calcular só retorne ao chamador depois de executar Dispose.',
 'Atende: X vem do corpo de Calcular, B/A da liberação inversa e 5 do Console.Write do chamador após o retorno.',
 'Não atende: imprime 5 antes de executar o corpo que o calcula; os argumentos de Console.Write são avaliados antes da própria escrita.',
 'Não atende: combina a impressão antecipada do retorno com liberação em ordem de aquisição; ambas diferem do fluxo das declarações using.'],
[source('Microsoft Learn — using statement and declaration, C# language reference','https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/statements/using','Trechos sobre using declaration ao fim do escopo, ordem inversa de liberação e garantia de Dispose antes de um return efetivamente devolver o controle. O exemplo usa recursos de linguagem disponíveis em C# 12/.NET 8; a página de referência é atualizada para a linguagem corrente.')],
fcc(43,10,'Fragmento de linguagem legível seguido de cinco alternativas de representação; aplicado à ordem de eventos que compõe uma saída, sem copiar código da referência.'),
'PROGRAMAÇÃO — arcabouço de desenvolvimento .NET; definição de classes, interfaces, métodos e atributos;',
'Determinar a ordem de liberação por using declaration e a posição da impressão do valor retornado.',difficulty='difícil')

add('BAN-DS-03-0025',
'''Considere o programa C11, sem entrada externa:

#include <stdio.h>
#include <string.h>

int main(void) {
    char texto[] = "AB\\0CD";
    printf("%zu:%zu", sizeof texto, strlen(texto));
    return 0;
}

A saída produzida é''',
['5:4', '6:5', '5:2', '6:4', '6:2'],
'E',
'A inicialização forma um vetor de seis elementos char: A, B, o nulo explícito, C, D e o nulo final acrescentado ao literal. sizeof texto mede o vetor inteiro, portanto retorna 6. strlen percorre a string somente até o primeiro nulo e conta A e B, retornando 2. O nulo interno não reduz a dimensão do vetor. Os dois resultados têm tipo size_t e são impressos adequadamente com %zu.',
['Não atende: desconsidera o terminador final na dimensão do vetor e conta os quatro caracteres visíveis como comprimento, atravessando o primeiro nulo.',
 'Não atende: a dimensão 6 está adequada, mas strlen não retorna 5; sua contagem para ao encontrar o nulo interno após B.',
 'Não atende: o comprimento 2 está adequado, mas o vetor tem seis posições por incluir tanto o nulo explícito quanto o terminador final.',
 'Não atende: sizeof produz 6, porém strlen não ignora o nulo explícito para contar C e D.',
 'Atende: distingue o armazenamento total de seis caracteres do comprimento da string até seu primeiro nulo, igual a dois.'],
[source('ISO/IEC JTC1/SC22/WG14 — N1570, Committee Draft de 12/04/2011, base pública de C11','https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf','Seções 6.4.5§6 (nulo final do literal),6.5.3.4§4 (sizeof de vetor/char) e 7.24.6.3 (strlen até o nulo). Documento consultado é o rascunho de comitê N1570, não uma alegação de acesso ao exemplar comercial do padrão.')],
fcc(43,10,'Fragmento completo e cinco resultados de interpretação como alternativas; aplicado ao contraste entre dois valores produzidos por operações da linguagem.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; variáveis, literais e strings;',
'Distinguir a dimensão do vetor de caracteres do comprimento da string que contém um nulo interno.')

add('BAN-DS-03-0026',
'''Em PHP 8.2, considere o código:

<?php
function alterar($a, &$b) {
    $a += 4;
    $b = $a + $b;
    return $a;
}
$x = 3;
$y = 2;
$z = alterar($x, $y);
echo $x . ":" . $y . ":" . $z;
?>

O texto exibido é''',
['7:9:7', '3:9:7', '3:2:7', '7:5:7', '3:5:7'],
'B',
'O parâmetro a recebe o valor 3 por cópia, e o parâmetro b referencia y, inicialmente 2. Dentro da função, a passa a 7. A atribuição seguinte calcula 7+2=9 e grava esse valor em b, portanto em y. A função retorna 7 para z. A variável x não é alterada, pois a não é um parâmetro por referência. Ao final, x=3, y=9 e z=7.',
['Não atende: modifica x como se a tivesse sido declarado por referência; a definição só aplica & a b.',
 'Atende: conserva x, altera y pela referência b e recebe em z o valor final do parâmetro local a.',
 'Não atende: conserva y como se b também fosse passado apenas por valor, ignorando o & de sua declaração.',
 'Não atende: altera indevidamente x e usa o valor antigo de a no cálculo de b, embora a já tenha recebido o acréscimo 4.',
 'Não atende: mantém x corretamente, mas soma 3+2 para y; a instrução de acréscimo já transformou a em 7 antes da soma.'],
[source('PHP Manual — Function parameters and arguments','https://www.php.net/manual/en/functions.arguments.php','Seção Passing arguments by reference: passagem por valor como padrão e & na definição de parâmetro para modificar a variável do chamador. O exemplo não envolve objetos nem aliases entre os argumentos.')],
fcc(43,10,'Trecho de linguagem fornecido integralmente e cinco representações alternativas de resultado; aplicação autoral à passagem de argumentos e à ordem das atribuições.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; definição de classes, interfaces, métodos e atributos;',
'Acompanhar parâmetros escalares por valor e por referência e o valor devolvido pela função.')

add('BAN-DS-03-0027',
'''Uma equipe descreve, em um cenário BDD com Gherkin, a aplicação de um cupom de 10% a um pedido elegível de R$ 80,00. O Given estabelece o pedido e o cupom; o When descreve a solicitação de cálculo do total pelo cliente.

Para o Then expressar o resultado de negócio esperado desse cenário, a formulação mais adequada é''',
['Then existe uma linha com valor 72 na tabela interna desconto_execucao.',
 'Then o método privado calcularCupom foi chamado uma vez pela classe Pedido.',
 'Then a variável temporária total recebeu 72 dentro da implementação do serviço.',
 'Then o sistema informa ao cliente que o total do pedido é R$ 72,00.',
 'Then a instrução UPDATE foi executada na tabela de totais intermediários.'],
'D',
'Em Gherkin, Given descreve o contexto inicial, When representa o evento e Then expressa o resultado esperado e observável para o usuário ou sistema externo. O desconto é 80×10%=8 reais e o total é 72 reais. Informar esse total ao cliente expressa o comportamento de negócio. Linhas internas, variáveis, chamadas privadas e instruções SQL acoplam a expectativa à implementação e, por si, não demonstram que o resultado foi disponibilizado ao cliente.',
['Não atende: verifica um detalhe de armazenamento interno e não a saída observável do cálculo para o cliente.',
 'Não atende: estabelece uma interação entre componentes internos; essa chamada pode ocorrer mesmo que o resultado externo apresentado esteja incorreto.',
 'Não atende: vincula a expectativa ao nome e ao valor de uma variável temporária, em lugar do comportamento observável do serviço.',
 'Atende: descreve o resultado de negócio que o cliente pode observar, com o valor obtido a partir do pedido e do cupom declarados.',
 'Não atende: afirma a execução de uma operação interna de banco, sem estabelecer o total efetivamente informado ao cliente.'],
[source('Cucumber — Gherkin Reference','https://cucumber.io/docs/gherkin/reference/','Seções Example, Given, When e Then: contexto, evento e resultado esperado; Then deve verificar saída observável para usuário ou sistema externo, sem expor detalhes internos nas etapas de negócio.')],
fcc(32,8,'Situação técnica e cinco alternativas que completam o comando com ações comparáveis; cada opção é apresentada como uma cláusula Then completa.'),
'PROGRAMAÇÃO — TDD e BDD;',
'Selecionar uma expectativa Then orientada ao comportamento observável, distinguindo-a de detalhes de implementação.')

add('BAN-DS-03-0028',
'''Um assistente de código propôs uma alteração para uma biblioteca usada pela equipe. O trecho tem boa aparência e o assistente também forneceu uma explicação de seu funcionamento. A equipe conhece os requisitos de negócio e a versão da biblioteca efetivamente instalada, mas ainda não confirmou se a sugestão atende a esse contrato.

Antes da integração, a proposta que fornece evidência independente da sugestão é''',
['conferir o contrato na documentação da versão utilizada e testar o trecho com resultados esperados derivados dos requisitos da aplicação.',
 'executar testes cujos resultados esperados tenham sido copiados das próprias saídas do trecho sugerido, usando a coincidência como confirmação das regras de negócio.',
 'verificar formatação e compilação do trecho, usando a aprovação dessas duas checagens como prova de atendimento dos requisitos de negócio.',
 'confirmar a existência das chamadas na documentação de outra versão da biblioteca e tratar a semelhança dos nomes como confirmação da versão instalada.',
 'obter do mesmo assistente uma segunda explicação da sugestão e tratar a concordância entre as duas explicações como confirmação independente do contrato.'],
'A',
'A sugestão e sua explicação não constituem, isoladamente, confirmação do contrato da biblioteca nem dos requisitos da aplicação. Uma revisão responsável compara as chamadas com documentação pertinente à versão em uso e verifica o comportamento com expectativas obtidas dos requisitos, e não do próprio código a validar. Compilar e formatar são verificações úteis, mas não demonstram atendimento semântico. O modelo pode repetir uma mesma suposição incorreta em várias respostas.',
['Atende: utiliza duas referências externas à sugestão — o contrato da versão utilizada e os requisitos que determinam os resultados esperados.',
 'Não atende: adota a própria saída como referência de correção; um defeito reproduzido no valor esperado produziria um teste circular.',
 'Não atende: sintaxe e estilo podem estar adequados mesmo quando a implementação calcula ou produz resultados incompatíveis com as regras de negócio.',
 'Não atende: uma API pode mudar entre versões; existência em outra edição da biblioteca não confirma o contrato da versão instalada.',
 'Não atende: repetir uma explicação pelo mesmo gerador não cria uma referência independente para confirmar o contrato ou o comportamento.'],
[source('GitHub Docs — Responsible use: Application card for Copilot inline suggestions','https://docs.github.com/en/copilot/responsible-use/inline-suggestions','Seções Human oversight e Best practices: revisar, testar e validar sugestões, conferir expectativas e requisitos e evitar confiança excessiva. O produto é referência de prática de uso responsável, não exigência do edital nem sistema de certificação da resposta.')],
fcc(32,8,'Cenário profissional e cinco propostas de conduta completa vinculadas à mesma necessidade; os distratores diferem pela evidência de validação adotada, não por formatação.'),
'PROGRAMAÇÃO — uso responsável de assistentes de código baseados em inteligência artificial.',
'Identificar validação independente de uma sugestão, evitando testes circulares e confiança em explicação ou documentação de versão diferente.')

add('BAN-DS-16-0007',
'''Considere o texto autoral abaixo.

The recovery exercise restored all account files from the previous night's backup. Although no files were missing, the support team could not reopen the service immediately: several files had been restored under outdated names. Staff had to match those names to the current catalogue before users could locate their records. The team therefore added a naming check to the next exercise.

No texto, a construção iniciada por Although estabelece contraste entre''',
['a existência de nomes antigos e a decisão de conferir os nomes no próximo exercício.',
 'a necessidade de consultar o catálogo e a possibilidade de localizar os registros depois dessa consulta.',
 'a recuperação de todos os arquivos e a impossibilidade de reabrir imediatamente o serviço.',
 'a realização de um exercício e a decisão de realizar outro exercício posteriormente.',
 'o uso do backup da noite anterior e a recuperação dos arquivos armazenados nesse backup.'],
'C',
'Although introduz uma concessão: apesar de nenhum arquivo estar faltando, a equipe ainda não podia reabrir o serviço imediatamente. A recuperação completa dos arquivos poderia criar a expectativa de disponibilidade imediata, mas o problema de nomes impede esse resultado. A explicação posterior sobre catálogo e nomes detalha o obstáculo; a verificação adicionada ao próximo exercício é uma consequência da experiência, não o segundo termo da concessão.',
['Não atende: relaciona o problema encontrado à medida adotada depois, uma relação de motivação e resposta, não os dois fatos ligados por Although.',
 'Não atende: relaciona uma tarefa necessária ao acesso posterior aos registros; não corresponde à contraposição entre completude da restauração e reabertura do serviço.',
 'Atende: identifica o fato concedido — nenhum arquivo faltava — e o resultado contrário à expectativa — o serviço não podia ser reaberto imediatamente.',
 'Não atende: a sucessão de exercícios não é o contraste expresso pela oração concessiva; o segundo exercício apenas recebe uma nova verificação.',
 'Não atende: relaciona a origem do material restaurado ao resultado da restauração, sem a contraposição expressa na oração iniciada por Although.'],
[source('Merriam-Webster Dictionary — although','https://www.merriam-webster.com/dictionary/although','Entrada although, conjunção: significado concessivo equivalente a apesar de o fato de. O texto de avaliação é integralmente autoral e a solução depende da relação expressa nessa passagem.')],
english_ref('Texto em inglês seguido de comando e cinco alternativas em português sobre informações e relações da passagem; comparação com Q128174, sem exigir conhecimento externo de TI.'),
'INGLÊS TÉCNICO.',
'Interpretar a relação concessiva entre recuperação completa de arquivos e impedimento de reabertura imediata do serviço.')

add('BAN-DS-16-0008',
'''Considere o texto autoral abaixo.

The configuration report was reviewed by the operations team before the update. A revised checklist was then sent to the developers by the release manager. The developers used the checklist to prepare a trial deployment, but they did not change the report.

Segundo o texto, quem revisou o relatório e quem enviou o checklist aos desenvolvedores foram, respectivamente,''',
['o gerente de liberação e a equipe de operações.',
 'os desenvolvedores e a equipe de operações.',
 'a equipe de operações e os desenvolvedores.',
 'os desenvolvedores e o gerente de liberação.',
 'a equipe de operações e o gerente de liberação.'],
'E',
'Na primeira frase, was reviewed by the operations team atribui a revisão do relatório à equipe de operações. Na segunda, was then sent ... by the release manager atribui o envio do checklist ao gerente de liberação; os desenvolvedores são os destinatários, indicados por to the developers. A última frase informa a ação posterior dos desenvolvedores, que usam o checklist e não alteram o relatório. A ordem pedida é equipe de operações e gerente de liberação.',
['Não atende: troca os agentes das duas ações; o gerente envia o checklist e a equipe de operações revisa o relatório.',
 'Não atende: os desenvolvedores usam o checklist e não são os revisores do relatório; a equipe de operações não é identificada como remetente do checklist.',
 'Não atende: identifica adequadamente o primeiro agente, mas transforma os destinatários do checklist em seus remetentes.',
 'Não atende: o gerente de liberação é o remetente, mas a revisão do relatório pertence à equipe de operações, não aos desenvolvedores.',
 'Atende: preserva os dois agentes introduzidos por by nas construções passivas e os apresenta na ordem solicitada.'],
[source('British Council LearnEnglish — Passives','https://learnenglish.britishcouncil.org/free-resources/grammar/b1-b2/passives','Seções Grammar explanation e How we make the passive: foco no objeto da ação, construção com be+particípio e agente introduzido por by. Somente a explicação institucional foi usada; comentários de leitores não fundamentam a questão.')],
english_ref('Compreensão de informação expressa em texto técnico em inglês e cinco alternativas em português; aplicado à atribuição dos agentes de ações relatadas em voz passiva, sem copiar a passagem de imprensa.'),
'INGLÊS TÉCNICO.',
'Identificar agentes de duas ações e distinguir o remetente dos destinatários em construções passivas contextualizadas.')

def source_line(s):
 parts=[s['titulo']]
 if s.get('url'): parts.append(s['url'])
 if s.get('arquivo'): parts.append(s['arquivo'])
 parts.append(s['localizador'])
 return '- '+' | '.join(parts)

def write_all():
 assert len(Q)==len(RECORDS)==16
 assert {q['id'] for q in Q}==set(RECORDS)
 assert not (BASE/'retornos-elab-a.json').exists(), 'Entrega já confirmada; alterações posteriores exigem nova versão.'
 for q in Q:
  assert not (ROOT/RECORDS[q['id']]['pasta']/'controle.txt').exists(), 'ID reservado já contém controle; não sobrescrever.'
 deliveries={code:{'elaborador':code,'responsavel':OWNER,'questoes':[]} for code in TASKS}
 returns=[]
 for q in Q:
  qid=q['id']; record=RECORDS[qid]; task=TASKS[record['codigo']]; detail=DETAILS[qid]
  folder=ROOT/record['pasta']; version=folder/'v01'; version.mkdir(parents=True,exist_ok=False)
  qpath=record['pasta']+'/v01/questao.txt'; kpath=record['pasta']+'/v01/gabarito-comentado.txt'
  qt='\n'.join([f"ID: {qid}",'Versão: v01',f"Matéria: {q['materia']}",f"Tópico: {q['topico']}",'','ENUNCIADO',q['enunciado'],'',*[f"{l}) {q['alternativas'][l]}" for l in 'ABCDE'],''])
  ref=q['referenciasEstilo'][0]
  rt=[f"ID: {qid}",'Versão: v01',f"Gabarito proposto: {q['gabarito']}",f"O que o comando pede: {detail['comando']}",'','RESOLUÇÃO',q['resolucao'],'','ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',*[f"{l}) {q['justificativas'][l]}" for l in 'ABCDE'],'','FONTES TÉCNICAS CONSULTADAS',*[source_line(s) for s in detail['tecnicas']],'','REFERÊNCIAS REAIS DE ESTILO FCC',f"- Órgão, cargo e ano: {ref['orgao']}; {ref['cargo']}; {ref['ano']}.",f"- Caderno, questão e página: {ref['caderno']}; {ref['questao']}; {ref['pagina']}.",f"- Origem verificável: {ref['origem']}",f"- Característica observada e aplicação nesta questão autoral: {ref['caracteristicaAplicada']}",f"- Limites da referência: {ref['limites']}",'','VERIFICAÇÕES REALIZADAS',*[f'- {v}' for v in q['verificacoes']],'','PENDÊNCIAS','Nenhuma de elaboração; aguardando os três perfis independentes de conformidade.','']
  control=[f'ID: {qid}',f"Matéria: {record['codigo']} - {q['materia']}",f"Arquivo do elaborador: {task['perfil']}",f"Tópico do conteúdo: {detail['trecho']}",f"Objetivo da questão: {detail['comando']}",'Tarefa de origem: SIM-004; IDs, quantidades e tópicos reservados pelo coordenador.',f'Responsável pela elaboração: {OWNER}',f"Dificuldade estimada: {q['dificuldadeEstimada']}",'Estado: PENDENTE_AUDITORIA','Versão atual completa: v01','Versão em elaboração: nenhuma',f'Enunciado atual: {qpath}',f'Gabarito atual: {kpath}','Pendências: nenhuma de elaboração; aguardando auditorias independentes.','Histórico:',f'- {DATE} | v01 | Elaboração autoral completa com fontes primárias e referência editorial FCC; {OWNER}.','']
  (version/'questao.txt').write_text(qt,encoding='utf-8')
  (version/'gabarito-comentado.txt').write_text('\n'.join(rt),encoding='utf-8')
  (folder/'controle.txt').write_text('\n'.join(control),encoding='utf-8')
  deliveries[record['codigo']]['questoes'].append(q)
  returns.append({'simulado':'SIM-004','responsavel':OWNER,'papel':'ELABORADOR','questao':qid,'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','controle':record['controle'],'enunciado':qpath,'gabaritoComentado':kpath,'pendencias':'nenhuma de elaboração; aguardando auditorias'})
 for code,d in deliveries.items():
  assert len(d['questoes'])==TASKS[code]['quantidade']
  (BASE/'entregas'/f'{code}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 (BASE/'retornos-elab-a.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(json.dumps({'simulado':'SIM-004','responsavel':OWNER,'total':len(Q),'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','letras':dict(Counter(q['gabarito'] for q in Q))},ensure_ascii=True))

if __name__=='__main__':
 write_all()
