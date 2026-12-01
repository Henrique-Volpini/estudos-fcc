"""Produção autoral do lote C do SIM-005, sem auditoria ou promoção."""
import json
from pathlib import Path
from collections import Counter

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[6]
OWNER = '/root/s5_elab_c'
PLAN = json.loads((BASE/'plano.json').read_text(encoding='utf-8-sig'))
LETTERS = 'ABCDE'
FCC_FILE = 'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL = 'https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
CONTENT = 'Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'

def source(title, url, location):
    return {'titulo': title, 'url': url, 'localizador': location+' Consulta efetiva pela web em 2026-12-01.'}

S = {
 'supply': source('Sigstore — Verifying Signatures', 'https://docs.sigstore.dev/cosign/verifying/verify/', 'Seções Keyless verification using OpenID Connect e Verify attestation: checagem da identidade e do emissor esperados e verificação de atestações. Exemplo documental de verificação de origem no pipeline, sem exigir conhecimento do produto no enunciado.'),
 'volume': source('Docker Engine — Volumes', 'https://docs.docker.com/engine/storage/volumes/', 'Seções A volume\'s lifecycle e Named and anonymous volumes: conteúdo do volume fora do ciclo de vida de um container; persistência após remoção do container e reutilização do volume nomeado.'),
 'trace': source('W3C — Trace Context, Recommendation de 23/11/2021', 'https://www.w3.org/TR/trace-context/', 'Seções 3.2.2.3 trace-id e 3.2.2.4 parent-id: identificação do trace completo e da requisição/span conhecido pelo chamador. Aplicação conceitual à propagação, sem exigir formato hexadecimal.'),
 'semaphore': source('Arpaci-Dusseau e Arpaci-Dusseau — Operating Systems: Three Easy Pieces, Semaphores', 'https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf', 'Capítulo 31, seção 31.2 Binary Semaphores (Locks), páginas 3–4 do capítulo/PDF: inicialização em 1 e operações wait/post envolvendo a seção crítica.'),
 'gpo': source('Microsoft Learn — Group Policy overview for Windows Server', 'https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview', 'Seção What is a Group Policy: configurações de usuário e computador; vínculo de GPO a sites, domínios e unidades organizacionais. A página inclui Windows Server 2019/2022 no campo Applies to.'),
 'ipv6': source('IETF — RFC 4291, IP Version 6 Addressing Architecture', 'https://www.rfc-editor.org/rfc/rfc4291.html', 'Seção 2.2, página 4: omissão de zeros à esquerda nos grupos e ocorrência única de :: para comprimir grupos contíguos de 16 bits iguais a zero.'),
 'switch': source('Cisco — Unicast Flooding in Switched Campus Networks, documento 23563', 'https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6000-series-switches/23563-143.html', 'Seções Problem Definition e Cause 1: Asymmetric Routing: encaminhamento por MAC de destino na VLAN, flooding de destino desconhecido e aprendizagem de MAC de origem. Consulta complementada pelo exemplo de switch aprendendo S1 no mesmo documento.'),
 'ospf': source('IETF — RFC 2328, OSPF Version 2', 'https://www.rfc-editor.org/rfc/rfc2328.html', 'Seções 2.4 Equal-cost multipath, página 26, e 16.1 Calculating the shortest-path tree, definição de Distance from root: custo acumulado e conservação de múltiplos próximos saltos de mesmo custo.'),
 'sip': source('IETF — RFC 3261, SIP: Session Initiation Protocol', 'https://www.rfc-editor.org/rfc/rfc3261.html', 'Abstract e seção 2 Overview of SIP Functionality: sinalização para criar, modificar e encerrar sessões, incluindo telefonia IP.'),
 'rtp': source('IETF — RFC 3550, RTP: A Transport Protocol for Real-Time Applications', 'https://www.rfc-editor.org/rfc/rfc3550.html', 'Abstract e seção 1 Introduction: funções de transporte de áudio/vídeo em tempo real e ausência de garantia de qualidade de serviço pelo RTP isoladamente.'),
 'proxy': source('Apache HTTP Server 2.4 — Reverse Proxy Guide', 'https://httpd.apache.org/docs/2.4/howto/reverse_proxy.html', 'Introdução e seção Simple reverse proxying: recepção de requisições dos clientes, encaminhamento a backends e devolução da resposta pelo proxy reverso.'),
 'rbac': source('NIST CSRC — Role Based Access Control, FAQs', 'https://csrc.nist.gov/projects/role-based-access-control/faqs', 'General, What Is Role Based Access Control? e Core RBAC: relações usuário-papel e permissão-papel e ativação de papel. Cálculo dos conjuntos e efeito da remoção são derivados analiticamente das condições explícitas da questão.'),
 'signature': source('NIST — FIPS 186-5, Digital Signature Standard (DSS)', 'https://csrc.nist.gov/pubs/fips/186-5/final', 'Abstract: detecção de alterações não autorizadas e autenticação da identidade do signatário. Uso conceitual de assinatura; não cobra algoritmo específico ou requisito normativo fora do edital.'),
 'depth': source('NIST CSRC Glossary — defense-in-depth', 'https://csrc.nist.gov/glossary/term/defense_in_depth', 'Definitions, especialmente entradas de NIST SP 800-53 Rev. 5 e NISTIR 8183: barreiras em várias camadas e tecnologias heterogêneas para tratar ataques que ultrapassem um controle.'),
 'oidc': source('OpenID Foundation — OpenID Connect Core 1.0, errata set 2', 'https://openid.net/specs/openid-connect-core-1_0.html', 'Seção 2 ID Token, claim nonce, e seção 3.1.3.7 ID Token Validation, item 11: nonce recebido precisa coincidir com o enviado na requisição de autenticação; mitiga replay.'),
 'scale': source('Microsoft Learn — Azure Architecture Center, Autoscaling', 'https://learn.microsoft.com/en-us/azure/architecture/best-practices/auto-scaling', 'Introdução: escalabilidade vertical altera a capacidade do recurso; horizontal altera a quantidade de instâncias. O exemplo usa recursos e condições próprios e não exige produto Azure.'),
 'managed': source('AWS — Security in Amazon RDS', 'https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/UsingWithRDS.html', 'Seções Security of the cloud e Security in the cloud; gestão de acesso aos recursos RDS e ao banco pelo cliente. Base conceitual da responsabilidade compartilhada, delimitada pelo contrato descrito no enunciado.'),
 'fetch': source('Git — git-fetch Documentation', 'https://git-scm.com/docs/git-fetch', 'Seções DESCRIPTION, CONFIGURED REMOTE-TRACKING BRANCHES e descrição de refspec: transferência de objetos e atualização das referências de acompanhamento segundo o refspec configurado, sem merge na branch de trabalho.'),
 'coverage': source('ISTQB — CTFL Syllabus v4.0.1', 'https://istqb.org/wp-content/uploads/2024/11/ISTQB_CTFL_Syllabus_v4.0.1.pdf', 'Seções 4.3.1 Statement Testing and Statement Coverage, página 42 impressa, e 4.3.2 Branch Testing and Branch Coverage, página 43 impressa (páginas 42–43 do PDF): cobertura das instruções e dos ramos. O enunciado define os denominadores explicitamente e usa cobertura dos resultados das decisões.'),
 'owner': source('UK Government Digital Service — Data ownership model', 'https://www.gov.uk/government/publications/data-ownership-in-government/data-ownership-model', 'Seção 6, subtítulos Data owners e Data stewards: responsabilidades decisórias do owner e atividades operacionais de governança do steward. Referência conceitual; a política local é dada na questão e não se importa legislação estrangeira.'),
}

