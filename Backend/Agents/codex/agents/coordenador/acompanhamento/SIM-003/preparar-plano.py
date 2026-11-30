import json
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
BASE = Path(__file__).resolve().parent
QUOTAS = [4, 3, 7, 6, 5, 4, 3, 2, 3, 2, 4, 2, 1, 1, 1, 2]
TOPICS = [
    ['XP: refatoração e testes de regressão', 'UML 2.5: composição e ciclo de vida', 'Low-code e no-code: limites e responsabilidades', 'Dicionário de dados e documentação de atributos'],
    ['TCO com custos de aquisição, operação e encerramento explicitados', 'Gestão de portfólio e alinhamento estratégico', 'Gestão de stakeholders e comunicação de projetos de TIC'],
    ['Python: fatiamento de sequências', 'Java: fluxo de try, catch e finally', 'C#: implementação explícita de interfaces', 'C: repetição e aritmética inteira definida', 'PHP: operador de coalescência nula', 'SOLID: princípio da inversão de dependência', 'Testes unitários e isolamento de dependências'],
    ['SQL: WHERE, GROUP BY e HAVING', 'SQL: subconsulta correlacionada com EXISTS', 'PostgreSQL 15: CTE recursiva', 'Oracle 19c: exceções em SELECT INTO no PL/SQL', 'H2 Database: restrições de integridade referencial', 'Normalização: dependências transitivas e terceira forma normal'],
    ['HTML5: controles de formulário disabled e readonly', 'Bootstrap 5: breakpoints e grid responsivo', 'Node.js: operações assíncronas com promises e erros', 'WCAG 2.2: rótulos e identificação de campos de entrada', 'XML: namespaces e identificação de elementos'],
    ['DDD: agregados e preservação de invariantes', 'Filas: consumidores concorrentes e reentrega de mensagens', 'Arquitetura multicamadas: responsabilidades e dependências', 'Microsserviços: transações distribuídas e compensações'],
    ['Infraestrutura como código: drift e estado desejado', 'Docker: camadas e cache de construção', 'Canary release: decisão gradual baseada em métricas'],
    ['Alocação de CPU: Round Robin em cenário completamente definido', 'Virtualização de servidores e containers: compartilhamento de kernel'],
    ['ARP: encaminhamento para outra rede em Ethernet IPv4', 'TCP: números de sequência e reconhecimento cumulativo', 'UDP: fronteiras de datagramas e garantias de entrega'],
    ['QoS: modelagem e policiamento de tráfego', 'Serviços de e-mail: papéis de SMTP e IMAP'],
    ['WAF e firewall de rede: escopos complementares', 'Zero Trust: verificação de acesso sem confiança por localização', 'IDS e IPS: detecção e prevenção em linha', 'OWASP Top 10:2021: falhas de configuração de segurança'],
    ['Migração para nuvem: rehost e refactor', 'Serviços gerenciados de mensageria e responsabilidades da aplicação'],
    ['Git: desfazer commit compartilhado com revert'],
    ['Testes de integração: contrato entre serviços e evidência observável'],
    ['Autenticação, autorização e auditoria: funções distintas no controle de acesso'],
    ['Inglês técnico: condição e consequência em texto autoral sobre cache', 'Inglês técnico: significado contextual de termo em texto autoral sobre logs'],
]
owners = {code: '/root/elab_a' if code in [1,2,3,16] else '/root/elab_b' if code in [4,5,6] else '/root/elab_c' for code in range(1,17)}
profiles = sorted((ROOT/'Backend/Agents/codex/agents/elaboradores').glob('*.txt'))
assert len(profiles) == 16 and sum(QUOTAS) == 50
assert not (ROOT/'Backend/simulados/simulados pendentes/SIM-003').exists()
old = []
preserved = []
for p in sorted((ROOT/'Backend/simulados').glob('*/*/*')):
    if p.is_file():
        preserved.append({'caminho':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
        if p.name == 'simulado.json':
            d=json.loads(p.read_text(encoding='utf-8-sig'))
            old.extend({'simulado':d['id'],'id':q['id'],'materia':q['materia'],'topico':q['topico'],'enunciado':q['enunciado']} for q in d['questoes'])
plan = {'simulado':'SIM-003','titulo':'Banestes - Desenvolvimento de Sistemas - Simulado 03','data':'2026-11-30','meta':50,'tipo':'conhecimentos_especificos','objetivo':'Treino autoral com rodízio de objetivos em relação a SIM-001 e SIM-002','distribuicao':'Quotas iniciais de treino preservadas; não representam incidência oficial da FCC','estado':'EM_ELABORACAO','elaboradores':[],'questoes':[],'historico':[{'data':'2026-11-30','evento':'Plano registrado antes das delegações; 50 IDs livres reservados; três lotes de autoria e três auditores independentes planejados.'}]}
num=0
for code,(profile,qty,topics) in enumerate(zip(profiles,QUOTAS,TOPICS),1):
    cc=f'{code:02d}'
    existing=[int(p.name[-4:]) for p in (ROOT/'Backend/questoes').glob(f'*/*/BAN-DS-{cc}-*')]
    start=max(existing,default=0)+1
    ids=[f'BAN-DS-{cc}-{i:04d}' for i in range(start,start+qty)]
    name=json.loads((ROOT/f'Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-002/entregas/{cc}.json').read_text(encoding='utf-8-sig'))['questoes'][0]['materia']
    task={'codigo':cc,'materia':name,'quantidade':qty,'perfil':profile.relative_to(ROOT).as_posix(),'responsavel':owners[code],'dificuldade':'média, com algumas questões difíceis estimadas; raciocínio sem omissões','estado':'PLANEJADA','ids':ids,'topicos':topics}
    plan['elaboradores'].append(task)
    for qid,topic in zip(ids,topics):
        num+=1
        dest=f'Backend/questoes/questoes pendentes/{profile.stem}/{qid}'
        plan['questoes'].append({'id':qid,'numero':num,'codigo':cc,'materia':name,'topicoAtribuido':topic,'responsavel':owners[code],'versao':None,'pasta':dest,'controle':dest+'/controle.txt','estado':'PLANEJADA','auditorias':{p:{'responsavel':'/root/'+a,'resultado':'NAO_INICIADA','parecer':None} for p,a in [('ESTILO_FCC','aud_estilo'),('PISTAS_DE_RESPOSTA','aud_pistas'),('REDACAO_E_CONFORMIDADE','aud_redacao')]}})
BASE.mkdir(parents=True,exist_ok=True)
(BASE/'entregas').mkdir(exist_ok=True)
(BASE/'plano.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'questoes-anteriores.json').write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'preservacao-anteriores.json').write_text(json.dumps(preserved,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['PLANO E ACOMPANHAMENTO - SIM-003','Data: 2026-11-30','Meta: 50 questões específicas.','Estado: EM_ELABORACAO','Distribuição de treino; não representa previsão nem distribuição oficial da FCC.','Plano detalhado, reservas individuais, caminhos e histórico: plano.json.','Dificuldade: média com algumas difíceis, estimada.','Auditores previstos, distintos de todos os autores: /root/aud_estilo, /root/aud_pistas e /root/aud_redacao.','Auditorias ainda não realizadas.']
for t in plan['elaboradores']:
    lines.append(f"{t['codigo']} | {t['materia']} | {t['quantidade']} | {t['responsavel']} | IDs: {', '.join(t['ids'])}")
lines.extend(['Total: 50. Elaboradas: 0. Aprovadas: 0.','Rodízio: os tópicos atribuídos e os objetivos anteriores estão registrados nos JSON do acompanhamento.','Montagem: não iniciada. Pasta de entrega ainda não criada.','Resolução pelo estudante: não iniciada.'])
(BASE/'plano-e-acompanhamento.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'root':str(ROOT),'total':num,'reservas':[{k:t[k] for k in ['codigo','quantidade','ids','responsavel']} for t in plan['elaboradores']]},ensure_ascii=True))
