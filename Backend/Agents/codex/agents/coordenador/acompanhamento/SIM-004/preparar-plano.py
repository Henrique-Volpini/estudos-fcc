import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
QUOTAS=[4,3,7,6,5,4,3,2,3,2,4,2,1,1,1,2]
TOPICS=[
 ['BPMN: temporizador de borda interruptivo e não interruptivo', 'UML 2.5: interação em diagrama de sequência e fragmento loop', 'Modelagem: distinção entre dados estruturados, semiestruturados e não estruturados', 'Revisão de código: análise estática por pares e registro de correções'],
 ['ISO 31000:2018: análise e avaliação de riscos de TI', 'TOGAF: arquiteturas atual e alvo e análise de lacunas', 'FinOps: economia unitária com custos compartilhados e regra de alocação explícita'],
 ['Python 3: compreensão de dicionários e chaves repetidas', 'Java: contrato equals/hashCode e uso de HashSet em condições definidas', 'C#/.NET: using, IDisposable e liberação de recursos', 'C: strings, terminador nulo, sizeof e strlen', 'PHP 8: passagem por valor e por referência de parâmetros escalares', 'BDD: cenário Given/When/Then orientado a comportamento', 'Uso responsável de assistentes de código: revisão de sugestão e evidências de validação'],
 ['PostgreSQL 15: soma acumulada com janela ROWS explicitada', 'SQL: UNION e UNION ALL com duplicidades declaradas', 'PostgreSQL 15: snapshots em Repeatable Read', 'PostgreSQL 15: CHECK, NULL e NOT NULL', 'Oracle 19c: cursor FOR LOOP em PL/SQL', 'OLAP em nível conceitual: drill-down e roll-up'],
 ['TypeScript: readonly e separação entre verificação estática e execução', 'React: dependências e limpeza de useEffect', 'CSS3: eixos e distribuição de itens em Flexbox', 'APIs: paginação por cursor em cenário com ordenação e inserções delimitadas', 'APIs REST: ETag e If-Match em atualização condicional'],
 ['DDD: objetos de valor e identidade de entidades', 'Cliente-servidor: estado de sessão e distribuição de requisições entre instâncias', 'Eventos: publicação/assinatura e entrega para assinantes distintos', 'Resiliência: orçamento total de timeout e tentativas em cadeia'],
 ['Pipelines: promoção do mesmo artefato imutável entre ambientes', 'Automação de testes de regressão: condições de execução e bloqueio de publicação', 'Kubernetes: requests, limits e decisão de agendamento'],
 ['Linux: redirecionamentos de saída padrão e erro padrão', 'Memória virtual: tradução de endereço com tabela de páginas e deslocamento'],
 ['IPv4: fragmentação em MTU definida e offsets', 'IEEE 802.11ax: OFDMA e compartilhamento do canal', 'MPLS em nível conceitual: labels e encaminhamento'],
 ['RFC 2544: throughput e perda de quadros em testes de desempenho', 'SNMPv3: níveis de segurança e authPriv'],
 ['OWASP Top 10:2021: SSRF e restrição de destinos e saída de rede', 'OAuth 2.0: authorization code com PKCE para cliente público', 'Criptografia híbrida: proteção de dados e encapsulamento de chave', 'SOC, SIEM e EDR: correlação de eventos e resposta em endpoints'],
 ['Alta disponibilidade e resiliência em nuvem: RPO e RTO em cenário definido', 'Armazenamento gerenciado: objetos, arquivos e blocos'],
 ['Kubernetes Deployment: atualização gradual com maxSurge e maxUnavailable explícitos'],
 ['Projeto de testes: particionamento de equivalência e valores de fronteira'],
 ['Governança e qualidade de dados: completude, acurácia, validade e unicidade'],
 ['Inglês técnico: relação de contraste em texto autoral sobre recuperação de dados', 'Inglês técnico: agente e ação em construção passiva de texto autoral'],
]
assert sum(QUOTAS)==50 and [len(t) for t in TOPICS]==QUOTAS
assert not (BASE/'plano.json').exists()
assert not any((ROOT/f'Backend/simulados/{category}/SIM-004').exists() for category in ['simulados pendentes','simulados resolvidos'])
previous=json.loads((BASE.parent/'SIM-003/plano.json').read_text(encoding='utf-8-sig'))
profiles=sorted((ROOT/'Backend/Agents/codex/agents/elaboradores').glob('*.txt'))
assert len(profiles)==16
plan={'simulado':'SIM-004','titulo':'Banestes - Desenvolvimento de Sistemas - Simulado 04','data':'2026-11-30','meta':50,'tipo':'conhecimentos_especificos','objetivo':'Novo treino autoral, com rodízio de objetivos em relação aos 150 itens de SIM-001, SIM-002 e SIM-003.','distribuicao':'Quotas iniciais de treino preservadas; não representam incidência oficial da FCC.','estado':'PLANEJADO','elaboradores':[],'questoes':[],'historico':[{'data':'2026-11-30','evento':'Plano e 50 reservas registrados antes das delegações; autoria em três lotes; auditoria por três responsáveis distintos dos autores.'}],'montagem':{'estado':'NAO_INICIADA'},'resolucaoUsuario':{'estado':'NAO_INICIADA','respondidas':0}}
number=0
for code,(profile,quantity,topics) in enumerate(zip(profiles,QUOTAS,TOPICS),1):
 cc=f'{code:02d}'
 owner='/root/s4_elab_'+('a' if code in [1,2,3,16] else 'b' if code in [4,5,6] else 'c')
 used=[int(p.name[-4:]) for p in (ROOT/'Backend/questoes').glob(f'*/*/BAN-DS-{cc}-*')]
 first=max(used,default=0)+1
 ids=[f'BAN-DS-{cc}-{i:04d}' for i in range(first,first+quantity)]
 materia=previous['elaboradores'][code-1]['materia']
 plan['elaboradores'].append({'codigo':cc,'materia':materia,'quantidade':quantity,'perfil':profile.relative_to(ROOT).as_posix(),'responsavel':owner,'dificuldade':'média com algumas difíceis, estimada; dados suficientes e distratores plausíveis','estado':'PLANEJADA','ids':ids,'topicos':topics})
 for qid,topic in zip(ids,topics):
  number+=1
  folder=f'Backend/questoes/questoes pendentes/{profile.stem}/{qid}'
  plan['questoes'].append({'id':qid,'numero':number,'codigo':cc,'materia':materia,'topicoAtribuido':topic,'responsavel':owner,'versao':None,'pasta':folder,'controle':folder+'/controle.txt','estado':'PLANEJADA','auditorias':{p:{'responsavel':'/root/s4_aud_'+s,'resultado':'NAO_INICIADA','parecer':None} for p,s in [('ESTILO_FCC','estilo'),('PISTAS_DE_RESPOSTA','pistas'),('REDACAO_E_CONFORMIDADE','redacao')]}})
