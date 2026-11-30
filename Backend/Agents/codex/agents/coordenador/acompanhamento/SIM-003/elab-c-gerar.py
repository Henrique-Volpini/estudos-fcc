import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
AUTHOR='/root/elab_c'
DATE='2026-11-30'
plan=json.loads((BASE/'plano.json').read_text(encoding='utf-8-sig'))
tasks={t['codigo']:t for t in plan['elaboradores'] if t['responsavel']==AUTHOR}
reservas={q['id']:q for q in plan['questoes'] if q['responsavel']==AUTHOR}
LETTERS='ABCDE'
FCC_PATH='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL='https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
CONTENT_PATH='Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'

def source(title,url,locator):
    return {'titulo':title,'url':url,'localizador':locator+' Consulta efetiva via web em '+DATE+'.'}

Q=[]
def add(code,idx,text,options,key,resolution,comments,srcs,refq=32,refpage=8,style=None,difficulty='média'):
    task=tasks[code]; qid=task['ids'][idx]
    assert len(options)==len(comments)==5
    if style is None: style='Cenário profissional delimitado, comando direto e cinco afirmações comparáveis sobre o mecanismo apresentado.'
    reference={'orgao':'Tribunal Regional do Trabalho da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo 001','questao':refq,'pagina':refpage,'origem':FCC_PATH+'; PDF em '+FCC_URL,'caracteristicaAplicada':style,'limites':'Comparação editorial com a questão indicada; a prova não fundamenta a técnica da questão autoral. Cópia secundária identificada em fontes.json; não implica frequência medida nem integridade certificada pela FCC.'}
    fcc={'titulo':'FCC — TRT4, Analista Judiciário — Tecnologia da Informação, 2022, A14, Tipo 001','url':FCC_URL,'arquivo':FCC_PATH,'localizador':f'{FCC_PATH}, seção === PAGINA {refpage} ===, questão {refq}. {style} Leitura local em {DATE}; referência exclusivamente editorial.'}
    scoped={'titulo':'Conteúdo programático local — Desenvolvimento de Sistemas','arquivo':CONTENT_PATH,'localizador':CONTENT_PATH+'; bloco '+task['materia']+'. Delimita o escopo; não é certificação técnica.'}
    q={'id':qid,'numero':reservas[qid]['numero'],'materia':task['materia'],'topico':task['topicos'][idx],'versao':'v01','enunciado':text,'alternativas':dict(zip(LETTERS,options)),'gabarito':key,'resolucao':resolution,'justificativas':dict(zip(LETTERS,comments)),'fontes':srcs+[fcc,scoped],'autor':AUTHOR,'dificuldadeEstimada':difficulty,'referenciasEstilo':[reference],'verificacoes':['Documental: fontes primárias indicadas efetivamente abertas via web em '+DATE+'; cotejadas com as premissas e a solução.','Analítica: conferência individual de A a E e da unicidade da resposta nas condições declaradas. Não houve execução de software ou experimento de rede para esta questão.','Editorial: leitura da questão FCC indicada e comparação com objetivos e enunciados de SIM-001 e SIM-002; recorte novo no rodízio.']}
    Q.append(q)

add('07',0,
'Uma equipe mantém uma infraestrutura por arquivos declarativos versionados. A configuração aprovada estabelece três réplicas de um serviço. Durante uma intervenção, um administrador altera diretamente o ambiente para quatro réplicas, sem atualizar os arquivos. A equipe decide que a configuração aprovada continuará sendo a referência desejada e que mudanças deverão passar por revisão.\n\nNesse contexto, o tratamento compatível com infraestrutura como código é',
['registrar quatro réplicas apenas no estado observado e considerar encerrada a divergência em relação à configuração aprovada.',
 'identificar a divergência, revisar o plano que compara configuração e ambiente e aplicar a reconciliação aprovada para três réplicas.',
 'alterar automaticamente os arquivos para quatro réplicas, incorporando a intervenção sem passar pelo processo de revisão.',
 'eliminar o registro de estado para que a próxima aplicação trate o serviço existente como recurso ainda não gerenciado.',
 'manter os arquivos com três réplicas e executar as próximas ampliações diretamente no ambiente, sem registrar as intervenções.'],
'B',
'A alteração fora do fluxo criou drift entre a declaração e o ambiente. Como a decisão é preservar três réplicas como estado desejado, o fluxo deve detectar a diferença, revisar seus efeitos e aplicar a reconciliação. Atualizar somente a representação do estado observado não altera a declaração aprovada nem resolve, por si, a divergência.',
['Não atende: conhecer ou registrar o estado real não transforma quatro réplicas no estado desejado aprovado.',
 'Atende: combina detecção do drift, revisão dos efeitos e retorno ao estado desejado explicitamente mantido pela equipe.',
 'Não atende: troca a referência desejada sem a revisão exigida no cenário, em vez de reconciliar o ambiente com ela.',
 'Não atende: remover o vínculo de gerenciamento não equivale a reconciliar o recurso e pode levar a propostas inadequadas de criação.',
 'Não atende: perpetua alterações fora do fluxo e amplia a diferença entre os arquivos versionados e o ambiente.'],
[source('HashiCorp — Manage resource drift','https://developer.hashicorp.com/terraform/tutorials/state/resource-drift','Introdução; Run a refresh-only plan; Add the security group to configuration. Distingue estado observado, configuração e reconciliação, sem exigir sintaxe Terraform no enunciado.')])