DATA = []
def add(code, index, topic, statement, options, key, resolution, comments, sources, style='concept', difficulty='média'):
    task = next(t for t in PLAN['elaboradores'] if t['codigo']==f'{code:02d}')
    qid = task['ids'][index]
    record = next(q for q in PLAN['questoes'] if q['id']==qid)
    assert len(options)==len(comments)==5 and key in LETTERS
    DATA.append({'id':qid, 'numero':record['numero'], 'materia':task['materia'], 'topico':topic, 'versao':'v01', 'enunciado':statement.strip(), 'alternativas':dict(zip(LETTERS,options)), 'gabarito':key, 'resolucao':resolution.strip(), 'justificativas':dict(zip(LETTERS,comments)), 'fontesTecnicas':[S[s] for s in sources], 'styleType':style, 'autor':OWNER, 'dificuldadeEstimada':difficulty, 'perfil':task['perfil'], 'pasta':record['pasta']})

add(7,0,'DevSecOps: verificação da identidade do produtor e da origem atestada do artefato',
'''Uma política de pipeline permite publicar somente pacotes assinados pela identidade automatizada de build aprovada e acompanhados de atestação que os vincule ao repositório e ao commit autorizados. Um pacote recebido possui assinatura criptograficamente válida, mas o signatário é uma conta diferente da aprovada. A atestação refere-se a esse pacote e ao commit esperado.

Considerando os requisitos da política, a decisão adequada é''',
['publicar, pois uma assinatura válida dispensa a verificação da identidade de quem assinou.',
 'publicar, pois a coincidência do commit substitui a exigência quanto ao signatário.',
 'publicar, pois o pacote assinado passa a herdar a identidade do repositório indicado.',
 'bloquear, pois a identidade do signatário também precisa satisfazer a política de confiança.',
 'bloquear, pois assinaturas e atestações são mecanismos incompatíveis no mesmo pacote.'],
'D',
'A política exige conjuntamente a identidade aprovada e o vínculo de origem. A validade criptográfica não autoriza uma identidade diferente. O commit esperado satisfaz apenas parte das condições; a publicação deve permanecer bloqueada até o requisito de confiança ser atendido.',
['Não atende: validade criptográfica e autorização do signatário são verificações distintas.',
 'Não atende: o commit esperado não elimina a exigência adicional de identidade aprovada.',
 'Não atende: a indicação do repositório não transforma a identidade de quem assinou.',
 'Atende: aplica a exigência de identidade que permaneceu insatisfeita no cenário.',
 'Não atende: os dois mecanismos podem ser usados em conjunto; o defeito é a identidade.'], ['supply'])

add(7,1,'Docker: reutilização de volume nomeado após remoção do container',
'''Um container Docker chamado app utiliza o volume nomeado registros, montado em /dados. Uma aplicação gravou um arquivo nesse diretório e concluiu a gravação. O container foi parado e removido, sem remoção do volume. Em seguida, outro container monta registros em /dados. Não houve exclusão de arquivos, limpeza de volumes ou falha de armazenamento.

Nessas condições, o arquivo''',
['será descartado, pois a remoção do container elimina também todo volume nomeado montado.',
 'poderá ser encontrado em /dados no novo container, pois o volume foi preservado e reutilizado.',
 'será incorporado à imagem do novo container, pois volumes modificam as camadas da imagem.',
 'ficará acessível somente ao container removido, pois o nome do volume não pode ser reutilizado.',
 'será recriado vazio, pois a montagem de um volume existente reinicializa seus arquivos.'],
'B',
'A remoção do container elimina sua camada gravável, mas o cenário preserva o volume nomeado. A nova montagem usa os mesmos dados persistentes; ela não reconstrói o arquivo, não modifica a imagem e não reinicializa o volume.',
['Não atende: o volume foi preservado expressamente; não integra a camada gravável removida.',
 'Atende: a nova montagem dá acesso ao conteúdo mantido no volume registros.',
 'Não atende: gravar no volume não acrescenta o arquivo às camadas da imagem.',
 'Não atende: volumes nomeados podem ser montados por outros containers.',
 'Não atende: montar um volume existente não determina truncar os arquivos nele gravados.'], ['volume'])

