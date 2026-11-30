"""Questões autorais do lote C; elaboração, sem emissão de pareceres."""
import json
import re
from pathlib import Path
from collections import Counter

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
OWNER='/root/s4_elab_c'
PLAN=json.loads((BASE/'plano.json').read_text(encoding='utf-8-sig'))
LETTERS='ABCDE'
FCC_FILE='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL='https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
CONTENT='Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'

def source(title,url,location):
 return {'titulo':title,'url':url,'localizador':location+' Consulta em 2026-11-30.'}

S={
 'digest':source('Docker Docs — Image digests','https://docs.docker.com/dhi/explore/security-concepts/digests/','Seções What are Docker image digests? e Why are image digests important?: identidade imutável por conteúdo e tags mutáveis; fundamenta promoção por digest.'),
 'jobs':source('GitHub Docs — Workflow syntax, jobs.<job_id>.needs','https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idneeds','Seção jobs.<job_id>.needs: dependências devem concluir com sucesso; falha ou salto impede dependentes, salvo condição que sobreponha a regra. Complemento: control-jobs-with-conditions, consultado pela web.'),
 'resources':source('Kubernetes Documentation — Resource Management for Pods and Containers','https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/','Seções Requests and limits e How Pods with resource requests are scheduled: o scheduler considera requests e a capacidade do nó; limits disciplinam execução.'),
 'bash':source('GNU — Bash Reference Manual','https://www.gnu.org/software/bash/manual/bash.html#Redirections','Seção 3.6 Redirections: ordem da esquerda para a direita, exemplo de >arquivo 2>&1 versus 2>&1 >arquivo. Trecho primário indexado do manual consultado pelo mecanismo de busca; tentativas de abrir o documento integral retornaram timeout. A evidência legível inclui as duas ordens e a explicação da duplicação de descritores.'),
 'paging':source('Remzi H. Arpaci-Dusseau e Andrea C. Arpaci-Dusseau — Operating Systems: Three Easy Pieces','https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf','Capítulo 18, Paging: Introduction, seção18.1, páginas2–4 do PDF: decomposição em número da página e offset, consulta à tabela e substituição pelo quadro físico.'),
 'ipv4':source('IETF — RFC 791, Internet Protocol','https://www.rfc-editor.org/rfc/rfc791.html','Seções3.1 e3.2, campos Total Length, Flags e Fragment Offset; páginas23–25: offset em unidades de8octetos e fragmentação em fronteiras de8octetos.'),
 'wifi':source('Cisco — IEEE 802.11ax: The Sixth Generation of Wi-Fi White Paper','https://www.cisco.com/c/en/us/products/collateral/wireless/white-paper-c11-740788.html','Seções3.3.1 e3.5.1, OFDMA and resource unit allocation; documento atualizado em03/04/2020. Fundamenta divisão de subportadoras em RUs atribuídas a estações no mesmo PPDU; não extrapola afirmações comerciais de desempenho.'),
 'mpls':source('IETF — RFC 3031, Multiprotocol Label Switching Architecture','https://www.rfc-editor.org/rfc/rfc3031.html','Seções3.9–3.13: pilha de labels, NHLFE, Incoming Label Map e label swapping. O encaminhamento de pacote rotulado usa o label do topo e a operação definida na NHLFE.'),
 'rfc2544':source('IETF — RFC 2544, Benchmarking Methodology for Network Interconnect Devices','https://www.rfc-editor.org/rfc/rfc2544.html','Seções24,26.1 e26.3: duração dos ensaios, throughput como maior taxa sem perda identificada e cálculo percentual da perda de quadros. Documento informativo, sem alegação de certificação de ensaio real.'),
 'snmp':source('IETF — RFC 3411, An Architecture for Describing SNMP Management Frameworks','https://www.rfc-editor.org/rfc/rfc3411.html','Seção3.4.3 securityLevel e convenção SnmpSecurityLevel: noAuthNoPriv, authNoPriv e authPriv. Fundamenta necessidade conjunta de autenticação e privacidade.'),
 'usm':source('IETF — RFC 3414, User-based Security Model for SNMPv3','https://datatracker.ietf.org/doc/html/rfc3414','Seções1.2–1.4: serviços de autenticação, integridade e privacidade no USM. Consulta realizada no Datatracker após resposta429 do RFC Editor.'),
 'ssrf':source('OWASP — Server Side Request Forgery Prevention Cheat Sheet','https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html','Case1, Application layer e Network layer: allowlist de destinos conhecidos, validação dos endereços de conexão e restrições de egress; tratamento de redirecionamentos e DNS. Fonte técnica complementar de prevenção; o recorte A10:2021 é o do conteúdo programático, sem substituí-lo por edição posterior do Top10.'),
 'pkce':source('IETF — RFC 7636, Proof Key for Code Exchange by OAuth Public Clients','https://www.rfc-editor.org/rfc/rfc7636.html','Seções4.1–4.6, principalmente4.3,4.5 e4.6: envio de code_challenge na autorização, code_verifier na troca e comparação S256 antes de emitir tokens.'),
 'hybrid':source('Google — Tink, Hybrid Encryption','https://developers.google.com/tink/hybrid','Introdução e propriedades da primitiva: uso de chave simétrica fresca para o conteúdo, encapsulamento com chave pública do destinatário e desencapsulamento com a privada; não garante por si a identidade do remetente.'),
 'siem':source('Microsoft Learn — What is Microsoft Sentinel SIEM?','https://learn.microsoft.com/en-us/azure/sentinel/overview','Seções Collect data at scale e Detect threats: ingestão de múltiplas fontes e correlação de alertas em incidentes. Exemplo de capacidade de SIEM, sem tornar o produto requisito do edital.'),
 'edr':source('Microsoft Learn — Take response actions on a device','https://learn.microsoft.com/en-us/defender-endpoint/respond-machine-alerts','Seção Isolate devices from the network: resposta de isolamento do endpoint gerenciado. Usada como exemplo documental de capacidade de EDR; condições concretas de autorização e suporte são dadas no enunciado.'),
 'dr':source('AWS Well-Architected — Disaster Recovery objectives','https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/disaster-recovery-dr-objectives.html','Definições de RTO e RPO: atraso máximo aceitável até restauração e janela máxima aceitável desde o ponto recuperável até a interrupção. Aplicação conceitual, sem exigir serviço específico AWS.'),
 'storage':source('AWS Decision Guides — Choosing an AWS storage service','https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-storage-service.html','Seções How storage categories overlap e Definitions: modelos de acesso de objetos, arquivos e blocos. O cenário exclui gateways/camadas de adaptação; não se afirma exclusividade absoluta de uma interface em todos os produtos.'),
 'deploy':source('Kubernetes Documentation — Deployments','https://kubernetes.io/docs/concepts/workloads/controllers/deployment/','Seções Rolling Update Deployment, Max Unavailable, Max Surge e nota sobre Pods em terminação: controle de réplicas disponíveis e excesso durante o rollout; limites inteiros explicitados no cenário.'),
 'tests':source('ISTQB — Certified Tester Foundation Level Syllabus v4.0.1','https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf','Seções4.2.1 e4.2.2, páginas39–40: partições de equivalência e análise de fronteira de2valores, considerando fronteira e vizinho da partição adjacente. Referência técnica de projeto de testes, sem apresentá-la como norma obrigatória do edital.'),
 'quality':source('UK Government — The Government Data Quality Framework','https://www.gov.uk/government/publications/the-government-data-quality-framework/the-government-data-quality-framework','Seção Data quality dimensions: completeness, uniqueness, validity e accuracy. O enunciado adota essas dimensões usuais para classificar defeitos distintos, sem importar legislação britânica.'),
}