add('07',1,
'Uma imagem é construída com Docker a partir do Dockerfile abaixo, em um único estágio.\n\nFROM node:22-alpine\nWORKDIR /app\nCOPY package.json package-lock.json ./\nRUN npm ci\nCOPY src/ ./src/\nRUN npm run build\n\nEntre duas construções, somente o conteúdo de um arquivo em src/ é alterado. A imagem base permanece exatamente a mesma, os dois arquivos de dependências não mudam, o cache anterior está disponível e nenhuma opção de desativação de cache é usada. Não há outras entradas de construção.\n\nNessas condições,',
['o cache de RUN npm ci é invalidado, mas o de COPY src/ pode ser reutilizado porque o caminho de origem permanece igual.',
 'o cache de todas as instruções é invalidado, pois uma mudança no contexto afeta também as instruções anteriores a ela.',
 'o cache de COPY src/ permanece válido, mas o de RUN npm run build é invalidado porque comandos RUN não admitem cache.',
 'o cache de RUN npm ci pode ser reutilizado, enquanto COPY src/ e a instrução RUN posterior precisam produzir novas camadas.',
 'o cache das duas instruções RUN pode ser reutilizado, pois seus textos não mudaram, apesar da alteração na camada intermediária.'],
'D',
'As entradas de COPY package.json package-lock.json permanecem iguais, assim como sua cadeia anterior; a camada de instalação pode ser reaproveitada. A alteração de conteúdo em src/ invalida COPY src/. A invalidação alcança as instruções posteriores na cadeia, incluindo RUN npm run build, mesmo que o texto desse RUN permaneça igual.',
['Não atende: o conteúdo copiado, e não apenas o nome do diretório, participa da decisão de cache. A instalação vem antes da mudança.',
 'Não atende: mudanças em entradas usadas por uma instrução posterior não invalidam indiscriminadamente camadas anteriores independentes.',
 'Não atende: COPY src/ foi afetado; RUN admite cache quando sua instrução e dependências anteriores permanecem compatíveis.',
 'Atende: a camada de dependências conserva suas entradas; a cópia do código alterado e a compilação posterior ficam fora do cache anterior.',
 'Não atende: uma instrução RUN posterior depende da cadeia de camadas anterior, que mudou com COPY src/.'],
[source('Docker Docs — Build cache invalidation','https://docs.docker.com/build/cache/invalidation/','General rules; RUN instructions. Conferidas as regras para COPY, camadas anteriores e instruções subsequentes.')],43,10,'Fragmento técnico completo seguido de cinco alternativas que descrevem seu resultado; o exemplo FCC apresenta XML/JSON e orienta somente a organização editorial.')

add('07',2,
'Uma implantação canário encaminha 5% das requisições para uma versão candidata. A política exige, para ampliar o tráfego, taxa de erros de no máximo 0,5% e latência p95 de no máximo 300 ms na candidata. Se qualquer limite for ultrapassado, a candidata deve ser retirada do tráfego. A janela de observação já foi considerada suficiente e representativa.\n\nNa janela, a versão de controle recebeu 10.000 requisições, com 10 erros e p95 de 240 ms; a candidata recebeu 500 requisições, com 10 erros e p95 de 270 ms.\n\nAplicando exclusivamente essa política, a decisão correta é',
['retirar a candidata do tráfego, pois sua taxa de erros é 2%, superior ao limite, embora a latência esteja dentro do permitido.',
 'ampliar a candidata, pois a quantidade absoluta de erros é igual à do controle e a latência está dentro do permitido.',
 'ampliar a candidata, pois sua taxa de erros é 0,2% e ambas as métricas atendem aos limites de promoção.',
 'retirar a candidata do tráfego, pois sua taxa de erros é 0,1%, mas sua latência p95 excede 300 ms.',
 'manter a candidata em 5%, pois a taxa conjunta de erros das duas versões é inferior a 0,5%.'],
'A',
'A taxa da candidata é 10/500 × 100 = 2%. Seu p95, de 270 ms, atende ao limite de 300 ms, mas a regra exige os dois critérios. Como 2% supera 0,5%, a política determina retirar a candidata. A taxa do controle é 10/10.000 × 100 = 0,1%; a igualdade da contagem bruta não implica taxas iguais.',
['Atende: calcula a taxa no denominador da candidata e aplica a condição de retirada por qualquer limite excedido.',
 'Não atende: dez erros em quinhentas requisições têm peso diferente de dez em dez mil; a candidata excede o limite.',
 'Não atende: dez divididos por quinhentos correspondem a 2%, não a 0,2%.',
 'Não atende: inverte os resultados. A latência de 270 ms é menor que 300 ms e a taxa da candidata é 2%.',
 'Não atende: a política avalia a candidata separadamente e não permite compensar seu resultado com o tráfego do controle.'],
[source('Google — The Site Reliability Workbook, Chapter 16: Canarying Releases','https://sre.google/workbook/canarying-releases/','Definição de canarying; Selecting and Evaluating Metrics; Metrics Should Be Representative and Attributable. O cenário fixa seus próprios limites; a fonte não prescreve os números utilizados.')],57,13,'Cenário técnico com valores suficientes e comando para determinar a consequência; cinco respostas comparáveis sobre o resultado calculado.')

add('08',0,
'Um escalonador utiliza Round Robin com quantum de 2 ms, uma única CPU e custo de troca de contexto nulo. Os processos P, Q e R chegam em t = 0, entram nessa ordem na fila e precisam, respectivamente, de 5, 3 e 1 ms de CPU. Não realizam entrada/saída, não chegam outros processos e um processo não concluído volta ao final da fila ao esgotar o quantum.\n\nOs instantes de conclusão de P, Q e R, em milissegundos a partir de t = 0, são, respectivamente,',
['5, 8 e 9.', '8, 9 e 5.', '9, 7 e 8.', '7, 8 e 9.', '9, 8 e 5.'],
'E',
'A execução ocorre em P: 0–2; Q: 2–4; R: 4–5, concluindo R; P: 5–7; Q: 7–8, concluindo Q; P: 8–9, concluindo P. Logo P, Q e R terminam em 9, 8 e 5 ms. O processo que necessita de menos que o quantum libera a CPU assim que termina.',
['Não atende: corresponde à execução completa de P antes de Q e R, sem a alternância exigida pelo quantum.',
 'Não atende: após P executar de 5 a 7, Q está à frente dele na fila e conclui em 8; P termina em 9.',
 'Não atende: R recebe a CPU na primeira rodada e termina em 5. Q ainda precisa executar o intervalo 7–8.',
 'Não atende: P ainda possui 1 ms após o intervalo 5–7 e deve aguardar Q, que estava na fila.',
 'Atende: os intervalos de execução indicados na resolução respeitam a ordem da fila e o quantum, com término antecipado de R e Q.'],
[source('Remzi e Andrea Arpaci-Dusseau — Operating Systems: Three Easy Pieces','https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched.pdf','Capítulo 7, Scheduling: Introduction, seção 7.7 Round Robin, páginas impressas 7–8 do capítulo. Conceito de quantum e alternância; dados e linha do tempo são autorais.')],57,13,'Comando de determinação de valor com alternativas numéricas curtas; adaptação editorial para uma tupla de três instantes.',difficulty='difícil')