add(7,2,'Observabilidade: propagação de trace e distinção dos spans de uma requisição',
'''Uma requisição passa pelos serviços A, B e C. A equipe precisa correlacionar as operações dessa requisição em um trace distribuído, distinguindo a duração de cada operação. A instrumentação adota propagação compatível com W3C Trace Context e cria um span para cada operação local.

Para manter a correlação ao longo dessa cadeia, os serviços devem''',
['gerar um trace independente em cada serviço e usar o nome da aplicação como chave comum.',
 'reutilizar o mesmo identificador de span em todas as operações, descartando a relação entre elas.',
 'agrupar as operações somente pelo minuto do registro, dispensando o contexto recebido.',
 'gerar um trace independente por operação e relacioná-los apenas pelo usuário autenticado.',
 'propagar o identificador do trace e preservar as relações entre os spans das operações.'],
'E',
'O identificador do trace correlaciona a execução distribuída. Spans representam operações distintas e mantêm relações de causalidade pelo contexto propagado. Nomes, usuários ou horários não identificam de forma suficiente essa requisição específica.',
['Não atende: o nome é compartilhado por muitas requisições e os traces ficariam separados.',
 'Não atende: operações distintas precisam manter sua identidade e relação no trace.',
 'Não atende: diferentes requisições podem ocorrer no mesmo minuto.',
 'Não atende: um usuário pode realizar várias requisições e isso não preserva a cadeia do trace.',
 'Atende: mantém a correlação da requisição e a distinção entre suas operações.'], ['trace'])

add(8,0,'Sincronização: exclusão mútua com semáforo compartilhado',
'''Duas threads executam repetidamente uma atualização não atômica da variável compartilhada total. Cada atualização lê total, soma um e grava o resultado. Um semáforo S será usado exclusivamente por essas threads. As operações wait e post são atômicas; wait só permite prosseguir quando obtém uma unidade disponível. Não há falhas nem caminhos que omitam a liberação.

A configuração que assegura exclusão mútua durante cada atualização é''',
['iniciar S em 1; executar wait(S) antes de ler total e post(S) depois de gravá-lo.',
 'iniciar S em 2; executar wait(S) antes de ler total e post(S) depois de gravá-lo.',
 'iniciar S em 0; executar wait(S) antes de ler total e post(S) depois de gravá-lo.',
 'iniciar S em 1; executar post(S) antes de ler total e wait(S) depois de gravá-lo.',
 'iniciar S em 1; executar wait(S) após ler total e post(S) após calcular a soma.'],
'A',
'Uma unidade inicial permite a entrada de uma thread. A aquisição antes da leitura e a liberação após a escrita abrangem toda a operação composta. Inicializar em 2 permite concorrência; iniciar em 0 bloqueia ambas. Inverter ou encurtar a região protegida não garante exclusão na atualização inteira.',
['Atende: uma única permissão protege leitura, soma e escrita em conjunto.',
 'Não atende: duas permissões permitem que ambas as threads executem a atualização ao mesmo tempo.',
 'Não atende: ambas aguardariam uma permissão que ninguém chega a liberar.',
 'Não atende: o post anterior à entrada aumenta a disponibilidade em vez de adquirir exclusão.',
 'Não atende: a leitura e a gravação ficam fora da proteção completa, permitindo perda de atualização.'], ['semaphore'], 'code')

add(8,1,'Active Directory: vínculo de GPO à OU de computadores',
'''Em um domínio Active Directory com Windows Server 2022, os objetos de computador das estações de uma unidade estão na OU Estacoes. Deseja-se aplicar uma configuração de computador somente a essas estações. Não há herança bloqueada, filtros WMI, restrições de segurança, loopback ou outras GPOs que interfiram.

Para definir o escopo pela localização desses objetos no diretório, o administrador deve''',
['vincular a GPO ao grupo de segurança que contém os usuários da unidade.',
 'vincular a GPO à OU dos usuários e incluir a regra em Configuração do Usuário.',
 'vincular a GPO à OU Estacoes e incluir a regra em Configuração do Computador.',
 'vincular a GPO ao domínio e usar o nome da OU como descrição da regra.',
 'vincular a GPO à conta de um administrador e incluir a regra no perfil desse usuário.'],
'C',
'A localização relevante é a dos objetos de computador. O vínculo à OU Estacoes delimita o escopo pretendido, e a regra pertence à parte Configuração do Computador. Grupos e contas individuais não são locais de vínculo de GPO; uma descrição não restringe um vínculo ao domínio.',
['Não atende: um grupo pode participar de filtragem de segurança, mas não é local de vínculo de GPO.',
 'Não atende: troca o objeto de computador pelo usuário e usa a categoria errada para a configuração solicitada.',
 'Atende: combina o contêiner dos computadores com a categoria de configuração correspondente.',
 'Não atende: o vínculo ao domínio tem outro escopo; a descrição não o restringe à OU.',
 'Não atende: a conta individual não é local de vínculo e não define o escopo dos computadores.'], ['gpo'])