DATA=[]
def add(code,index,topic,statement,options,key,resolution,comments,sources,style='concept',difficulty='média',objective=None):
 assert len(options)==len(comments)==5 and key in LETTERS
 task=next(t for t in PLAN['elaboradores'] if t['codigo']==f'{code:02d}')
 qid=task['ids'][index]
 record=next(q for q in PLAN['questoes'] if q['id']==qid)
 DATA.append({'id':qid,'numero':record['numero'],'materia':task['materia'],'topico':topic,'versao':'v01','enunciado':statement.strip(),'alternativas':dict(zip(LETTERS,options)),'gabarito':key,'resolucao':resolution.strip(),'justificativas':dict(zip(LETTERS,comments)),'fontesTecnicas':[S[s] for s in sources],'styleType':style,'autor':OWNER,'dificuldadeEstimada':difficulty,'objetivo':objective or topic,'perfil':task['perfil'],'pasta':record['pasta']})

add(7,0,'Pipelines: identidade do artefato promovido entre ambientes',
'''Uma pipeline construiu a imagem de uma aplicação, identificada pelo digest D1, e os testes de homologação aprovaram essa imagem. Antes da publicação, a tag release passou a apontar para outra imagem, de digest D2. D1 e D2 são distintos e ambas as imagens continuam disponíveis no registro. A política exige implantar em produção exatamente o conteúdo homologado; a configuração específica do ambiente será fornecida em tempo de execução.

Para atender à política quanto à identidade do artefato, a etapa de publicação deve''',
['reconstruir a imagem a partir do mesmo commit, considerando essa origem suficiente para substituir a imagem homologada.',
 'referenciar a tag release no momento do deploy, considerando que a aprovação acompanha o nome da tag.',
 'promover D2 após conferir que sua tag tem o mesmo nome usado durante a homologação de D1.',
 'referenciar explicitamente o digest D1 no deploy, preservando o conteúdo que recebeu a aprovação.',
 'aplicar o mesmo número de versão a D2, usando esse rótulo para equivaler os dois conteúdos.'],
 'D',
 'A aprovação pertence ao conteúdo de digest D1. Tags podem ser reassociadas e não preservam, sozinhas, a identidade do conteúdo testado. O deploy por D1 seleciona a imagem homologada sem reconstrução; a configuração externa prevista não exige uma nova imagem. Isso resolve identidade do artefato, sem significar certificação geral da segurança de D1.',
 ['Não atende: reconstruir pode introduzir diferenças de dependências ou do ambiente de build; o mesmo commit não comprova identidade binária.',
 'Não atende: a tag release foi reassociada a D2 e, nessa publicação, selecionaria conteúdo diferente do homologado.',
 'Não atende: o nome da tag não converte a aprovação de D1 em aprovação de D2, cujos bytes são distintos.',
 'Atende: fixar D1 seleciona o conteúdo aprovado e evita que a mudança de associação da tag escolha D2.',
 'Não atende: um rótulo de versão é metadado; atribuí-lo a D2 não torna seu conteúdo igual ao de D1.'],['digest'])

add(7,1,'Regressão automatizada: dependências de jobs e bloqueio da publicação',
'''Em uma pipeline com as regras de dependência de jobs do GitHub Actions, build produz o pacote. Os jobs unitarios e regressao dependem de build e executam em paralelo depois dele. O job publicar depende apenas de build. A política determina que publicar seja executado somente depois do sucesso dos dois jobs de teste.

Não há continue-on-error, condições if personalizadas, cancelamentos nem outros jobs. Deseja-se alterar somente o campo needs de publicar, sem mudar a execução paralela dos testes. A configuração que implementa essa política é''',
 ['needs: [build, regressao]', 'needs: [unitarios, regressao]', 'needs: [build]', 'needs: [unitarios]', 'needs: []'],
 'B',
 'Um job com needs aguarda o sucesso das dependências especificadas, nas condições declaradas. Publicar deve depender de unitarios e regressao. Ambos já dependem de build, que fica coberto transitivamente. Exigir somente um dos testes permite a publicação independentemente do resultado do outro; não há condição que neutralize o bloqueio por falha.',
 ['Não atende: aguarda regressao, mas não exige sucesso de unitarios, que pode falhar independentemente.',
 'Atende: exige sucesso dos dois testes, mantendo-os paralelos e incluindo a dependência transitiva de build.',
 'Não atende: reproduz a situação inicial e permite publicação antes da conclusão dos testes.',
 'Não atende: exige unitarios, mas uma falha em regressao não integra as dependências de publicar.',
 'Não atende: retira as dependências e não impõe sequer aguardar build ou os testes.'],['jobs'],'code')

add(7,2,'Kubernetes: requests na decisão de agendamento',
'''Um nó Kubernetes dispõe, para novos Pods, de 1500m de CPU e 1Gi de memória, calculados pela capacidade allocatable menos os requests já comprometidos. Um novo Pod possui um único container, com requests de 1000m de CPU e 512Mi de memória e limits de 2000m e 2Gi, respectivamente.

Não há init containers, sidecars, overhead de Pod, alteração por admission controller ou outras restrições de agendamento. O nó está saudável. Considerando exclusivamente CPU e memória, a decisão de agendamento é''',
 ['viável, pois os requests cabem na capacidade ainda não comprometida, embora os limits sejam maiores que essa capacidade.',
 'inviável, pois o scheduler precisa reservar os 2000m do limit de CPU antes de escolher o nó.',
 'inviável, pois o scheduler precisa reservar os 2Gi do limit de memória antes de escolher o nó.',
 'inviável, pois os requests de CPU e memória são somados aos limits para determinar a reserva necessária.',
 'indeterminada até executar o container e medir seu consumo, pois o scheduler reserva a utilização observada.'],
 'A',
 'A seleção do nó usa os requests: 1000m ≤ 1500m e 512Mi ≤ 1Gi. O Pod cabe nesses dois recursos. Os limits não são somados aos requests nem precisam caber integralmente na parcela não comprometida para essa decisão. Eles serão relevantes na execução; a conclusão de agendamento não garante que o container consiga consumir simultaneamente todos os seus limits.',
 ['Atende: ambos os requests cabem; limits maiores não invalidam, por si, essa decisão do scheduler.',
 'Não atende: confunde o teto de execução de CPU com o valor solicitado para agendamento, de1000m.',
 'Não atende: usa o limit de memória como reserva de agendamento, apesar de o request ser512Mi.',
 'Não atende: requests e limits não formam uma reserva aditiva; essa soma contaria limites como pedidos adicionais.',
 'Não atende: o scheduler decide a partir das especificações e compromissos de requests, sem executar primeiro o novo container.'],['resources'])