add('08',1,
'Em um servidor Linux, uma equipe compara duas alternativas: executar dois containers Linux convencionais diretamente no mesmo host, sem isolamento baseado em hipervisor, ou executar duas máquinas virtuais completas, cada qual com seu sistema operacional convidado.\n\nQuanto ao kernel utilizado pelos ambientes, é correto afirmar que',
['os containers possuem kernels próprios, enquanto as máquinas virtuais utilizam obrigatoriamente o kernel do host.',
 'os containers e as máquinas virtuais utilizam o kernel do host, diferindo apenas no formato de suas imagens de disco.',
 'os containers compartilham o kernel do host, enquanto cada máquina virtual executa o kernel de seu sistema convidado.',
 'os containers compartilham entre si um kernel incluído na imagem, enquanto cada máquina virtual utiliza o kernel do host.',
 'os containers executam um kernel por aplicação, enquanto as máquinas virtuais compartilham o kernel de um único convidado.'],
'C',
'No cenário descrito, o container é um conjunto de processos isolados por mecanismos do kernel Linux do host; sua imagem não inicializa outro kernel. Uma máquina virtual completa dispõe de um sistema convidado com kernel próprio sobre a virtualização. A exclusão de mecanismos baseados em hipervisor no caso dos containers evita confusão com modos de isolamento que acrescentam VMs.',
['Não atende: inverte a diferença entre isolamento de processos por containers e virtualização de um sistema operacional completo.',
 'Não atende: uma máquina virtual completa inicializa seu sistema convidado, incluindo o kernel, e não apenas outro disco.',
 'Atende: expressa o compartilhamento no caso convencional de containers e a presença do kernel convidado em cada VM.',
 'Não atende: os containers usam o kernel do host, não um kernel de suas imagens; VMs completas inicializam seus kernels convidados.',
 'Não atende: containers convencionais não inicializam um kernel por aplicação, e duas VMs completas não precisam compartilhar um convidado.'],
[source('Docker — What is a container?','https://docs.docker.com/learn/content/what-is-a-container/','Containers versus virtual machines. Distingue processo isolado com kernel compartilhado e VM com kernel convidado. O cenário restringe-se a containers Linux convencionais.')])

add('09',0,
'Um host H tem IPv4 192.0.2.10/24 e gateway padrão 192.0.2.1 em uma LAN Ethernet. Ele deve enviar um datagrama IPv4 ao servidor 198.51.100.20, situado em outra rede. A tabela de rotas seleciona o gateway informado; não há outra rota, NAT, proxy ARP ou túnel. A entrada ARP do gateway está ausente e H já conhece o endereço IP do servidor.\n\nPara a transmissão do primeiro quadro de dados nessa LAN, H deve',
['resolver por ARP o MAC de 198.51.100.20 e usar esse MAC como destino do quadro, preservando o IP final do servidor.',
 'resolver por ARP o MAC de 192.0.2.1 e substituir o IP de destino do datagrama por 192.0.2.1.',
 'consultar o DNS para obter o MAC de 192.0.2.1 e preservar 198.51.100.20 como IP de destino do datagrama.',
 'resolver por ARP o MAC de 192.0.2.1 e usar esse MAC no quadro, preservando 198.51.100.20 como IP de destino.',
 'usar o MAC de broadcast no quadro de dados e manter esse endereço de enlace como destino até a rede remota.'],
'D',
'A seleção de rota define 192.0.2.1 como próximo salto na LAN. O ARP resolve o endereço de enlace desse próximo salto. No quadro de dados, o MAC de destino é o do gateway; no datagrama, o IP de destino continua sendo 198.51.100.20. O pedido ARP pode ser broadcast, o que não transforma o quadro de dados em broadcast nem alcança por ARP a rede remota.',
['Não atende: o servidor não está na LAN diretamente conectada; o próximo salto selecionado é o gateway local.',
 'Não atende: o MAC do gateway é adequado, mas o endereço IP final do datagrama não é trocado pelo IP do próximo salto.',
 'Não atende: DNS resolve nomes e registros, não substitui a resolução ARP do MAC de um vizinho Ethernet.',
 'Atende: distingue o destino de enlace do primeiro salto e o destino IP final do datagrama.',
 'Não atende: confunde o broadcast do pedido de resolução com o quadro de dados e com encaminhamento entre redes.'],
[source('IETF — RFC 826: An Ethernet Address Resolution Protocol','https://www.rfc-editor.org/rfc/rfc826','Seção Packet Generation, trecho em que o roteamento seleciona o próximo salto e a resolução obtém o endereço Ethernet desse alvo local.')])

add('09',1,
'Em uma conexão TCP já estabelecida, o receptor espera o byte de número de sequência 4000. Ele recebe integralmente, sem lacunas ou duplicações, dois segmentos de dados: o primeiro começa em 4000 e transporta 600 bytes; o segundo começa em 4600 e transporta 300 bytes. Não há SYN nem FIN nesses segmentos.\n\nAo reconhecer cumulativamente todos esses dados, o valor do campo Acknowledgment Number enviado pelo receptor é',
['4900.', '4899.', '4600.', '900.', '4002.'],
'A',
'O primeiro segmento contém os bytes 4000 a 4599. O segundo contém os bytes 4600 a 4899. O reconhecimento cumulativo informa o próximo byte esperado, não o último recebido: 4000 + 600 + 300 = 4900. Não há consumo adicional de número de sequência por SYN ou FIN no cenário.',
['Atende: 4900 é o próximo número de sequência esperado após receber continuamente os 900 bytes.',
 'Não atende: 4899 é o último byte recebido, mas o campo ACK aponta o próximo esperado.',
 'Não atende: 4600 reconheceria apenas o primeiro segmento; o segundo também foi recebido integralmente.',
 'Não atende: 900 é a quantidade de bytes recebidos, não o valor absoluto do próximo número de sequência.',
 'Não atende: TCP numera bytes; o reconhecimento não avança apenas uma unidade por segmento recebido.'],
[source('IETF — RFC 9293: Transmission Control Protocol','https://www.rfc-editor.org/rfc/rfc9293','Seção 3.4 Sequence Numbers. ACK X confirma todos os octetos anteriores a X; numeração é por octeto de dados.')],57,13,'Problema numérico de protocolo com comando direto e cinco valores alternativos; preserva o formato editorial, com protocolo e dados autorais.')