add(9,0,'IPv6: equivalência de representação textual com compressão de zeros',
'''Um endereço IPv6 foi registrado como

2001:0db8:0000:0000:0034:0000:0000:009a

A representação abaixo que é sintaticamente válida e identifica exatamente esse mesmo endereço é''',
['2001:db8::34::9a', '2001:db8:34::9a', '2001:db8::34:0:9a', '2001:db8::34:0:0:9a', '2001:db8:0:0:3400::9a'],
'D',
'Em 2001:db8::34:0:0:9a há seis grupos explícitos; :: representa os dois grupos de zeros que faltam. A expansão produz 2001:0db8:0000:0000:0034:0000:0000:009a. Zeros à esquerda podem ser omitidos, mas a posição e o valor dos grupos devem ser preservados.',
['Não atende: duas ocorrências de :: tornam a representação inválida.',
 'Não atende: coloca o grupo 34 na terceira posição, diferente da quinta posição original.',
 'Não atende: com cinco grupos explícitos, :: insere três zeros e desloca 34 para a sexta posição.',
 'Atende: a expansão dos dois grupos omitidos reproduz todos os oito grupos originais.',
 'Não atende: 3400 representa valor diferente de 0034; zeros à direita não podem ser descartados.'], ['ipv6'], 'numeric')

add(9,1,'Ethernet: aprendizagem por MAC de origem e flooding de destino desconhecido',
'''Um switch possui somente três portas, P1, P2 e P3, todas ativas na mesma VLAN. A tabela MAC está inicialmente vazia. Primeiro chega a P1 um quadro unicast com origem A e destino B. Depois chega a P2 um quadro unicast com origem B e destino A. Não há outros quadros, expiração de entradas, limitações de aprendizagem ou filtros.

As portas de saída do primeiro e do segundo quadro são, respectivamente,''',
['P2; P1 e P3.', 'P2 e P3; P1.', 'P1, P2 e P3; P1.', 'P2 e P3; P1 e P3.', 'P3; P2.'],
'B',
'No primeiro quadro, o switch aprende A em P1, mas ainda não conhece B: envia às demais portas da VLAN, P2 e P3. No segundo, aprende B em P2 e já conhece A em P1: encaminha somente a P1. A aprendizagem usa o endereço de origem; a decisão de saída considera o destino.',
['Não atende: B era desconhecido no primeiro quadro, e A já era conhecido no segundo.',
 'Atende: aplica flooding inicialmente e encaminhamento seletivo após aprender A.',
 'Não atende: o primeiro quadro não deve voltar à própria porta de entrada P1.',
 'Não atende: o segundo quadro tem destino A conhecido e não exige cópia para P3.',
 'Não atende: não há fundamento para selecionar apenas P3 inicialmente ou devolver o segundo a P2.'], ['switch'], 'numeric')

add(9,2,'OSPFv2: caminhos intra-área de igual custo após alteração de enlace',
'''Em uma única área OSPFv2, R1 alcança R4 somente por três caminhos: direto, de custo 12; por R2, com custos 3 e 5; por R3, com custos 6 e 3. Os custos são os da direção de R1 para R4 e já incluem todos os enlaces de cada caminho. Não há rotas externas ou de outros protocolos.

O custo do enlace direto é reduzido de 12 para 8 e ocorre nova convergência. R1 está configurado para instalar até dois próximos saltos OSPF de igual custo. Os próximos saltos instalados para R4 e o custo das rotas são''',
['somente R4, custo 8.', 'somente R2, custo 8.', 'R2 e R3, custo 8.', 'R3 e R4, custo 9.', 'R2 e R4, custo 8.'],
'E',
'Antes da mudança, o caminho por R2 soma 3+5=8 e o por R3 soma 6+3=9. Após a redução, o direto também custa 8. Portanto R2 e R4 são os dois próximos saltos de menor custo. A quantidade de saltos não desfaz o empate em custo OSPF nesse cenário.',
['Não atende: omite o caminho por R2, que também custa 8 e cabe no limite de dois caminhos.',
 'Não atende: omite o enlace direto, cujo novo custo é 8.',
 'Não atende: o caminho por R3 custa 9, superior ao mínimo.',
 'Não atende: mistura o caminho de custo 9 com o direto, que custa 8.',
 'Atende: conserva os dois próximos saltos cujo custo acumulado mínimo é 8.'], ['ospf'], 'numeric')

add(10,0,'VoIP: distinção entre sinalização SIP e mídia RTP',
'''Uma solução de telefonia IP utiliza SIP para estabelecer as chamadas e RTP para transportar o áudio. Em uma captura, há mensagens INVITE e BYE, além de fluxos de pacotes com amostras de voz. Não há encapsulamento da mídia nas mensagens SIP.

Nessa solução, a associação correta é''',
['SIP sinaliza o início e o encerramento da sessão; RTP transporta a mídia de áudio.',
 'SIP transporta as amostras de áudio; RTP negocia o início e o encerramento da sessão.',
 'SIP e RTP transportam apenas sinalização; a voz é conteúdo obrigatório do protocolo IP.',
 'SIP transporta as amostras de áudio; RTP reserva a capacidade dos enlaces para a chamada.',
 'SIP reserva a capacidade dos enlaces; RTP garante entrega e atraso constante dos pacotes.'],
'A',
'As mensagens SIP descritas controlam a sessão. Os fluxos RTP carregam a mídia em tempo real. RTP não fornece, isoladamente, reserva de recursos, garantia de entrega ou atraso constante; tais garantias não decorrem da adoção desses dois protocolos.',
['Atende: relaciona cada protocolo à função efetivamente descrita.',
 'Não atende: inverte as funções de sinalização e transporte de mídia.',
 'Não atende: RTP transporta mídia; IP não define conteúdo obrigatório de voz.',
 'Não atende: troca a função do SIP e atribui reserva de recursos ao RTP.',
 'Não atende: SIP não é reserva de enlace e RTP não fornece as garantias enunciadas.'], ['sip','rtp'])