add(8,0,'Linux/Bash: ordem dos redirecionamentos de descritores',
'''Em uma sessão Bash5 em Linux, os descritores1 e2 apontam inicialmente para o mesmo terminal. O programa relatorio escreve a linha OK na saída padrão e a linha AVISO na saída de erro padrão, sem alterar descritores. O arquivo saida.log pode ser aberto para escrita, não há outras saídas, e noclobber está desabilitado.

São analisadas, em execuções independentes, as seguintes linhas:

I.  relatorio >saida.log 2>&1
II. relatorio 2>&1 >saida.log

Quanto ao destino dessas linhas de saída, ocorre que''',
 ['em I, OK vai para o arquivo e AVISO para o terminal; em II, ambas vão para o arquivo.',
 'em I e em II, ambas vão para o arquivo, pois2>&1 mantém permanentemente unidos os dois descritores.',
 'em I, ambas vão para o terminal; em II, OK vai para o arquivo e AVISO para o terminal.',
 'em I e em II, OK vai para o terminal e AVISO para o arquivo, pois2>&1 troca os descritores.',
 'em I, ambas vão para o arquivo; em II, OK vai para o arquivo e AVISO para o terminal.'],
 'E',
 'O Bash aplica redirecionamentos da esquerda para a direita. Em I,1 passa a referir-se ao arquivo e, depois,2 duplica esse destino. Em II,2 duplica o destino que1 ainda possui, o terminal; o redirecionamento seguinte muda apenas1 para o arquivo. Duplicar o descritor não cria um vínculo que acompanhe futuras mudanças do outro descritor. A ordem relativa das linhas no arquivo não é objeto da questão.',
 ['Não atende: inverte o efeito das duas ordens; a duplicação de2 ocorre depois da abertura do arquivo em I.',
 'Não atende:2>&1 copia o destino naquele momento e não mantém uma associação dinâmica entre os descritores.',
 'Não atende: o redirecionamento de1 para o arquivo em I é válido e afeta a saída OK.',
 'Não atende:2>&1 duplica1 em2; não troca os destinos nem encaminha a saída padrão ao terminal após sua mudança.',
 'Atende: considera corretamente a ordem em I e preserva, em II, o destino terminal previamente duplicado para2.'],['bash'],'code')

add(8,1,'Paginação: tradução de endereço virtual para físico',
'''Um sistema usa paginação simples, endereçamento por byte e páginas de1024bytes. A tabela do processo contém as associações abaixo, todas presentes e com acesso de leitura permitido:

Página virtual | Quadro físico
0              | 4
1              | 1
2              | 8
3              | 0
4              | 2
5              | 9

Os quadros físicos começam em múltiplos de1024bytes. Desconsiderando outros níveis de tradução, o endereço físico correspondente ao endereço virtual decimal5210 é''',
 ['5210.', '9216.', '9306.', '1120.', '1034.'],
 'C',
 'Dividindo5210 por1024, obtêm-se página virtual5 e deslocamento90, pois5×1024=5120. A página5 reside no quadro físico9. Conserva-se o deslocamento:9×1024+90=9216+90=9306. Todas as entradas pertinentes estão presentes, portanto não é necessário supor falta de página.',
 ['Não atende: mantém o endereço virtual sem substituir o número da página pelo quadro indicado na tabela.',
 'Não atende: corresponde apenas à base do quadro9 e descarta o deslocamento90.',
 'Atende: combina a base do quadro9 com o deslocamento90 preservado da tradução.',
 'Não atende: esse valor não combina o quadro9 nem o deslocamento90 decorrentes do endereço dado.',
 'Não atende: esse valor usa outra base e outro deslocamento, sem correspondência com a página virtual5.'],['paging'],'numeric')

add(9,0,'IPv4: fragmentação, tamanho total e offset',
'''Um datagrama IPv4 não fragmentado contém3200bytes de dados e um cabeçalho de20bytes, sem opções. Ele deve sair por uma interface com MTU de1500bytes. O bit DF vale0. O roteador usa o maior bloco de dados possível em cada fragmento não final, respeitando as regras do IPv4; cada fragmento terá cabeçalho de20bytes. Não há outra fragmentação no trecho analisado.

A quantidade de fragmentos e os valores de Fragment Offset, Total Length e MF do último fragmento são, respectivamente,''',
 ['3;2960;260;0.', '3;370;260;0.', '3;370;240;0.', '2;185;1740;0.', '3;375;240;1.'],
 'B',
 'Cada fragmento não final comporta1500−20=1480bytes de dados, que é múltiplo de8. Os dados são repartidos em1480,1480 e240bytes. O último começa após2960bytes de dados originais, portanto seu offset é2960/8=370. Total Length inclui o cabeçalho:240+20=260. Por ser o último fragmento do datagrama original, MF=0.',
 ['Não atende:2960 é a posição em bytes; o campo Fragment Offset expressa essa posição em unidades de8bytes.',
 'Atende: apresenta3fragmentos, offset370, tamanho total260bytes e MF0 para o último.',
 'Não atende:240 é somente a carga útil final; Total Length deve incluir os20bytes de cabeçalho.',
 'Não atende: o fragmento final de1740bytes excederia a MTU; são necessários3fragmentos.',
 'Não atende: usa1500bytes como carga por fragmento, omite o cabeçalho final e mantém MF1 indevidamente no último.'],['ipv4'],'numeric','difícil')

add(9,1,'IEEE802.11ax: OFDMA e unidades de recurso',
'''Um ponto de acesso e suas estações são compatíveis com IEEE802.11ax. A equipe pretende transmitir dados para várias estações em uma mesma oportunidade de transmissão, atribuindo grupos diferentes de subportadoras a elas dentro do mesmo canal e do mesmo PPDU.

O mecanismo OFDMA realiza essa distribuição por meio de''',
 ['atribuição de um canal completo diferente a cada estação, aumentando a largura total pela agregação dos canais.',
 'atribuição do mesmo conjunto de subportadoras a fluxos espaciais distintos, usando exclusivamente separação por antenas.',
 'alternância obrigatória entre estações em PPDUs exclusivos, sem divisão de frequências dentro de cada PPDU.',
 'atribuição de unidades de recurso, com conjuntos de subportadoras, a estações distintas no mesmo PPDU.',
 'atribuição de rótulos de prioridade aos quadros, alterando somente os intervalos de contenção de cada classe.'],
 'D',
 'OFDMA permite repartir subportadoras do canal em unidades de recurso, ou RUs, alocadas a estações no mesmo PPDU. Essa divisão de frequência distingue o mecanismo da simples alternância temporal e da separação espacial de MU-MIMO. O recurso não significa eliminar toda a contenção de acesso ao meio nem garantir uma vazão fixa para cada estação.',
 ['Não atende: descreve a utilização de canais completos diferentes ou agregação de canais, em vez de RUs no mesmo canal.',
 'Não atende: separação apenas espacial corresponde à ideia de MU-MIMO, não à divisão em grupos de subportadoras de OFDMA.',
 'Não atende: exigir um PPDU exclusivo por estação elimina justamente a alocação multiusuário de RUs descrita.',
 'Atende: identifica a unidade de alocação por subportadoras e a coexistência de estações no mesmo PPDU.',
 'Não atende: prioridade e parâmetros de contenção não representam a divisão de frequências em unidades de recurso.'],['wifi'])