add('09',2,
'Uma aplicação envia dois registros, cada um em um datagrama UDP distinto. O receptor dispõe de buffers suficientes para receber cada datagrama integralmente. Não há, na aplicação, confirmação, retransmissão, numeração ou reordenação dos registros.\n\nQuanto ao serviço oferecido pelo UDP, é correto afirmar que',
['os dois registros são convertidos em fluxo de bytes, e o receptor deve reconstruir os limites usando separadores da aplicação.',
 'os limites dos datagramas são preservados, mas a aplicação pode precisar tratar perda, duplicação ou chegada fora de ordem.',
 'os limites dos datagramas são preservados, e o protocolo retransmite os registros cujo recebimento não foi confirmado.',
 'os registros são entregues na ordem de envio, mas o protocolo pode reuni-los em um único datagrama na recepção.',
 'os registros são entregues uma única vez, mas a aplicação deve confirmar cada um para liberar a conexão UDP.'],
'B',
'UDP oferece transporte por datagramas, preservando suas fronteiras, em vez do fluxo de bytes do TCP. Por si, não garante entrega, proteção contra duplicatas ou ordem. A aplicação descrita não acrescenta mecanismos para essas propriedades, e UDP não exige estabelecimento ou liberação de uma conexão por confirmações de registros.',
['Não atende: descreve fluxo de bytes; UDP mantém os datagramas como unidades de transporte.',
 'Atende: mantém a unidade de mensagem e distingue essa propriedade das garantias que UDP não oferece.',
 'Não atende: UDP não dispõe do mecanismo de confirmação e retransmissão de dados afirmado na alternativa.',
 'Não atende: não há garantia de ordem e o protocolo não transforma os dois datagramas recebidos em um único registro.',
 'Não atende: UDP não garante entrega única nem exige liberação de conexão por ACKs da aplicação.'],
[source('IETF — RFC 768: User Datagram Protocol','https://www.rfc-editor.org/rfc/rfc768','Introduction; Fields — Length; User Interface. Modo datagrama, ausência de garantia de entrega e de proteção contra duplicação; interface de envio e recepção por datagrama.')])

add('10',0,
'Um enlace deve adequar rajadas de tráfego a um perfil de taxa contratado. Foram avaliadas duas configurações: I mantém temporariamente pacotes excedentes em um buffer, liberando-os depois na taxa permitida; II descarta imediatamente os pacotes classificados como excedentes, sem aguardar sua conformação. Considere que o buffer de I tem capacidade suficiente durante a rajada analisada.\n\nAs configurações I e II correspondem, respectivamente, a',
['policing e shaping, sendo I responsável por descartar e II por retardar o tráfego excedente.',
 'classificação e marcação, sendo I responsável por escolher a fila e II por modificar o campo DSCP.',
 'shaping e marcação, sendo I responsável por retardar e II por alterar a prioridade do tráfego.',
 'policing e classificação, sendo I responsável por limitar a taxa e II por escolher a classe de serviço.',
 'shaping e policing, sendo I responsável por retardar e II por descartar o tráfego excedente.'],
'E',
'Shaping pode conformar o fluxo adiando pacotes em uma fila. No policiamento descrito em II, os pacotes fora do perfil são descartados. Não se afirma que todo policiamento só possa descartar, nem que um shaper nunca descarte: o cenário fixa as ações e assegura espaço no buffer na rajada considerada.',
['Não atende: os nomes são trocados e a explicação também contraria as ações explicitamente descritas em I e II.',
 'Não atende: a descrição envolve retenção e descarte, não somente identificação de classes e alteração de marcações.',
 'Não atende: I é shaping, mas II elimina o pacote; não apenas altera um campo de prioridade.',
 'Não atende: I retém os pacotes para conformação e II os descarta; II não se limita a classificar.',
 'Atende: associa corretamente retenção para conformação e descarte dos pacotes fora do perfil.'],
[source('IETF — RFC 2475: An Architecture for Differentiated Services','https://www.rfc-editor.org/rfc/rfc2475','Seções 2.3.3.3 Shapers e 2.3.3.4 Droppers, página 17. Retardo por shaping; descarte como policiamento; possibilidade de descarte por falta de buffer fora das premissas do cenário.')],58,13,'Contexto de qualidade de serviço com alternativas técnicas comparáveis; os dois comportamentos e sua associação são autorais.')

add('10',1,
'Uma instituição precisa de dois serviços de e-mail. O primeiro deve transferir mensagens entre servidores de correio. O segundo deve permitir que o cliente de um usuário consulte e manipule pastas e sinalizadores de mensagens mantidas no servidor, preservando a possibilidade de sincronização entre dispositivos.\n\nOs protocolos adequados para o primeiro e o segundo serviço são, respectivamente,',
['IMAP e SMTP.', 'SMTP e DNS.', 'SMTP e IMAP.', 'POP3 e SMTP.', 'IMAP e POP3.'],
'C',
'SMTP fornece transporte e transferência de correio entre servidores. IMAP fornece acesso e manipulação de mensagens e pastas no servidor, incluindo sinalizadores e sincronização. O cenário não pede resolver nomes de domínio nem um protocolo apenas para obtenção de mensagens; por isso os papéis descritos determinam a dupla SMTP/IMAP.',
['Não atende: inverte o transporte de correio por SMTP e o acesso às caixas por IMAP.',
 'Não atende: SMTP atende ao primeiro serviço, mas DNS não é protocolo de manipulação de pastas de uma caixa postal.',
 'Atende: associa SMTP à transferência e IMAP à consulta/manipulação das caixas e sincronização dos clientes.',
 'Não atende: POP3 não é protocolo de transferência entre servidores, e SMTP não fornece a manipulação de pastas solicitada.',
 'Não atende: IMAP não exerce o primeiro papel; POP3 não oferece o conjunto de manipulação de pastas solicitado no segundo.'],
[source('IETF — RFC 5321: Simple Mail Transfer Protocol','https://www.rfc-editor.org/rfc/rfc5321','Abstract e seção 1.1 Transport of Electronic Mail. Transporte de mensagens entre servidores.'),source('IETF — RFC 9051: Internet Message Access Protocol (IMAP) — Version 4rev2','https://www.rfc-editor.org/rfc/rfc9051','Abstract. Acesso, pastas, flags, sincronização e distinção em relação ao envio de correio.')],33,8,'Dois papéis técnicos explicitados, com comando de associação correta e respectivamente; alternativas formadas por pares de tecnologias.')