add(10,1,'Web Proxy: identificação do papel reverso diante dos servidores de aplicação',
'''Um banco disponibiliza o endereço público portal.exemplo. As requisições recebidas nesse endereço chegam a um servidor HTTP, que as encaminha aos servidores internos de aplicação e devolve as respostas aos clientes. Os clientes utilizam a URL do portal e não configuram esse servidor como intermediário de sua navegação em outros sites.

O papel exercido pelo servidor HTTP nesse fluxo é o de''',
['proxy direto dos clientes, selecionando qualquer destino externo da navegação.',
 'servidor DNS recursivo, resolvendo nomes antes de cada resposta HTTP.',
 'proxy reverso dos serviços internos, recebendo o tráfego destinado ao portal.',
 'cliente DHCP dos navegadores, distribuindo endereços aos usuários externos.',
 'agente SNMP das aplicações, convertendo requisições HTTP em consultas à MIB.'],
'C',
'O intermediário representa o serviço publicado: recebe tráfego destinado ao portal, consulta backends e responde ao cliente. Esse é o fluxo de proxy reverso. No proxy direto, o intermediário atua para clientes que o usam para alcançar outros destinos.',
['Não atende: o cenário publica um serviço e não descreve navegação dos clientes por proxy direto.',
 'Não atende: resolver nomes não é a atividade HTTP de intermediação dos backends descrita.',
 'Atende: identifica a representação dos serviços internos diante dos clientes externos.',
 'Não atende: o fluxo não distribui parâmetros de rede nem executa DHCP.',
 'Não atende: as requisições são encaminhadas às aplicações, sem conversão para SNMP.'], ['proxy'])

add(11,0,'RBAC: remoção central de permissão e autorizações futuras',
'''Em um sistema RBAC sem hierarquia de papéis, Ana possui somente o papel Analista, e Bruno possui somente o papel Supervisor. O papel Analista contém consultar e exportar; Supervisor contém consultar e aprovar. Não existem permissões diretas, outros papéis ou regras de exceção. Cada nova autorização consulta a configuração vigente, sem cache.

O administrador remove exportar do papel Analista, preservando as demais associações. A consequência para as novas autorizações é''',
['Ana mantém exportar por continuar associada ao papel, e Bruno perde aprovar.',
 'Ana perde consultar e exportar, enquanto Bruno conserva somente aprovar.',
 'Ana passa a obter exportar de Supervisor, mesmo sem associação a esse papel.',
 'Ana conserva consultar e perde exportar, enquanto Bruno conserva suas duas permissões.',
 'Ana perde apenas o nome do papel, mas as duas permissões ficam atribuídas diretamente a ela.'],
'D',
'Permissões são obtidas pelos papéis atribuídos. A remoção altera o conjunto de Analista para {consultar}; Supervisor não é modificado. Nas novas verificações, sem cache, Ana não obtém exportar e Bruno continua obtendo consultar e aprovar.',
['Não atende: a associação ao papel não preserva uma permissão removida, e Supervisor não foi alterado.',
 'Não atende: consultar permanece em Analista e em Supervisor.',
 'Não atende: Ana não possui Supervisor, e esse papel nem contém exportar.',
 'Atende: aplica a alteração ao papel afetado e preserva as associações restantes.',
 'Não atende: remover uma permissão do papel não converte permissões em atribuições diretas.'], ['rbac'])

add(11,1,'Assinatura digital: verificação sobre a sequência de bytes assinada',
'''Um arquivo de texto F possui assinatura digital destacada S, calculada sobre seus bytes, sem etapa de normalização. Uma rotina altera quebras de linha de LF para CRLF e produz F2, mantendo a mesma aparência textual. Pelo menos um byte é alterado. A chave pública do signatário foi obtida de modo autenticado; não há comprometimento de chave ou falha criptográfica.

Ao verificar F2 com a assinatura original S, espera-se que a verificação''',
['falhe, pois a assinatura original se refere à sequência de bytes de F, que foi modificada.',
 'tenha sucesso, pois a aparência textual equivalente preserva toda assinatura digital.',
 'tenha sucesso, pois a chave pública transforma automaticamente CRLF novamente em LF.',
 'falhe, pois a utilização de uma assinatura destacada impede a verificação de arquivos de texto.',
 'tenha sucesso, pois alterações de quebra de linha são excluídas pelo algoritmo sem configuração.'],
'A',
'A entrada autenticada são os bytes de F, não sua apresentação visual. O cenário exclui normalização e declara alteração de bytes; S não deve validar F2. Uma assinatura destacada é válida como forma de armazenamento, mas precisa ser verificada contra o conteúdo correspondente.',
['Atende: reconhece que a alteração da entrada rompe a verificação da assinatura original.',
 'Não atende: equivalência visual não implica igualdade dos bytes assinados.',
 'Não atende: a chave pública participa da verificação criptográfica, não dessa conversão textual.',
 'Não atende: o armazenamento destacado não impede assinar e verificar texto.',
 'Não atende: o enunciado exclui normalização; não há dispensa automática desses bytes.'], ['signature'])

add(11,2,'Defesa em profundidade: resposta ao fracasso de uma barreira preventiva',
'''Uma instituição utiliza segmentação de rede, autenticação multifator e detecção de atividades suspeitas com resposta operacional. Uma credencial válida foi usada indevidamente e uma barreira preventiva não conteve a tentativa. A equipe precisa preservar a estratégia de defesa em profundidade.

A decisão coerente com essa estratégia é''',
['retirar a monitoração, pois ela só tem utilidade quando os controles preventivos funcionam.',
 'concentrar os controles na autenticação, pois a validade da credencial torna dispensável a segmentação.',
 'substituir as camadas por um único controle, tratando sua aprovação como garantia de proteção integral.',
 'dispensar a resposta operacional, pois a repetição de controles preventivos substitui a investigação.',
 'acionar os controles de detecção e resposta e revisar a barreira falha, mantendo camadas complementares.'],
'E',
'Defesa em profundidade combina barreiras para que a falha de uma delas não esgote a proteção. Detecção e resposta continuam relevantes após uma prevenção falhar; a análise também deve orientar a correção da barreira. A simples presença de uma credencial válida não elimina os demais controles.',
['Não atende: a monitoração é especialmente útil para identificar atividades que superaram a prevenção.',
 'Não atende: concentra a proteção e descarta uma camada que pode limitar o alcance da atividade.',
 'Não atende: uma barreira única não preserva a proteção por camadas complementares.',
 'Não atende: repetir prevenção não executa as atividades de investigação e resposta.',
 'Atende: mantém a complementaridade e usa o incidente para melhorar o controle que falhou.'], ['depth'])