add(9,2,'MPLS: operação de swap sobre o topo da pilha',
'''Um roteador MPLS recebe um pacote com a pilha de labels representada, do topo para o fundo, por(100,77). Na entrada correspondente à interface de recepção, sua tabela de encaminhamento contém:

Label de entrada | Interface de saída | Operação
100              | P2                 | substituir o label do topo por200
77               | P3                 | substituir o label do topo por88

As entradas são válidas, não há outra operação sobre a pilha e o pacote pode ser encaminhado normalmente. A pilha resultante, na mesma ordem de representação, e a interface de saída são''',
 ['(100,88) e P3.', '(200) e P2.', '(200,100,77) e P2.', '(77,200) e P2.', '(200,77) e P2.'],
 'E',
 'O encaminhamento rotulado consulta o label do topo,100, nas condições da entrada informada. Essa entrada seleciona P2 e manda substituir apenas o label superior por200. O label77 permanece abaixo dele: a pilha resulta em(200,77). A operação não é push nem pop e não consulta o label inferior77 para essa decisão.',
 ['Não atende: consulta indevidamente o label do fundo e aplica a entrada77, escolhendo P3.',
 'Não atende: além do swap do topo, remove o label77, operação que não foi especificada.',
 'Não atende: empilha200 sobre a pilha original, em vez de substituir o topo100.',
 'Não atende: altera a ordem dos elementos; o label200 deve ocupar o topo e77 deve permanecer no fundo.',
 'Atende: aplica o swap100→200 e seleciona a interface P2, preservando o restante da pilha.'],['mpls'],'code')

add(10,0,'RFC2544: throughput medido e percentual de perda de quadros',
'''Em laboratório, um ensaio inspirado na metodologia da RFC2544 usa quadros de tamanho fixo e testes de60segundos, nas mesmas condições. Uma varredura de todas as taxas inteiras de1000 a1500quadros por segundo encontra perda zero até1340quadros/s e perda positiva em todas as taxas superiores. No teste de1500quadros/s, são enviados90000quadros e recebidos86400.

Na precisão dessa varredura, a maior taxa sem perda identificada e o percentual de perda no teste de1500quadros/s são, respectivamente,''',
 ['1340quadros/s e4%.', '1440quadros/s e4%.', '1500quadros/s e4%.', '1340quadros/s e96%.', '1340quadros/s e0%.'],
 'A',
 'O throughput medido pela busca de maior taxa sem perda é1340quadros/s, na resolução definida para a varredura. No ensaio a1500quadros/s, perderam-se90000−86400=3600quadros. A perda percentual é3600/90000×100=4%. O recebimento de86400/60=1440quadros/s durante um ensaio com perdas não substitui o critério de taxa oferecida sem perda.',
 ['Atende: identifica a maior taxa testada sem perda e calcula a perda no ensaio a1500quadros/s.',
 'Não atende:1440quadros/s é a taxa de recepção no ensaio com perdas; não é a maior taxa oferecida sem perda.',
 'Não atende:1500quadros/s teve perda positiva e não satisfaz o critério de throughput sem perda.',
 'Não atende:96% é a fração recebida, não a fração de quadros perdidos.',
 'Não atende: a perda zero vale até1340quadros/s; o teste a1500quadros/s perdeu3600quadros.'],['rfc2544'],'numeric')

add(10,1,'SNMPv3/USM: autenticação e privacidade de mensagens',
'''Uma rede utiliza SNMPv3 com o modelo de segurança USM. O gerente e o agente devem verificar a autenticidade e a integridade das mensagens e impedir que um observador de rede leia o conteúdo protegido da PDU. Exige-se proteção fornecida pelo próprio USM, sem depender de túnel ou canal externo. Os dois extremos suportam os protocolos escolhidos e poderão receber as credenciais apropriadas.

A configuração de nível de segurança que atende ao conjunto desses requisitos é''',
 ['authNoPriv, com credenciais de autenticação e restrição do endereço IP de origem do gerente.',
 'noAuthNoPriv, com lista de endereços de origem permitidos e limitação das operações de escrita.',
 'authPriv, com protocolos e credenciais de autenticação e de privacidade compatíveis nos dois extremos.',
 'authNoPriv, com credenciais de autenticação e política de acesso que permita somente consultas.',
 'noAuthNoPriv, com alteração periódica da porta de escuta e do identificador do agente.'],
 'C',
 'No SNMPv3, authPriv combina autenticação e privacidade. No USM, os mecanismos apropriados atendem à autenticação/integridade e à confidencialidade da PDU protegida. authNoPriv não fornece privacidade; noAuthNoPriv não fornece nenhum desses dois serviços criptográficos. ACLs, políticas de operação ou portas não substituem essa proteção da mensagem.',
 ['Não atende: authNoPriv autentica, mas não cifra o conteúdo protegido da PDU contra observação de rede.',
 'Não atende: controles de origem e de operação não acrescentam autenticação e privacidade criptográficas a noAuthNoPriv.',
 'Atende: authPriv fornece os dois serviços, desde que protocolos e credenciais sejam configurados adequadamente.',
 'Não atende: permitir somente consultas não torna confidenciais os valores transmitidos sem privacidade.',
 'Não atende: mudar porta ou identificador não transforma noAuthNoPriv em um nível autenticado e privado.'],['snmp','usm'])