add('11',0,
'Uma aplicação HTTPS é publicada atrás de um firewall que, no cenário, decide permitir ou bloquear conexões apenas por endereços IP, portas e protocolo de transporte. Uma conexão permitida pode conter um parâmetro HTTP com padrão de ataque à aplicação. A equipe deseja inspecionar o conteúdo das requisições web antes de encaminhá-las ao backend, com acesso autorizado ao HTTP decifrado.\n\nA medida que acrescenta esse controle ao cenário é',
['restringir no firewall a porta de destino a 443, passando a considerar o parâmetro HTTP na mesma regra de transporte.',
 'posicionar e configurar um WAF para examinar as requisições HTTP e aplicar regras sobre seus parâmetros, mantendo os controles de rede.',
 'substituir o firewall por um resolvedor DNS filtrante, usando o nome da aplicação para decidir sobre o conteúdo de cada parâmetro.',
 'ampliar o prazo de validade do certificado TLS, permitindo que o firewall infira o conteúdo dos parâmetros pela identidade do servidor.',
 'registrar no servidor a porta TCP de origem do cliente, usando esse número como representação do conteúdo dos parâmetros recebidos.'],
'B',
'O firewall foi expressamente limitado a informações de rede e transporte. Um WAF com acesso ao HTTP pode inspecionar aspectos da requisição, incluindo parâmetros, e aplicar regras específicas. Ele acrescenta uma camada de defesa; não elimina a necessidade de corrigir o código nem transforma números de porta ou certificados em análise de conteúdo.',
['Não atende: limitar a porta a 443 não adiciona inspeção de parâmetros ao firewall com o escopo declarado.',
 'Atende: adiciona análise no nível HTTP, nas condições de decifragem autorizada fixadas pelo enunciado.',
 'Não atende: filtrar a resolução do nome não equivale a inspecionar parâmetros de requisições que já chegam ao serviço.',
 'Não atende: o prazo de validade do certificado não permite deduzir o conteúdo das mensagens cifradas nem analisar seu significado.',
 'Não atende: a porta de origem identifica um endpoint de transporte e não representa o texto dos parâmetros HTTP.'],
[source('AWS — What is AWS WAF?','https://docs.aws.amazon.com/waf/latest/developerguide/what-is-aws-waf.html','Seção What is AWS WAF?: monitoramento de HTTP/HTTPS e condições sobre query strings. Usada para fundamentar a capacidade de WAF, sem exigir produto específico.'),source('OWASP — Virtual Patching Cheat Sheet','https://cheatsheetseries.owasp.org/cheatsheets/Virtual_Patching_Cheat_Sheet.html','Virtual Patching Tools e Implementation/Testing Phase. WAF como filtro de camada de aplicação; não substitui correção definitiva.')])

add('11',1,
'Uma instituição adota Zero Trust. Um notebook corporativo, conectado à LAN interna, possui uma sessão autenticada válida. Antes de conceder acesso a um novo recurso sensível, o mecanismo de política recebe informação de que esse dispositivo deixou de atender à postura de segurança exigida. A política estabelece que o recurso só pode ser acessado por dispositivos conformes.\n\nNessas condições, o mecanismo deve',
['conceder o acesso porque a localização na LAN interna fornece a confiança necessária até o encerramento da sessão.',
 'conceder o acesso porque o vínculo de propriedade do notebook prevalece sobre a política de postura do dispositivo.',
 'conceder o acesso e registrar o desvio, pois a autenticação válida substitui a autorização para novos recursos.',
 'conceder o acesso após repetir a senha do usuário, mantendo a postura do dispositivo fora da decisão de autorização.',
 'negar o acesso ao recurso conforme a política, considerando o estado do dispositivo além da identidade autenticada.'],
'E',
'Zero Trust não concede confiança implícita apenas pela localização de rede ou pela propriedade do dispositivo. A autenticação da identidade não substitui a decisão de autorização sobre um recurso. Diante da política declarada e da informação de não conformidade, a decisão é negar esse acesso, ainda que a sessão permaneça válida para outros fins.',
['Não atende: estar dentro da LAN não basta para dispensar as condições da política de acesso ao recurso.',
 'Não atende: a propriedade corporativa, isoladamente, não prevalece sobre a exigência de conformidade declarada.',
 'Não atende: autenticação e autorização são funções distintas; registrar o desvio não satisfaz a política.',
 'Não atende: repetir a senha não corrige nem dispensa a condição de postura que o cenário exige.',
 'Atende: aplica a política ao recurso considerando a informação atual do dispositivo e a identidade, sem confiança implícita pela rede.'],
[source('NIST — SP 800-207, Zero Trust Architecture','https://csrc.nist.gov/pubs/sp/800/207/final','Abstract: ausência de confiança implícita por localização física/de rede ou propriedade; autenticação e autorização de sujeito e dispositivo antes de acesso ao recurso.')])

add('11',2,
'Uma equipe testa dois sensores de segurança de rede. O sensor X recebe somente cópias de pacotes de uma porta espelhada; sua configuração permite registrar eventos e emitir alertas, sem enviar comandos a outros equipamentos. O sensor Y fica no caminho dos pacotes e pode descartá-los segundo sua política.\n\nConsiderando apenas essas instalações e configurações, é correto afirmar que',
['X e Y podem bloquear diretamente o mesmo pacote original antes de sua entrega, pois ambos recebem conteúdo de rede.',
 'X bloqueia diretamente o pacote original, enquanto Y se limita a observar cópias por estar instalado em linha.',
 'X descarta o pacote original quando elimina sua cópia, enquanto Y precisa de uma porta espelhada para realizar prevenção.',
 'X pode detectar e alertar sem bloquear diretamente o pacote original; Y pode exercer prevenção em linha, sujeita à política configurada.',
 'X pode prevenir apenas tráfego UDP e Y apenas tráfego TCP, pois a posição do sensor determina o protocolo que ele analisa.'],
'D',
'X observa uma cópia e não tem, no cenário, outro canal de ação; portanto pode detectar e alertar, mas descartar a cópia não interrompe o pacote original. Y integra o caminho de encaminhamento e pode rejeitar tráfego. A capacidade de prevenção não significa que toda decisão será correta: falsos positivos e regras precisam ser considerados na operação.',
['Não atende: receber uma cópia não dá a X controle direto sobre o pacote original que percorre outro caminho.',
 'Não atende: troca as posições e capacidades descritas no enunciado.',
 'Não atende: eliminar a cópia não elimina o original, e a prevenção de Y decorre de estar em linha.',
 'Atende: distingue observação passiva de prevenção em linha, sem atribuir a X integrações de bloqueio ausentes do cenário.',
 'Não atende: a posição passiva ou em linha não impõe essa separação entre UDP e TCP.'],
[source('NIST — SP 800-94, Guide to Intrusion Detection and Prevention Systems','https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf','Seção 4.2.2 Network Architectures and Sensor Locations, páginas impressas 4-4 e 4-5; seção 4.3.4 Prevention Capabilities, páginas 4-12 e 4-13. Sensores passivos e em linha; capacidade de descarte de tráfego em linha.')])