add(11,3,'OpenID Connect: validação do nonce vinculado à requisição de autenticação',
'''Um cliente OpenID Connect 1.0 iniciou uma autenticação com nonce N1, guardado na sessão correspondente. Recebeu um ID Token com assinatura, emissor, audiência e prazo válidos, mas com a claim nonce igual a N2, diferente de N1. O servidor de autorização recebeu N1 na requisição; não há outra autenticação pendente nessa sessão.

Quanto à vinculação dessa resposta à autenticação iniciada, o cliente deve''',
['aceitar o token, pois a assinatura válida substitui a comparação do nonce.',
 'rejeitar o token, pois o nonce recebido não corresponde ao enviado nessa autenticação.',
 'substituir N1 por N2 na sessão e aceitar o token após essa atualização.',
 'aceitar o token, pois nonce identifica o servidor emissor e pode variar em cada resposta.',
 'ignorar a claim nonce e usar a audiência como identificador exclusivo dessa tentativa.'],
'B',
'Quando nonce foi enviado na requisição, o valor no ID Token deve coincidir com ele. Essa comparação vincula a resposta à tentativa de autenticação e ajuda a mitigar replay. As outras validações aprovadas não dispensam a verificação que falhou; mudar o valor esperado a partir da resposta a inutilizaria.',
['Não atende: verificar a assinatura não demonstra correspondência com o nonce da sessão.',
 'Atende: rejeita a resposta cujo vínculo com a tentativa iniciada não foi confirmado.',
 'Não atende: ajustar o valor esperado ao recebido elimina a finalidade da comparação.',
 'Não atende: a identidade do emissor é tratada por iss, não por um nonce livremente substituível.',
 'Não atende: a audiência identifica o destinatário do token e pode se repetir em muitas tentativas.'], ['oidc'])

add(12,0,'Nuvem: classificação de alterações verticais e horizontais de capacidade',
'''Em uma aplicação em nuvem, a ação I substitui cada máquina de 2 vCPUs e 4 GiB por uma de 4 vCPUs e 8 GiB, preservando a quantidade de máquinas. A ação II mantém o tamanho de cada máquina e aumenta a quantidade de duas para quatro instâncias. A aplicação admite ambas as configurações; não se pede avaliar custo ou disponibilidade.

As ações I e II correspondem, respectivamente, a escalabilidade''',
['horizontal e vertical.', 'horizontal e horizontal.', 'vertical e vertical.', 'vertical e horizontal.', 'híbrida e vertical.'],
'D',
'I amplia a capacidade de cada recurso, caracterizando escalabilidade vertical. II amplia a quantidade de instâncias de mesmo tamanho, caracterizando escalabilidade horizontal. A classificação decorre do recurso alterado, não da duplicação numérica dos totais.',
['Não atende: inverte as duas formas de ampliação descritas.',
 'Não atende: I não altera a quantidade de instâncias.',
 'Não atende: II não altera o tamanho individual dos recursos.',
 'Atende: distingue capacidade por instância de quantidade de instâncias.',
 'Não atende: I descreve apenas aumento vertical; II descreve aumento horizontal.'], ['scale'], 'numeric')

add(12,1,'Banco gerenciado em nuvem: responsabilidade pelo acesso aos dados',
'''Uma instituição contrata um banco de dados gerenciado. Pelo contrato, o provedor opera a infraestrutura física, o sistema operacional e a manutenção do mecanismo de banco. A instituição define os usuários de sua aplicação e as permissões de consulta e alteração dos dados. Uma equipe propõe conceder acesso amplo a todos os usuários, alegando que o serviço gerenciado transfere ao provedor a responsabilidade pelas permissões da aplicação.

À luz da divisão contratual descrita, a instituição deve''',
['aceitar a proposta, pois o gerenciamento do mecanismo torna públicas as tabelas da aplicação.',
 'aceitar a proposta, pois a operação da infraestrutura substitui a política de acesso aos dados.',
 'definir e revisar as permissões dos usuários, preservando a responsabilidade que lhe foi atribuída.',
 'transferir a política de negócio ao sistema operacional, pois usuários deixam de existir no banco gerenciado.',
 'impedir o provedor de manter o mecanismo, pois o gerenciamento de usuários exige operar a infraestrutura física.'],
'C',
'O contrato separa a operação da plataforma e a definição dos acessos da aplicação. O gerenciamento pelo provedor não elimina as decisões que permanecem sob controle da instituição. Ela deve administrar as permissões conforme sua política e revisar concessões excessivas.',
['Não atende: serviço gerenciado não equivale a publicação irrestrita das tabelas.',
 'Não atende: operar infraestrutura não estabelece quais usuários podem acessar os dados.',
 'Atende: mantém com a instituição a decisão de acesso explicitamente atribuída a ela.',
 'Não atende: usuários e autorizações continuam necessários; o sistema operacional não decide a política de negócio.',
 'Não atende: as duas responsabilidades podem ser separadas conforme o contrato do cenário.'], ['managed'])