add(11,0,'OWASPTop10:2021/A10: prevenção de SSRF em serviço de importação',
'''Uma API importa imagens de um conjunto fechado de servidores externos aprovados. Atualmente, recebe do usuário uma URL e faz a requisição no backend; um teste mostrou acesso a um serviço interno por esse caminho. A política não permite destinos internos, e a importação não precisa aceitar outros servidores. A equipe avalia controles para o risco de SSRF, no contexto da categoria A10 do OWASPTop10:2021.

O conjunto de controles que trata diretamente o destino das conexões é''',
 ['validar a extensão da imagem e seu Content-Type, usando esses dois campos como autorização para conectar ao host recebido.',
 'exigir sessão autenticada e autorização para importar imagens, usando essa permissão como autorização para qualquer URL.',
 'exigir HTTPS e certificado válido, usando o êxito do TLS como autorização para conectar a qualquer host certificado.',
 'restringir destinos aprovados, validar os endereços efetivamente usados na conexão, controlar redirecionamentos e limitar a saída de rede.',
 'limitar o tamanho da resposta e o tempo da requisição, usando esses limites como autorização para manter qualquer destino.'],
 'D',
 'SSRF permite que uma entrada determine requisições feitas pelo servidor a destinos indevidos. Como os servidores legítimos formam um conjunto fechado, a política pode ser aplicada na validação de destinos e no controle de saída. A verificação deve alcançar os endereços realmente conectados e os redirecionamentos, evitando validar um nome e depois conectar a outro destino não aprovado. Formato, login, TLS e limites de resposta têm outros papéis e não substituem essa autorização de destino.',
 ['Não atende: extensão e Content-Type descrevem formato ou metadados; não impedem uma conexão a serviço interno.',
 'Não atende: a permissão do usuário para importar não implica permissão para usar o backend como cliente de qualquer destino.',
 'Não atende: um destino indevido também pode oferecer HTTPS com certificado válido; TLS não expressa a allowlist de negócio.',
 'Atende: combina verificação de destino na aplicação e restrição de egress, considerando os endereços usados e mudanças por redirecionamento.',
 'Não atende: limites de tempo e volume reduzem recursos consumidos, mas não vedam a requisição ao destino proibido.'],['ssrf'])

add(11,1,'OAuth2.0: vínculo PKCE entre autorização e troca do código',
'''Um aplicativo nativo é um cliente público OAuth2.0 e utiliza Authorization Code com PKCE e o método S256. O servidor já associa o code_challenge ao código de autorização emitido. Um atacante obtém somente esse código, sem conhecer o segredo aleatório criado pelo aplicativo para essa autorização. O servidor implementa corretamente a RFC7636.

Para verificar o vínculo PKCE antes de emitir tokens na troca do código, o servidor deve''',
 ['receber code_verifier no token endpoint, aplicar a transformação S256 e comparar o resultado ao code_challenge associado ao código.',
 'receber novamente code_challenge no token endpoint e comparar esse valor público diretamente ao code_challenge associado ao código.',
 'receber um client_secret comum a todas as instalações do aplicativo e usar somente essa igualdade como verificação do vínculo PKCE.',
 'receber code_verifier no token endpoint e compará-lo diretamente, sem transformação, ao code_challenge produzido com S256.',
 'receber code_verifier na requisição de autorização e recuperá-lo do próprio código, dispensando sua apresentação no token endpoint.'],
 'A',
 'O aplicativo mantém o code_verifier e envia seu code_challenge S256 na autorização. Na troca, apresenta o verifier. O servidor calcula BASE64URL-ENCODE(SHA256(ASCII(code_verifier))) e compara com o challenge associado ao código. A posse do código, isoladamente, não fornece o verifier necessário. Essa é a verificação adicional de PKCE, sem dispensar as demais validações OAuth aplicáveis.',
 ['Atende: reproduz a apresentação do verifier na troca e a comparação da transformação S256 ao challenge vinculado ao código.',
 'Não atende: challenge não é a prova secreta mantida pelo aplicativo; reapresentá-lo não comprova posse do verifier.',
 'Não atende: um segredo comum embutido em cliente público não é o mecanismo PKCE nem substitui o verifier por autorização.',
 'Não atende: a comparação direta é a regra de plain; o cenário selecionou S256, que exige a transformação.',
 'Não atende: o verifier não deve ser apresentado como prova na autorização nem é dispensado na troca; o challenge é enviado inicialmente.'],['pkce'])

add(11,2,'Criptografia híbrida: chave de conteúdo e chave do destinatário',
'''Uma aplicação precisa enviar um arquivo extenso a um destinatário cuja chave pública foi obtida por meio autenticado. O destinatário mantém a chave privada correspondente em segredo. O projeto prevê um mecanismo híbrido adequado, que combina cifragem simétrica autenticada do conteúdo e encapsulamento de uma chave de conteúdo. O objetivo analisado é a confidencialidade para o destinatário, sem exigir aqui autenticação da identidade do remetente.

A sequência compatível com esse projeto é''',
 ['cifrar o arquivo com uma chave simétrica nova e enviar essa chave em claro ao lado do arquivo cifrado.',
 'cifrar o arquivo com uma chave simétrica nova, encapsular essa chave para a chave pública do destinatário e recuperá-la com a privada correspondente.',
 'cifrar o arquivo com a chave pública do destinatário e usar essa mesma chave pública para a recuperação do conteúdo.',
 'cifrar o arquivo com uma chave simétrica obtida apenas pelo hash da chave pública, usando esse dado público como segredo.',
 'cifrar o arquivo com uma chave simétrica nova e proteger essa chave somente com a chave privada do remetente, para recuperação pública.'],
 'B',
 'Na combinação híbrida, a operação simétrica protege o volume de dados e o mecanismo de chave pública permite que apenas o detentor da privada correspondente recupere a chave de conteúdo. A chave simétrica não deve ser exposta junto ao arquivo. O fato de qualquer pessoa poder usar a pública do destinatário para cifrar não autentica, por si, a identidade do remetente; esse objetivo foi separado no cenário.',
 ['Não atende: divulgar a chave de conteúdo em claro permite a terceiros decifrar o arquivo, apesar da cifragem simétrica.',
 'Atende: combina cifragem simétrica do arquivo e encapsulamento dirigido ao destinatário, que recupera a chave com sua privada.',
 'Não atende: a chave pública não deve permitir recuperar o conteúdo cifrado para o destinatário; além disso, omite a combinação híbrida descrita.',
 'Não atende: um hash calculável a partir de informação pública não fornece um segredo exclusivo para cifragem confidencial.',
 'Não atende: proteção reversível publicamente com a chave do remetente não restringe a recuperação ao destinatário.'],['hybrid'])