old=[]
preserved=[]
for p in sorted((ROOT/'Backend/simulados').glob('*/*/*')):
 if p.is_file():
  preserved.append({'caminho':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
  if p.name=='simulado.json':
   data=json.loads(p.read_text(encoding='utf-8-sig'))
   old.extend({'simulado':data['id'],**{k:q[k] for k in ['id','materia','topico','enunciado','alternativas']}} for q in data['questoes'])
assert len(old)==150
(BASE/'entregas').mkdir(exist_ok=True)
for name,data in [('plano.json',plan),('questoes-anteriores.json',old),('preservacao-anteriores.json',preserved)]:
 (BASE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['PLANO E ACOMPANHAMENTO - SIM-004','Data: 2026-11-30','Meta: 50 questões específicas.','Estado: PLANEJADO','Quotas de treino; não representam distribuição oficial da FCC.','Detalhes de cada ID, tópico, perfil, responsável e auditorias: plano.json.','Inéditas em relação aos objetivos dos simulados anteriores; refinamento dos tópicos deve respeitar o escopo e ser informado.']
for t in plan['elaboradores']:
 lines.append(f"{t['codigo']} | {t['materia']} | {t['quantidade']} | {t['responsavel']} | {', '.join(t['ids'])}")
lines.extend(['Total: 50. Elaboradas: 0. Aprovadas: 0.','Auditores previstos: /root/s4_aud_estilo, /root/s4_aud_pistas, /root/s4_aud_redacao.','Auditorias não iniciadas. Montagem não iniciada. Pasta de entrega ainda não criada.','Resolução do estudante: não iniciada.'])
(BASE/'plano-e-acompanhamento.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'simulado':'SIM-004','total':number,'anteriores':len(old),'reservas':[{k:t[k] for k in ['codigo','quantidade','ids','responsavel']} for t in plan['elaboradores']]},ensure_ascii=True))