add(13,0,'Git: efeito de fetch sobre referência remota e branch local',
'''Em um repositório Git, main está selecionada e aponta para o commit C1. O remoto origin possui main apontando para C2, descendente de C1. A referência local origin/main ainda aponta para C1. O refspec de busca é +refs/heads/*:refs/remotes/origin/* e não há hooks ou configurações adicionais que alterem esse comportamento.

Após executar com sucesso apenas git fetch origin, os destinos de main e origin/main são, respectivamente,''',
['C1 e C2.', 'C2 e C2.', 'C2 e C1.', 'C1 e C1.', 'um novo commit de merge e C2.'],
'A',
'O fetch obtém os objetos e atualiza as referências de acompanhamento de acordo com o refspec. Assim, origin/main passa a C2. Ele não executa merge ou rebase na main selecionada, que permanece em C1; tampouco cria um commit de integração.',
['Atende: atualiza a referência de acompanhamento sem integrar a mudança à branch local.',
 'Não atende: pressupõe avanço de main que fetch, isoladamente, não realiza.',
 'Não atende: inverte a referência atualizada e a que permanece inalterada.',
 'Não atende: ignora a atualização prevista pelo refspec e pela execução bem-sucedida.',
 'Não atende: buscar objetos e referências não cria um commit de merge.'], ['fetch'], 'code')

add(14,0,'Testes: instruções executadas e resultados das decisões cobertos',
'''Considere o pseudocódigo, executado de início a fim sem exceções:

1  total <- 0
2  se x > 0 então
3      total <- total + 1
4  fim-se
5  se y > 0 então
6      total <- total + 2
7  fim-se
8  retornar total

Para esta medição, as instruções executáveis são somente as linhas 1, 3, 6 e 8. A cobertura de decisões é a fração dos quatro resultados possíveis dos dois se (verdadeiro e falso de cada um) exercitados pelo conjunto de testes. Executa-se somente o teste x=1, y=1.

As coberturas de instruções e de decisões são, respectivamente,''',
['50% e 50%.', '50% e 100%.', '75% e 50%.', '100% e 100%.', '100% e 50%.'],
'E',
'O teste executa as linhas 1, 3, 6 e 8: 4/4=100% das instruções definidas. Ele exercita o resultado verdadeiro de cada decisão, mas nenhum resultado falso: 2/4=50%. Isso ilustra que executar todas as instruções não implica exercitar os dois resultados de todas as decisões.',
['Não atende: todas as quatro instruções indicadas são executadas, não apenas metade.',
 'Não atende: inverte a situação das instruções e dos resultados das decisões.',
 'Não atende: não há uma das quatro instruções definida como não executada.',
 'Não atende: os resultados falsos de ambos os se não foram exercitados.',
 'Atende: conta quatro instruções e dois dos quatro resultados das decisões.'], ['coverage'], 'code')

add(15,0,'Governança de dados: decisão do owner e execução operacional pelo steward',
'''Uma política de governança atribui ao data owner a aprovação das definições de negócio de um domínio de dados e ao data steward a manutenção do glossário e a triagem de problemas de qualidade segundo essas definições. A área de cadastro propõe mudar o significado de cliente ativo. A proposta afeta relatórios de outras áreas e ainda não foi aprovada.

Conforme essa distribuição de responsabilidades, o encaminhamento adequado é''',
['o steward publicar a nova definição como definitiva e solicitar aprovação apenas se houver reclamação.',
 'o steward reunir os impactos e submeter a mudança ao owner, atualizando o glossário após a aprovação.',
 'o owner transferir sua aprovação aos usuários que primeiro consultarem os relatórios afetados.',
 'o steward alterar somente os relatórios, mantendo a definição antiga no glossário para evitar revisão.',
 'o owner deixar a definição a cargo de cada área, dispensando a coordenação do domínio compartilhado.'],
'B',
'A mudança é uma decisão de significado de negócio reservada ao owner. O steward prepara o encaminhamento e mantém a documentação conforme a decisão aprovada. Publicar antes da aprovação, manter documentação divergente ou fragmentar uma definição compartilhada contraria as atribuições dadas.',
['Não atende: antecipa uma decisão cuja aprovação pertence ao owner.',
 'Atende: organiza a análise operacional, respeita a alçada decisória e mantém o glossário coerente.',
 'Não atende: os primeiros usuários dos relatórios não receberam a responsabilidade de aprovação.',
 'Não atende: preserva divergência deliberada entre a definição documentada e os relatórios.',
 'Não atende: elimina a coordenação de um domínio cujo significado afeta várias áreas.'], ['owner'])

STYLE = {
 'concept': (32,8,'Contexto técnico delimitado e comando direto, seguido de cinco afirmações sobre comportamento ou escolha de configuração.'),
 'code': (43,10,'Estrutura técnica explícita no enunciado e cinco alternativas que respondem à mesma transformação, configuração ou consequência solicitada.'),
 'numeric': (57,13,'Pedido técnico com resposta por valor ou identificação curta, apresentado em cinco alternativas comparáveis. A referência não é evidência de frequência nem de um método específico de cálculo.'),
}