add(11,3,'SOC,SIEM e EDR: correlação e ação em endpoint',
'''Um SOC investiga acesso suspeito a uma estação. Os eventos de autenticação, firewall e endpoint chegam a uma plataforma de SIEM, com identificadores que permitem correlacioná-los. A estação possui EDR gerenciado, com capacidade de isolamento de rede habilitada e autorização operacional para o caso. A equipe quer correlacionar as três fontes e, após sua decisão, isolar essa estação pelo mecanismo disponível no endpoint.

A associação entre as duas atividades e os recursos descritos é''',
 ['correlacionar as três fontes somente no agente EDR e usar o armazenamento de logs do SIEM como mecanismo local de isolamento.',
 'correlacionar as três fontes no SIEM e usar o índice de pesquisa do SIEM como mecanismo local de isolamento, sem acionar o EDR.',
 'correlacionar as três fontes somente no firewall e usar o SIEM como substituto do agente de resposta instalado na estação.',
 'correlacionar as três fontes no EDR e usar a classificação do incidente no SOC como operação técnica de isolamento da interface.',
 'correlacionar as três fontes no SIEM e acionar a capacidade de isolamento do EDR conforme a decisão e as permissões do SOC.'],
 'E',
 'O cenário atribui ao SIEM a ingestão e a correlação das três fontes. O EDR instalado e habilitado oferece a ação de isolamento da estação; o SOC investiga e decide sua utilização conforme o processo. O acionamento pode ser feito por uma integração autorizada, mas essa orquestração não transforma o índice de logs em um mecanismo local de isolamento nem dispensa a capacidade de resposta do endpoint.',
 ['Não atende: o cenário situa a correlação das fontes no SIEM e não atribui ao simples armazenamento de logs controle local da estação.',
 'Não atende: a correlação no SIEM é adequada, mas seu índice de pesquisa não constitui, por si, a ação de isolamento do endpoint.',
 'Não atende: não foi descrita ingestão das três fontes no firewall, e o SIEM não substitui automaticamente o agente de resposta.',
 'Não atende: classificar um incidente é uma decisão do processo; não executa, por si, a operação técnica de isolamento da estação.',
 'Atende: distingue correlação no SIEM, capacidade de resposta no EDR e decisão operacional do SOC, admitindo integração autorizada.'],['siem','edr'])

add(12,0,'Recuperação em nuvem: janelas de perda e restauração diante de RPO/RTO',
'''Para um serviço em nuvem, a organização definiu RPO de no máximo15minutos e RTO de no máximo40minutos. Uma interrupção começou às10h00. A única recuperação possível preservou todas as transações confirmadas até9h50; as posteriores a9h50 e anteriores à interrupção não foram recuperadas. O serviço voltou integralmente às10h45. Os relógios estão sincronizados e não há outras parcelas de indisponibilidade ou de perda a considerar.

Comparando as medidas observadas com os objetivos, a conclusão é''',
 ['janela de perda de15minutos e restauração em40minutos; os dois objetivos foram atingidos.',
 'janela de perda de45minutos e restauração em10minutos; somente o RTO foi atingido.',
 'janela de perda de10minutos e restauração em45minutos; somente o RPO foi atingido.',
 'janela de perda de55minutos e restauração em45minutos; nenhum dos dois objetivos foi atingido.',
 'janela de perda de10minutos e restauração em55minutos; os dois objetivos foram atingidos.'],
 'C',
 'O ponto recuperável precede a interrupção em10minutos, de9h50 a10h00; essa janela fica dentro do RPO máximo de15minutos. A indisponibilidade vai de10h00 a10h45, totalizando45minutos, acima do RTO máximo de40minutos. RPO e RTO são objetivos, e os valores observados devem ser comparados a eles, sem substituí-los pelos limites pretendidos ou somar os intervalos indevidamente.',
 ['Não atende: repete os valores dos objetivos como se fossem medições, desconsiderando os horários do evento.',
 'Não atende: troca as janelas de perda e restauração;45minutos são posteriores à interrupção, não anteriores ao ponto recuperável.',
 'Atende: compara10≤15 para a perda e45>40 para a restauração, atendendo somente ao RPO.',
 'Não atende:55minutos somam o intervalo anterior à falha à indisponibilidade; a janela de perda recuperável é10minutos.',
 'Não atende: o tempo de restauração é45minutos e já excede40; mesmo55minutos não atenderiam ao RTO.'],['dr'],'numeric')

add(12,1,'Serviços gerenciados: modelos de acesso de objetos,arquivos e blocos',
'''Uma equipe avalia três interfaces nativas de armazenamento gerenciado:

I. Armazena documentos por identificador, com metadados, usando operações de API sobre objetos; não oferece nesse serviço uma montagem de sistema de arquivos.
II. Compartilha uma hierarquia de diretórios e arquivos entre servidores por NFS.
III. Apresenta um volume ao sistema operacional de uma máquina virtual, que pode criar nele seu próprio sistema de arquivos.

Não são usados gateways nem camadas que convertam uma interface em outra. Os modelos de I,II eIII correspondem, respectivamente, a''',
 ['arquivos,objetos e blocos.', 'objetos,blocos e arquivos.', 'blocos,arquivos e objetos.', 'objetos,arquivos e blocos.', 'arquivos,blocos e objetos.'],
 'D',
 'I apresenta acesso nativo por objetos identificados e metadados. II apresenta um sistema de arquivos compartilhado por NFS. III apresenta blocos de um volume, sobre os quais o sistema operacional pode criar seu sistema de arquivos. O tipo do conteúdo, como documento, não determina sozinho a categoria; a interface de armazenamento descrita é o critério. A exclusão de gateways evita confundir modelos com interfaces adaptadas.',
 ['Não atende: inverte I e II; operações por objeto não são a hierarquia NFS descrita em II.',
 'Não atende: troca II e III; o compartilhamento NFS é de arquivos e o volume apresentado ao sistema operacional é de blocos.',
 'Não atende: classifica como blocos o acesso por identificador de objeto e como objetos o volume de III.',
 'Atende: associa corretamente a API de objetos, o compartilhamento de arquivos e o volume em blocos.',
 'Não atende: I não oferece a montagem de arquivos e II não apresenta um disco bruto ao sistema operacional.'],['storage'])

add(13,0,'Kubernetes Deployment: excesso de réplicas e disponibilidade durante rollout',
'''Um Deployment Kubernetes apps/v1 possui replicas:4 e estratégia RollingUpdate com maxSurge:1 e maxUnavailable:0, ambos inteiros. Inicialmente há quatro Pods antigos disponíveis. O controlador cria um Pod da nova revisão, que permanece indisponível por uma falha de inicialização. Não há autoscaling, falhas nos Pods antigos ou outras alterações. No instante analisado, nenhum Pod está em terminação.

Para continuar o rollout respeitando esses limites, enquanto o novo Pod não ficar disponível, o controlador deve''',
 ['remover um Pod antigo e criar outro novo, permitindo que a disponibilidade caia de quatro para três.',
 'manter os quatro Pods antigos disponíveis e aguardar, sem criar um sexto Pod para esse Deployment.',
 'criar mais um Pod novo imediatamente, mantendo os quatro antigos e elevando o total para seis.',
 'remover os quatro Pods antigos e aguardar que o novo inicialize, aplicando a estratégia RollingUpdate.',
 'reduzir replicas automaticamente para três, passando a calcular maxUnavailable sobre o novo valor.'],
 'B',
 'maxSurge:1 permite até uma réplica acima das quatro desejadas, totalizando cinco Pods não terminantes no instante delimitado. maxUnavailable:0 exige preservar quatro disponíveis durante a substituição. Com o único Pod novo ainda indisponível, remover um antigo deixaria apenas três disponíveis; criar outro excederia o surge. Sem disponibilidade da nova revisão, o rollout não avança por essas ações. O controlador não altera automaticamente replicas para contornar a configuração.',
 ['Não atende: remover um antigo nesse instante reduziria a disponibilidade a três, abaixo do limite de quatro.',
 'Atende: mantém quatro disponíveis e respeita o total de cinco, aguardando a disponibilidade necessária para progredir.',
 'Não atende: seis Pods não terminantes seriam dois acima das quatro réplicas desejadas, excedendo maxSurge:1.',
 'Não atende: esse desligamento reduziria a disponibilidade a zero e se aproximaria de Recreate, contrariando os limites dados.',
 'Não atende: não há autoscaling ou pedido de escala; o controlador não reduz a especificação desejada para contornar o rollout.'],['deploy'],'numeric','difícil')