add('11',3,
'Uma revisão encontra, no ambiente de produção de uma aplicação, páginas de exemplo desnecessárias, uma conta administrativa com credencial padrão e mensagens de erro que exibem detalhes internos da pilha de execução. O objetivo é reduzir diretamente essas exposições, segundo a categoria A05:2021 do OWASP Top 10.\n\nA ação compatível com esse objetivo é',
['aplicar um processo repetível de hardening que remova exemplos desnecessários, trate contas padrão e limite os detalhes de erro enviados ao cliente.',
 'aumentar o número de réplicas da aplicação, mantendo os mesmos exemplos, credenciais e mensagens para reduzir o impacto de indisponibilidade.',
 'instalar um certificado TLS de maior prazo de validade, mantendo as configurações encontradas para reduzir o custo de manutenção.',
 'reduzir a retenção dos logs de auditoria, mantendo as mensagens detalhadas no cliente para transferir a investigação ao usuário.',
 'adicionar um controle de paginação à API, mantendo a conta administrativa e os exemplos para reduzir o volume de cada resposta.'],
'A',
'A05:2021 trata de configurações inseguras, incluindo recursos desnecessários, credenciais padrão e erros excessivamente informativos. Hardening repetível atua nessas causas. Escalar, paginar ou alterar o certificado pode atender a outros objetivos, mas não remove as exposições descritas. Restringir detalhes no cliente é compatível com preservar registros internos adequados para diagnóstico.',
['Atende: remove os recursos dispensáveis, trata o acesso padrão e evita divulgar informações internas nos erros.',
 'Não atende: replicar a mesma configuração distribui as exposições em vez de eliminá-las.',
 'Não atende: TLS protege o transporte; seu prazo de validade não remove contas padrão nem páginas desnecessárias.',
 'Não atende: reduz evidência de investigação e mantém a divulgação de detalhes internos ao cliente.',
 'Não atende: paginação controla o tamanho de resultados e não trata as configurações inseguras identificadas.'],
[source('OWASP — Top 10:2021, A05 Security Misconfiguration','https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/index.html','Description: unnecessary features, default accounts, stack traces; How to Prevent: repeatable hardening, minimal platform, automated configuration verification. Mantida expressamente a edição 2021.')])

add('12',0,
'Uma instituição define duas iniciativas de migração. Na iniciativa I, transferirá a aplicação e sua pilha atual para máquinas virtuais em nuvem, preservando a arquitetura e sem modificar o código. Na iniciativa II, redesenhará a aplicação para explorar serviços de nuvem, alterando a arquitetura e o código para separar processamento em componentes independentes.\n\nAs estratégias I e II são classificadas, respectivamente, como',
['refactor e rehost.', 'retain e replatform.', 'rehost e refactor.', 'repurchase e retain.', 'replatform e retire.'],
'C',
'I preserva a aplicação ao mudar o ambiente de execução para a nuvem, caracterizando rehost. II modifica arquitetura e código para aproveitar capacidades da nuvem, caracterizando refactor ou re-architect. O cenário não descreve manter a carga na origem, adquirir um produto substituto ou desativar a aplicação.',
['Não atende: inverte a preservação arquitetural de I e a transformação arquitetural de II.',
 'Não atende: I migra a carga e não a retém; II redesenha a arquitetura, indo além de uma simples adaptação de plataforma.',
 'Atende: rehost corresponde à transferência preservando a aplicação e refactor à mudança arquitetural declarada.',
 'Não atende: I não compra produto substituto e II não mantém a carga inalterada na origem.',
 'Não atende: II não aposenta a aplicação; ela será redesenhada para continuar em operação.'],
[source('AWS — About the migration strategies','https://docs.aws.amazon.com/prescriptive-guidance/latest/large-migration-guide/migration-strategies.html','Seções Rehost e Refactor or re-architect. Comparação conceitual de preservação e transformação da aplicação; nenhum serviço AWS específico é exigido.')],33,8,'Associação de dois cenários a duas classificações, com comando respectivamente e cinco pares de termos técnicos.')

add('12',1,
'Uma aplicação usa uma fila gerenciada cujo contrato prevê entrega de mensagens pelo menos uma vez, sem garantia de entrega única. Um consumidor registra a cobrança identificada por operação 782, mas falha antes de confirmar a mensagem; depois, a mesma mensagem é entregue novamente. O contrato não inclui uma transação distribuída entre a fila e o banco de cobranças.\n\nPara evitar uma segunda cobrança nessa situação, a aplicação deve',
['confirmar cada mensagem antes de processá-la, transferindo ao provedor a responsabilidade por recuperar uma cobrança ainda não registrada.',
 'implementar processamento idempotente, associando a identidade da operação ao registro persistente de sua efetivação de forma atômica.',
 'eliminar a identidade da operação na reentrega, para que o consumidor trate o evento como uma nova cobrança independente.',
 'confiar na condição de serviço gerenciado, interpretando a nova entrega como prova de que a cobrança anterior foi desfeita.',
 'proibir novas leituras da fila após qualquer falha, deixando ao provedor a decisão de quais registros de negócio devem ser cobrados.'],
'B',
'A entrega repetida é permitida pelo contrato e a falha entre efeito e confirmação não desfaz o efeito anterior. O consumidor precisa reconhecer a mesma operação e evitar reaplicar sua cobrança. Vincular a identificação e o registro do efeito de modo atômico impede a janela em que duas tentativas tratariam a operação como inédita. Confirmar antes cria risco de perder o processamento após uma falha.',
['Não atende: confirmar antes do efeito pode retirar a mensagem sem a cobrança ter sido concluída; o provedor não assume a transação de negócio.',
 'Atende: a identidade estável e o registro atômico permitem reconhecer repetição sem gerar novo efeito de cobrança.',
 'Não atende: remover a identidade impede detectar que a operação 782 já produziu seu efeito.',
 'Não atende: o contrato admite reentrega e não prevê desfazer automaticamente os registros do banco de cobranças.',
 'Não atende: paralisar leituras não soluciona a duplicação nem atribui ao provedor conhecimento dos efeitos de negócio.'],
[source('AWS — Amazon SQS at-least-once delivery','https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html','Parágrafos de armazenamento redundante e recomendação de aplicações idempotentes. Fundamenta o conceito de entrega pelo menos uma vez; o cenário usa contrato genérico e explicita ausência de transação distribuída.')],32,8,difficulty='difícil')