def make(q):
    question,page,trait = STYLE[q.pop('styleType')]
    ref={'orgao':'Tribunal Regional do Trabalho da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo 001','questao':question,'pagina':page,'origem':FCC_FILE+'; cópia secundária do PDF em '+FCC_URL,'caracteristicaAplicada':trait+' Dados e alternativas autorais aplicam essa construção ao tópico '+q['topico']+'.','limites':'Evidência editorial pontual, sem certificação técnica da questão autoral nem generalização da frequência desse formato na banca.'}
    tech=q.pop('fontesTecnicas')
    fcc={'titulo':'FCC — TRT4, Analista Judiciário, Tecnologia da Informação, 2022, A14 Tipo 001','url':FCC_URL,'arquivo':FCC_FILE,'localizador':f'{FCC_FILE}; === PAGINA {page} ===, questão {question}; texto efetivamente lido em 2026-12-01.'}
    content={'titulo':'Conteúdo programático local — Conhecimentos específicos de Desenvolvimento de Sistemas','arquivo':CONTENT,'localizador':CONTENT+'; bloco '+q['materia']+'. Delimita o escopo; não é fundamentação técnica da resposta.'}
    q['fontes']=tech+[fcc,content]
    q['referenciasEstilo']=[ref]
    q['verificacoes']=['Documental: fontes primárias listadas efetivamente consultadas pela web; verificados os recortes e localizadores indicados.','Analítica: cenário resolvido e cinco alternativas examinadas separadamente, com conferência da resposta única. Não foi executado o ambiente técnico descrito.','Editorial: exemplos FCC acima lidos e aplicados à construção autoral; objetivos comparados aos itens de SIM-001 a SIM-004 para evitar repetição do mesmo recorte.']
    folder=ROOT/q['pasta']
    assert not folder.exists(), 'ID já existe: '+q['id']
    version=folder/'v01'
    version.mkdir(parents=True)
    (version/'questao.txt').write_text('\n'.join(['ID: '+q['id'],'Versão: v01','Matéria: '+q['materia'],'Tópico: '+q['topico'],'','ENUNCIADO',q['enunciado'],'',*[f'{k}) {q["alternativas"][k]}' for k in LETTERS]])+'\n',encoding='utf-8')
    key=['ID: '+q['id'],'Versão: v01','Gabarito proposto: '+q['gabarito'],'O que o comando pede: selecionar a alternativa que atende ao cenário e à determinação expressa.','','RESOLUÇÃO',q['resolucao'],'','ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',*[f'{k}) {q["justificativas"][k]}' for k in LETTERS],'','FONTES TÉCNICAS CONSULTADAS']
    key.extend('- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador'] for s in tech+[content])
    key.extend(['','REFERÊNCIAS REAIS DE ESTILO FCC','- Órgão, cargo e ano: '+ref['orgao']+'; '+ref['cargo']+'; 2022.',f'- Caderno, questão e página: A14, Tipo 001; questão {question}; página {page}.','- Origem verificável: '+ref['origem'],'- Característica observada: '+trait,'- Aplicação nesta questão autoral: '+ref['caracteristicaAplicada'],'- Limites da referência: '+ref['limites'],'','VERIFICAÇÕES REALIZADAS',*q['verificacoes'],'','PENDÊNCIAS','Nenhuma de elaboração. Aguardando auditorias independentes.'])
    (version/'gabarito-comentado.txt').write_text('\n'.join(key)+'\n',encoding='utf-8')
    task=next(t for t in PLAN['elaboradores'] if q['id'] in t['ids'])
    scope={7:'segurança em pipelines (DevSecOps); observabilidade (logs, métricas e traces); Docker;',8:'sincronização; Active Directory;',9:'elementos de interconexão; IPv4 e IPv6; protocolos de roteamento OSPF e BGP;',10:'serviços de e-mail, DHCP e Web Proxy; VoIP, ToIP e videoconferência: SIP, H.323, Multicast e IGMP;',11:'RBAC e MFA; certificados e assinaturas digitais; defesa em profundidade; IAM, SSO, OAuth 2.0 e OpenID Connect (OIDC).',12:'escalabilidade; uso de serviços gerenciados de banco de dados, mensageria, armazenamento e integração.',13:'VERSIONAMENTO DE CÓDIGO COM GIT;',14:'LEVANTAMENTO DE REQUISITOS, TESTES, INTEGRAÇÃO E DOCUMENTAÇÃO TÉCNICA.',15:'GOVERNANÇA DE DADOS, AUTENTICAÇÃO E CONTROLE DE ACESSO.'}[int(task['codigo'])]
    control=['ID: '+q['id'],'Matéria: '+task['codigo']+' - '+q['materia'],'Arquivo do elaborador: '+q['perfil'],'Tópico do conteúdo: '+scope,'Objetivo da questão: '+q['topico'],'Tarefa de origem: SIM-005, lote C; ID reservado no plano do coordenador.','Responsável pela elaboração: '+OWNER,'Dificuldade estimada: '+q['dificuldadeEstimada'],'Estado: PENDENTE_AUDITORIA','Versão atual completa: v01','Versão em elaboração: nenhuma','Enunciado atual: '+q['pasta']+'/v01/questao.txt','Gabarito atual: '+q['pasta']+'/v01/gabarito-comentado.txt','Pendências: nenhuma de elaboração; aguardando três auditorias independentes.','Histórico:','- 2026-12-01 | v01 | '+OWNER+' | Questão autoral elaborada, fontes efetivamente consultadas e alternativas conferidas.']
    (folder/'controle.txt').write_text('\n'.join(control)+'\n',encoding='utf-8')
    for field in ['perfil','pasta']:
        q.pop(field)
    return q

assert len(DATA)==19 and len({q['id'] for q in DATA})==19
final=[make(q) for q in DATA]
for code in range(7,16):
    items=[q for q in final if int(q['id'].split('-')[2])==code]
    task=next(t for t in PLAN['elaboradores'] if int(t['codigo'])==code)
    assert len(items)==task['quantidade']
    (BASE/'entregas'/f'{code:02d}.json').write_text(json.dumps({'elaborador':f'{code:02d}','responsavel':OWNER,'questoes':items},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
returns=[]
for q in final:
    record=next(r for r in PLAN['questoes'] if r['id']==q['id'])
    returns.append({'simulado':'SIM-005','responsavel':OWNER,'papel':'ELABORADOR','questao':q['id'],'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','controle':record['controle'],'enunciado':record['pasta']+'/v01/questao.txt','gabaritoComentado':record['pasta']+'/v01/gabarito-comentado.txt','pendencias':'nenhuma de elaboração; aguardando auditorias'})
(BASE/'retornos-elab-c.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'simulado':'SIM-005','responsavel':OWNER,'total':len(final),'versao':'v01','letras':dict(Counter(q['gabarito'] for q in final))},ensure_ascii=True))