add(14,0,'Projeto de testes: fronteiras entre partições válidas e inválidas',
'''Um campo de cadastro aceita apenas idades inteiras de18 a65, inclusive. Neste exercício, consideram-se três partições ordenadas: valores menores que18, valores de18 a65 e valores maiores que65. O foco são somente as duas fronteiras entre a partição válida e as inválidas; validações de tipo ou limites físicos de armazenamento estão fora do recorte.

Pela análise de valor de fronteira de dois valores, deve-se testar cada limite da partição válida e o inteiro imediatamente vizinho na partição inválida correspondente. O conjunto mínimo que cobre essas duas fronteiras é''',
 ['{17,18,65,66}.', '{18,19,64,65}.', '{17,19,64,66}.', '{0,18,65,120}.', '{16,17,66,67}.'],
 'A',
 'As duas fronteiras de aceitação são17/18 e65/66. No limite inferior,18 é aceito e17 é o vizinho rejeitado; no superior,65 é aceito e66 é o vizinho rejeitado. Os quatro valores atendem ao recorte explicitado. Testar um representante distante de cada partição pode cobrir classes de equivalência, mas não substitui os vizinhos necessários à cobertura de fronteira pedida.',
 ['Atende: contém os limites válidos18 e65 e seus vizinhos inválidos17 e66.',
 'Não atende: contém apenas valores válidos;19 e64 não exercitam as partições inválidas adjacentes.',
 'Não atende: omite os limites válidos18 e65, substituindo-os por19 e64.',
 'Não atende:0 e120 podem representar partições inválidas, mas não são seus vizinhos imediatos nas fronteiras dadas.',
 'Não atende: contém apenas valores inválidos e não verifica o lado válido de nenhuma das duas fronteiras.'],['tests'],'numeric')

add(15,0,'Governança de dados: distinguir dimensões de qualidade',
'''Uma avaliação de qualidade de um cadastro registra quatro achados independentes:

I. Campos obrigatórios de contato estão vazios em parte dos registros.
II. Há duas linhas que representam a mesma entidade, quando se exige uma linha por entidade.
III. Há códigos preenchidos fora do formato e da faixa permitidos pelo domínio.
IV. Há um endereço preenchido no formato permitido, mas diferente do endereço real confirmado na fonte de referência.

As dimensões diretamente comprometidas em I,II,III eIV são, respectivamente,''',
 ['acurácia,unicidade,validade e completude.',
 'completude,validade,unicidade e acurácia.',
 'validade,unicidade,completude e acurácia.',
 'completude,unicidade,acurácia e validade.',
 'completude,unicidade,validade e acurácia.'],
 'E',
 'Campos ausentes comprometem completude; repetição de uma entidade onde deveria haver representação única compromete unicidade; valores fora das regras de domínio comprometem validade; informação formalmente válida que não corresponde à realidade compromete acurácia. Um registro preenchido pode ser inexato, assim como um valor com formato correto pode estar errado quanto à realidade que representa.',
 ['Não atende: troca ausência de valores, em I, por inexatidão e classifica a divergência com a realidade de IV como falta de preenchimento.',
 'Não atende: duplica a confusão entre regras de domínio e duplicidade de entidades, invertendo II e III.',
 'Não atende: campos vazios em I não são o achado de domínio de III; códigos preenchidos fora da faixa não caracterizam ausência de dados.',
 'Não atende: formato/faixa inadequados em III dizem respeito a validade; a divergência com a realidade de IV diz respeito a acurácia.',
 'Atende: relaciona os quatro defeitos às dimensões correspondentes e distingue validade formal de correspondência com a realidade.'],['quality'])

STYLE={
 'concept':(32,8,'Contexto técnico breve seguido de comando direto e cinco afirmações comparáveis sobre a configuração ou o comportamento de um mecanismo.'),
 'code':(43,10,'Apresentação de estrutura técnica delimitada e cinco representações/configurações candidatas, com diferenças formais ou semânticas pertinentes ao comando.'),
 'numeric':(57,13,'Cenário técnico delimitado seguido de pedido de determinação de valor e cinco alternativas curtas; aplicado aqui a cálculos e combinações numéricas autorais.')
}

def tidy(text):
 text=text.replace('Bash5','Bash 5').replace('IEEE802','IEEE 802').replace('OWASPTop10','OWASP Top 10').replace('OAuth2.0','OAuth 2.0').replace('RFC2544','RFC 2544').replace('RFC7636','RFC 7636').replace('Tipo001','Tipo 001')
 text=re.sub(r'\b(de|a|até|em|às|para|com|e|seção|seções|Seção|Seções|página|páginas|questão|questões|descritor|descritores|quadro|label|offset|MF)(?=\d)',r'\1 ',text)
 text=re.sub(r'(\d)(?=bytes|octetos|quadros|fragmentos|minutos|segundos|valores|réplicas)',r'\1 ',text)
 text=re.sub(r',(?=[A-Za-zÀ-ÿ0-9])',', ',text)
 text=re.sub(r';(?=\S)','; ',text)
 text=re.sub(r'(?<!\w)([a-zà-ÿ_]+)(\d+)',lambda m:m[0] if m[1] in {'v','sha'} else m[1]+' '+m[2],text)
 text=re.sub(r'\be(?=[IVX]+\b)','e ',text)
 text=re.sub(r'\bpor(?=\()','por ',text)
 for field in ['replicas','maxSurge','maxUnavailable']:
  text=re.sub(re.escape(field)+r':(?=\d)',field+': ',text)
 return text

def tidy_tree(value,key=''):
 if key in ['id','versao','url','arquivo','perfil','pasta']:
  return value
 if isinstance(value,str):
  return tidy(value)
 if isinstance(value,list):
  return [tidy_tree(v) for v in value]
 if isinstance(value,dict):
  return {k:tidy_tree(v,k) for k,v in value.items()}
 return value

