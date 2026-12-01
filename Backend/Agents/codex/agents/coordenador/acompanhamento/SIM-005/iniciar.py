"""Reserva e plano do novo simulado; preserva integralmente as entregas anteriores."""
from pathlib import Path
import re
import subprocess
import sys

BASE = Path(__file__).resolve().parent
PREVIOUS = BASE.parent / 'SIM-004'
TOPICS = [
 ['Scrum: refinamento do Product Backlog e planejamento da Sprint', 'UML 2.5: relações include e extend entre casos de uso', 'Requisitos não funcionais: critérios mensuráveis de desempenho', 'XP: programação em pares e propriedade coletiva do código'],
 ['COBIT 2019: distinção entre governança e gestão e domínio EDM', 'SLAs e OLAs: compromissos internos para suportar o nível contratado', 'Melhoria contínua: ciclo PDCA e indicadores de resultado em serviço de TI'],
 ['Python 3: geradores, consumo e avaliação sob demanda', 'Java: imutabilidade de String e referências', 'C#/.NET: execução adiada de LINQ e materialização com ToList', 'C: aritmética de ponteiros e diferença dentro do mesmo array', 'PHP 8: igualdade, identidade e comparações entre tipos', 'SOLID: substituição de Liskov e contratos comportamentais', 'GitFlow: hotfix e integração entre ramos de manutenção e desenvolvimento'],
 ['PostgreSQL 15: NOT IN, NULL e NOT EXISTS correlacionado', 'PostgreSQL 15: LAG em partição e ordenação explícitas', 'PostgreSQL 15: UNIQUE NULLS NOT DISTINCT e duplicação de nulos', 'PL/pgSQL: SELECT INTO sem STRICT e variável FOUND', 'Oracle 19c PL/SQL: modos IN e IN OUT de parâmetros', 'Modelagem dimensional: aditividade de medidas e saldo ao longo do tempo'],
 ['JavaScript: escopo léxico de let e closures em laços', 'CSS3: posicionamento de itens em Grid com linhas explícitas', 'OpenAPI 3.0.3: propriedade obrigatória e valor nullable em schema de objeto', 'WCAG 2.2: tamanho mínimo de alvo e exceções do critério 2.5.8', 'Vue.js 3: propriedades computadas e dependências reativas'],
 ['Arquitetura hexagonal: substituição de adaptador sem dependência da infraestrutura no domínio', 'Mensageria: fila de trabalho e distribuição de mensagens entre consumidores', 'Resiliência: estados fechado, aberto e semiaberto de circuit breaker', 'DDD: linguagem ubíqua no contexto delimitado'],
 ['DevSecOps: verificação de proveniência e assinatura de artefatos no pipeline', 'Docker: volumes e persistência independente do ciclo de vida do container', 'Observabilidade: contexto de trace e correlação de chamadas distribuídas'],
 ['Sincronização: seção crítica e exclusão mútua com semáforo binário', 'Active Directory: unidades organizacionais e vinculação de políticas de grupo'],
 ['IPv6: compressão textual válida e omissão de grupos de zeros', 'Redes Ethernet: aprendizagem de endereços MAC e encaminhamento em switch', 'OSPF: escolha de caminho pelo custo acumulado de enlaces'],
 ['SIP e RTP: sinalização de sessão e transporte da mídia em VoIP', 'Web Proxy: encaminhamento direto e proxy reverso em serviço corporativo'],
 ['RBAC: atribuição de permissões a papéis e de usuários a papéis', 'Assinaturas digitais: autenticação da origem e detecção de alteração', 'Defesa em profundidade: controles preventivos e detectivos complementares', 'OpenID Connect: função do ID Token em relação ao access token'],
 ['Nuvem: dimensionamento vertical e horizontal em cenário explícito', 'Serviços gerenciados: responsabilidades de operação do provedor e do cliente'],
 ['Git: git fetch e atualização de referências de acompanhamento remoto'],
 ['Testes: cobertura de decisões e de instruções em pseudocódigo definido'],
 ['Governança de dados: responsabilidades de data owner e data steward em política explícita'],
 ['Inglês técnico: finalidade expressa por so that em texto autoral sobre implantação', 'Inglês técnico: recomendação e obrigação expressas por verbos modais em texto autoral'],
]

source = (PREVIOUS / 'preparar-plano.py').read_text(encoding='utf-8-sig')
source = re.sub(r'TOPICS=\[.*?\n\]\n', 'TOPICS=' + repr(TOPICS) + '\n', source, count=1, flags=re.S)
source = source.replace('SIM-003/plano.json', 'SIM-004/plano.json')
source = source.replace('SIM-004', 'SIM-005').replace('s4_', 's5_')
# A origem dos nomes das matérias permanece sendo o último plano existente.
source = source.replace("BASE.parent/'SIM-005/plano.json'", "BASE.parent/'SIM-004/plano.json'")
source = source.replace('2026-11-30', '2026-12-01').replace('Simulado 04', 'Simulado 05')
source = source.replace('aos 150 itens de SIM-001, SIM-002 e SIM-003', 'aos 200 itens de SIM-001, SIM-002, SIM-003 e SIM-004')
source = source.replace('assert len(old)==150', 'assert len(old)==200')
(BASE / 'preparar-plano.py').write_text(source, encoding='utf-8')
manager = (PREVIOUS / 'gerenciar.py').read_text(encoding='utf-8-sig')
manager = manager.replace('SIM-004', 'SIM-005').replace('s4_', 's5_').replace('2026-11-30', '2026-12-01').replace('Simulado 04', 'Simulado 05')
(BASE / 'gerenciar.py').write_text(manager, encoding='utf-8')
subprocess.run([sys.executable, str(BASE / 'preparar-plano.py')], check=True)