add('13',0,
'Em um repositório com Git 2.43.0, a branch main possui o histórico linear A—B—C, com HEAD em C. O commit B introduziu uma mudança que deve ser desfeita; C contém uma alteração independente que deve ser preservada. B e C já foram compartilhados. A árvore de trabalho está limpa e não haverá conflito ao aplicar a alteração inversa de B. A equipe exige preservar os commits publicados e registrar o desfazimento em um novo commit.\n\nO comando que atende diretamente a esses requisitos é',
['git reset --hard A', 'git checkout B', 'git cherry-pick B', 'git revert B', 'git restore --source=A .'],
'D',
'git revert B produz, sobre C, um novo commit com a alteração inversa introduzida por B. Os commits A, B e C permanecem no histórico e a alteração independente de C é preservada sob as premissas dadas. Reset move a referência; checkout não desfaz o efeito em main; cherry-pick reaplica a mudança; restore apenas restaura arquivos e não cria o commit inverso requerido.',
['Não atende: move main para A e abandona B e C nessa referência, contrariando a preservação dos commits publicados e de C.',
 'Não atende: selecionar B não cria o commit inverso sobre C e pode deixar o repositório em HEAD destacado.',
 'Não atende: cherry-pick aplica uma mudança no sentido original, em vez de registrar a inversa de B.',
 'Atende: cria um commit que reverte o efeito de B sem reescrever o histórico compartilhado.',
 'Não atende: restaura arquivos a partir de A sem criar diretamente um commit de reversão e pode afetar a alteração de C.'],
[source('Git — git-revert Documentation','https://git-scm.com/docs/git-revert/2.43.0','DESCRIPTION e SYNOPSIS. git revert registra novos commits que revertem mudanças anteriores; pré-condição de árvore limpa. Documentação corrente também consultada para comparação, sem diferença relevante ao comando cobrado.')],47,11,'Cenário administrativo seguido de comando correto entre cinco comandos; o objetivo, comandos e histórico são autorais.')

add('14',0,
'O serviço de Pedidos envia ao serviço de Cobranças um JSON com o campo valorCentavos, inteiro. O contrato documentado estabelece que 1250 representa R$ 12,50. Após uma mudança de serialização, há suspeita de que a comunicação entre as versões implantáveis dos dois serviços esteja convertendo esse valor de forma inadequada. A equipe quer evidência de integração, sem executar uma cobrança real.\n\nO teste que melhor atende a esse objetivo é',
['executar as versões reais dos dois serviços em ambiente controlado, enviar um pedido de 1250 centavos e verificar o valor recebido e registrado na cobrança de teste.',
 'substituir o cliente de Cobranças por um mock que retorna sucesso e verificar somente se o método de Pedidos foi chamado uma vez.',
 'comparar o texto dos dois manuais de interface e considerar a equivalência das descrições como execução da comunicação entre os serviços.',
 'executar um teste unitário de soma de inteiros em Pedidos, sem utilizar o serializador nem o componente de comunicação HTTP.',
 'gerar carga sintética contra um endpoint de saúde de Cobranças e inferir a interpretação monetária a partir do tempo de resposta.'],
'A',
'A hipótese envolve a fronteira real entre serialização do emissor e interpretação do receptor. Um ambiente controlado com as versões dos dois serviços permite observar os dados efetivamente transmitidos e o efeito de teste, sem cobrança real. O valor de referência é R$ 12,50. Mock, documentação isolada, aritmética local e desempenho de health check não exercitam essa integração.',
['Atende: exercita a comunicação relevante e compara entrada, recepção e efeito com uma expectativa observável do contrato.',
 'Não atende: o mock pode esconder justamente a interpretação real do receptor que está sob suspeita.',
 'Não atende: revisão documental é útil, mas não é evidência de execução integrada das versões dos serviços.',
 'Não atende: isola uma operação aritmética e exclui os componentes onde a conversão indevida pode ocorrer.',
 'Não atende: tempo de resposta do endpoint de saúde não verifica serialização nem unidade monetária da operação.'],
[source('Microsoft — Integration tests in ASP.NET Core','https://learn.microsoft.com/en-us/aspnet/core/test/integration-tests?view=aspnetcore-10.0','Introduction to integration tests e sequência Arrange, Act, Assert. Interação de componentes reais e validação de resposta esperada; fonte ilustra o conceito, sem impor ASP.NET ao cenário.')],48,11,'Situação de testes com características que delimitam o objetivo e cinco abordagens concorrentes; compara-se a construção editorial, sem reproduzir o método cobrado no exemplo.')