def make(q):
 q=tidy_tree(q)
 question,page,trait=STYLE[q.pop('styleType')]
 ref={'orgao':'Tribunal Regional do Trabalho da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo 001','questao':question,'pagina':page,'origem':FCC_FILE+'; cópia secundária do PDF em '+FCC_URL,'caracteristicaAplicada':trait+' A aplicação utiliza dados, contexto e alternativas autorais do tópico '+q['topico']+'.','limites':'Referência usada apenas para construção editorial. Não certifica a técnica desta questão, não mede frequência da banca e não implica integridade de uma cópia oficial obtida da FCC.'}
 tech=q.pop('fontesTecnicas')
 fcc={'titulo':'FCC — TRT4, Analista Judiciário, Tecnologia da Informação, 2022, A14 Tipo 001','url':FCC_URL,'arquivo':FCC_FILE,'localizador':f'{FCC_FILE}, seção === PAGINA {page} ===, questão {question}; exemplo realmente lido para o formato editorial. Consulta em 2026-11-30.'}
 content={'titulo':'Conteúdo programático local — Conhecimentos específicos de Desenvolvimento de Sistemas','arquivo':CONTENT,'localizador':CONTENT+'; bloco '+q['materia']+'. Delimita o escopo da elaboração.'}
 q['fontes']=tech+[fcc,content]
 q['referenciasEstilo']=[ref]
 q['verificacoes']=['Documental: fontes primárias acima consultadas pela web, com localizadores registrados; limites de acesso explicitados quando pertinentes.','Analítica: resolução do cenário e exame separado das cinco alternativas; unicidade da resposta proposta e ausência de premissas externas indispensáveis conferidas.','Editorial: leitura dos exemplos reais FCC citados; conferência do histórico de SIM-001, SIM-002 e SIM-003 para não repetir o objetivo. Não houve execução do ambiente técnico descrito na questão.']
 folder=ROOT/q['pasta']; version=folder/'v01'
 assert not folder.exists(), f'ID já existe: {q["id"]}'
 version.mkdir(parents=True)
 qt='\n'.join([f'ID: {q["id"]}','Versão: v01',f'Matéria: {q["materia"]}',f'Tópico: {q["topico"]}','','ENUNCIADO',q['enunciado'],'',*[f'{k}) {q["alternativas"][k]}' for k in LETTERS]])+'\n'
 key=['ID: '+q['id'],'Versão: v01','Gabarito proposto: '+q['gabarito'],'O que o comando pede: selecionar a alternativa que atende ao cenário e à determinação solicitada.','','RESOLUÇÃO',q['resolucao'],'','ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',*[f'{k}) {q["justificativas"][k]}' for k in LETTERS],'','FONTES TÉCNICAS CONSULTADAS']
 key.extend('- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador'] for s in tech+[content])
 key.extend(['','REFERÊNCIAS REAIS DE ESTILO FCC','- Órgão, cargo e ano: '+ref['orgao']+'; '+ref['cargo']+'; 2022.',f'- Caderno, questão e página: A14, Tipo 001; questão {question}; página {page}.','- Origem verificável: '+ref['origem'],'- Característica observada: '+trait,'- Aplicação nesta questão autoral: '+ref['caracteristicaAplicada'],'- Limites da referência: '+ref['limites'],'','VERIFICAÇÕES REALIZADAS',*q['verificacoes'],'','PENDÊNCIAS','Nenhuma de elaboração. Aguardando auditorias independentes.'])
 (version/'questao.txt').write_text(qt,encoding='utf-8')
 (version/'gabarito-comentado.txt').write_text('\n'.join(key)+'\n',encoding='utf-8')
 task=next(t for t in PLAN['elaboradores'] if q['id'] in t['ids'])
 # O modelo específico de cada bloco foi consultado; o trecho de escopo mantém sua grafia original.
 scope={7:'pipelines de build, teste e deploy; automação de testes de regressão; Kubernetes;',8:'gerenciamento de memória: segmentação, memória virtual e paginação; Linux (Red Hat e Oracle Linux): instalação, configuração, administração e comandos;',9:'IPv4 e IPv6; conceitos de MPLS; redes sem fio IEEE 802.11n/ac/ax;',10:'SNMP, agentes, gerentes e MIBs; RFC 2889 e RFC 2544;',11:'criptografia simétrica e assimétrica; SOC, SIEM, EDR e segurança de endpoints; segurança de APIs e aplicações web conforme OWASP Top 10:2021; IAM, SSO, OAuth 2.0 e OpenID Connect (OIDC).',12:'alta disponibilidade e resiliência; uso de serviços gerenciados de banco de dados, mensageria, armazenamento e integração.',13:'ambientes em cluster com Kubernetes; deploy de aplicações;',14:'LEVANTAMENTO DE REQUISITOS, TESTES, INTEGRAÇÃO E DOCUMENTAÇÃO TÉCNICA.',15:'GOVERNANÇA DE DADOS, AUTENTICAÇÃO E CONTROLE DE ACESSO.'}[int(task['codigo'])]
 control=[f'ID: {q["id"]}',f'Matéria: {task["codigo"]} - {q["materia"]}',f'Arquivo do elaborador: {q["perfil"]}',f'Tópico do conteúdo: {scope}',f'Objetivo da questão: {q["objetivo"]}','Tarefa de origem: SIM-004, lote C, ID reservado no plano do coordenador.','Responsável pela elaboração: '+OWNER,'Dificuldade estimada: '+q['dificuldadeEstimada'],'Estado: PENDENTE_AUDITORIA','Versão atual completa: v01','Versão em elaboração: nenhuma','Enunciado atual: '+q['pasta']+'/v01/questao.txt','Gabarito atual: '+q['pasta']+'/v01/gabarito-comentado.txt','Pendências: nenhuma de elaboração; aguardando três auditorias independentes.','Histórico:','- 2026-11-30 | v01 | '+OWNER+' | Elaboração autoral completa, fontes consultadas e alternativas conferidas; encaminhamento à auditoria.']
 (folder/'controle.txt').write_text('\n'.join(control)+'\n',encoding='utf-8')
 for field in ['perfil','pasta','objetivo']:
  q.pop(field)
 return q

assert len(DATA)==19 and len({q['id'] for q in DATA})==19
final=[]
for q in DATA:
 final.append(make(q))
for code in range(7,16):
 items=[q for q in final if int(q['id'].split('-')[2])==code]
 task=next(t for t in PLAN['elaboradores'] if int(t['codigo'])==code)
 assert len(items)==task['quantidade']
 (BASE/'entregas'/f'{code:02d}.json').write_text(json.dumps({'elaborador':f'{code:02d}','responsavel':OWNER,'questoes':items},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
returns=[]
for q in final:
 record=next(r for r in PLAN['questoes'] if r['id']==q['id'])
 returns.append({'simulado':'SIM-004','responsavel':OWNER,'papel':'ELABORADOR','questao':q['id'],'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','controle':record['controle'],'enunciado':record['pasta']+'/v01/questao.txt','gabaritoComentado':record['pasta']+'/v01/gabarito-comentado.txt','pendencias':'nenhuma de elaboração; aguardando auditorias'})
(BASE/'retornos-elab-c.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'responsavel':OWNER,'simulado':'SIM-004','total':len(final),'versao':'v01','letras':dict(Counter(q['gabarito'] for q in final))},ensure_ascii=True))