add('15',0,
'Em um sistema, três mecanismos atuam durante uma tentativa de exportação de dados. I verifica a prova apresentada para confirmar a identidade do usuário. II consulta a política e decide se esse usuário pode exportar aquele conjunto de dados. III registra usuário, operação, conjunto de dados, instante e resultado da decisão para posterior apuração.\n\nOs mecanismos I, II e III correspondem, respectivamente, a',
['autorização, autenticação e auditoria.', 'auditoria, autorização e autenticação.', 'autenticação, auditoria e autorização.', 'autorização, auditoria e autenticação.', 'autenticação, autorização e auditoria.'],
'E',
'I verifica quem é o usuário, função de autenticação. II decide o que a identidade pode fazer sobre um recurso, função de autorização. III conserva o registro do evento para exame posterior, função de auditoria. Um registro de decisão não concede permissão e uma identidade autenticada não obtém, por isso apenas, autorização para todos os dados.',
['Não atende: troca a verificação de identidade de I com a decisão de permissão de II.',
 'Não atende: I não é exame ou registro de eventos, e III não verifica a prova de identidade.',
 'Não atende: I está correto, mas II concede ou nega permissão e III registra o ocorrido, invertidos na alternativa.',
 'Não atende: todos os termos ficam deslocados: identidade em I, permissão em II e registro em III.',
 'Atende: distingue identidade, permissão sobre recurso e trilha de evidências na ordem explicitada.'],
[source('OWASP — Authorization Cheat Sheet','https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html','Introduction: distinção entre autenticação e autorização; Implement Appropriate Logging: registros para investigação e auditoria.')],52,12,'Associação correta e respectivamente entre três elementos explicitamente descritos, com cinco tuplas alternativas; comparação com o comando triplo da referência FCC.')

def write_all():
    assert len(Q)==19
    returns=[]
    for q in Q:
        r=reservas[q['id']]; task=tasks[r['codigo']]
        folder=ROOT/r['pasta']; version=folder/'v01'
        if version.exists(): raise RuntimeError('Não sobrescrever versão existente: '+str(version))
        version.mkdir(parents=True)
        alternatives='\n'.join(k+') '+q['alternativas'][k] for k in LETTERS)
        public=f"ID: {q['id']}\nVersão: v01\nMatéria: {q['materia']}\nTópico: {q['topico']}\n\nENUNCIADO\n{q['enunciado']}\n\n{alternatives}\n"
        (version/'questao.txt').write_text(public,encoding='utf-8')
        analysis='\n'.join(k+') '+q['justificativas'][k] for k in LETTERS)
        sources='\n'.join('- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador'] for s in q['fontes'] if not s['titulo'].startswith('FCC'))
        style=q['referenciasEstilo'][0]
        ref=f"- Órgão, cargo e ano: {style['orgao']}; {style['cargo']}; {style['ano']}.\n- Caderno, questão e página: {style['caderno']}; questão {style['questao']}; página {style['pagina']}.\n- Origem verificável: {style['origem']}.\n- Característica observada e aplicação nesta questão autoral: {style['caracteristicaAplicada']}\n- Limites da referência: {style['limites']}"
        answer=f"ID: {q['id']}\nVersão: v01\nGabarito proposto: {q['gabarito']}\nO que o comando pede: identificar a alternativa que atende corretamente às condições declaradas.\n\nRESOLUÇÃO\n{q['resolucao']}\n\nANÁLISE INDIVIDUAL DAS ALTERNATIVAS\n{analysis}\n\nFONTES TÉCNICAS CONSULTADAS\n{sources}\n\nREFERÊNCIAS REAIS DE ESTILO FCC\n{ref}\n\nVERIFICAÇÕES REALIZADAS\n"+'\n'.join('- '+v for v in q['verificacoes'])+'\n\nPENDÊNCIAS\nNenhuma.\n'
        (version/'gabarito-comentado.txt').write_text(answer,encoding='utf-8')
        scopes={
            '07':'infraestrutura como código; Docker; estratégias de blue/green deployment e canary releases.',
            '08':'alocação de CPU; conceitos de virtualização de servidores; containers em sistemas operacionais.',
            '09':'arquitetura TCP/IP; IPv4 e IPv6; protocolos TCP, UDP, IPsec, ARP, SSH, SMTP, HTTP, FTP, LDAP, DNS, DHCP, POP e IMAP.',
            '10':'serviços de e-mail, DHCP e Web Proxy; QoS para voz, vídeo e dados.',
            '11':'sistemas de proteção: firewall, WAF, UTM, DMZ, proxy, NAC, antivírus e antispam; IDS e IPS; Zero Trust; segurança de APIs e aplicações web conforme OWASP Top 10:2021.',
            '12':'estratégias de migração de aplicações; uso de serviços gerenciados de banco de dados, mensageria, armazenamento e integração.',
            '13':'VERSIONAMENTO DE CÓDIGO COM GIT;',
            '14':'LEVANTAMENTO DE REQUISITOS, TESTES, INTEGRAÇÃO E DOCUMENTAÇÃO TÉCNICA.',
            '15':'GOVERNANÇA DE DADOS, AUTENTICAÇÃO E CONTROLE DE ACESSO.'}
        ep=r['pasta']+'/v01/questao.txt'; ap=r['pasta']+'/v01/gabarito-comentado.txt'
        control=f"ID: {q['id']}\nMatéria: {r['codigo']} - {q['materia']}\nArquivo do elaborador: {task['perfil']}\nTópico do conteúdo: {scopes[r['codigo']]}\nObjetivo da questão: {q['topico']}\nTarefa de origem: SIM-003; plano.json e delegação ao lote C.\nResponsável pela elaboração: {AUTHOR}\nDificuldade estimada: {q['dificuldadeEstimada']}\nEstado: PENDENTE_AUDITORIA\nVersão atual completa: v01\nVersão em elaboração: nenhuma\nEnunciado atual: {ep}\nGabarito atual: {ap}\nPendências: nenhuma de elaboração; aguardam-se as três auditorias independentes.\nHistórico:\n- {DATE}, v01, elaboração autoral concluída por {AUTHOR}; conferências documental, analítica e editorial registradas; sem autoaprovação.\n"
        (folder/'controle.txt').write_text(control,encoding='utf-8')
        returns.append({'simulado':'SIM-003','responsavel':AUTHOR,'papel':'ELABORADOR','questao':q['id'],'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','controle':r['controle'],'enunciado':ep,'gabaritoComentado':ap,'pendencias':'nenhuma de elaboração; aguardando auditorias'})
    for code,task in tasks.items():
        qs=[q for q in Q if q['id'] in task['ids']]
        assert len(qs)==task['quantidade']
        (BASE/'entregas'/f'{code}.json').write_text(json.dumps({'elaborador':code,'responsavel':AUTHOR,'questoes':qs},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (BASE/'retornos-elab-c.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('ELABORACAO_CONCLUIDA',len(Q),'questões; retornos-elab-c.json; v01; pendências de elaboração: nenhuma.')

if __name__=='__main__': write_all()
