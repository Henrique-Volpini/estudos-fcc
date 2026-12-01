import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
QUOTAS=[4,3,7,6,5,4,3,2,3,2,4,2,1,1,1,2]
TOPICS=[['Scrum: refinamento do Product Backlog e planejamento da Sprint', 'UML 2.5: relações include e extend entre casos de uso', 'Requisitos não funcionais: critérios mensuráveis de desempenho', 'XP: programação em pares e propriedade coletiva do código'], ['COBIT 2019: distinção entre governança e gestão e domínio EDM', 'SLAs e OLAs: compromissos internos para suportar o nível contratado', 'Melhoria contínua: ciclo PDCA e indicadores de resultado em serviço de TI'], ['Python 3: geradores, consumo e avaliação sob demanda', 'Java: imutabilidade de String e referências', 'C#/.NET: execução adiada de LINQ e materialização com ToList', 'C: aritmética de ponteiros e diferença dentro do mesmo array', 'PHP 8: igualdade, identidade e comparações entre tipos', 'SOLID: substituição de Liskov e contratos comportamentais', 'GitFlow: hotfix e integração entre ramos de manutenção e desenvolvimento'], ['PostgreSQL 15: NOT IN, NULL e NOT EXISTS correlacionado', 'PostgreSQL 15: LAG em partição e ordenação explícitas', 'PostgreSQL 15: UNIQUE NULLS NOT DISTINCT e duplicação de nulos', 'PL/pgSQL: SELECT INTO sem STRICT e variável FOUND', 'Oracle 19c PL/SQL: modos IN e IN OUT de parâmetros', 'Modelagem dimensional: aditividade de medidas e saldo ao longo do tempo'], ['JavaScript: escopo léxico de let e closures em laços', 'CSS3: posicionamento de itens em Grid com linhas explícitas', 'OpenAPI 3.0.3: propriedade obrigatória e valor nullable em schema de objeto', 'WCAG 2.2: tamanho mínimo de alvo e exceções do critério 2.5.8', 'Vue.js 3: propriedades computadas e dependências reativas'], ['Arquitetura hexagonal: substituição de adaptador sem dependência da infraestrutura no domínio', 'Mensageria: fila de trabalho e distribuição de mensagens entre consumidores', 'Resiliência: estados fechado, aberto e semiaberto de circuit breaker', 'DDD: linguagem ubíqua no contexto delimitado'], ['DevSecOps: verificação de proveniência e assinatura de artefatos no pipeline', 'Docker: volumes e persistência independente do ciclo de vida do container', 'Observabilidade: contexto de trace e correlação de chamadas distribuídas'], ['Sincronização: seção crítica e exclusão mútua com semáforo binário', 'Active Directory: unidades organizacionais e vinculação de políticas de grupo'], ['IPv6: compressão textual válida e omissão de grupos de zeros', 'Redes Ethernet: aprendizagem de endereços MAC e encaminhamento em switch', 'OSPF: escolha de caminho pelo custo acumulado de enlaces'], ['SIP e RTP: sinalização de sessão e transporte da mídia em VoIP', 'Web Proxy: encaminhamento direto e proxy reverso em serviço corporativo'], ['RBAC: atribuição de permissões a papéis e de usuários a papéis', 'Assinaturas digitais: autenticação da origem e detecção de alteração', 'Defesa em profundidade: controles preventivos e detectivos complementares', 'OpenID Connect: função do ID Token em relação ao access token'], ['Nuvem: dimensionamento vertical e horizontal em cenário explícito', 'Serviços gerenciados: responsabilidades de operação do provedor e do cliente'], ['Git: git fetch e atualização de referências de acompanhamento remoto'], ['Testes: cobertura de decisões e de instruções em pseudocódigo definido'], ['Governança de dados: responsabilidades de data owner e data steward em política explícita'], ['Inglês técnico: finalidade expressa por so that em texto autoral sobre implantação', 'Inglês técnico: recomendação e obrigação expressas por verbos modais em texto autoral']]
assert sum(QUOTAS)==50 and [len(t) for t in TOPICS]==QUOTAS
assert not (BASE/'plano.json').exists()
assert not any((ROOT/f'Backend/simulados/{category}/SIM-005').exists() for category in ['simulados pendentes','simulados resolvidos'])
previous=json.loads((BASE.parent/'SIM-004/plano.json').read_text(encoding='utf-8-sig'))
profiles=sorted((ROOT/'Backend/Agents/codex/agents/elaboradores').glob('*.txt'))
assert len(profiles)==16
plan={'simulado':'SIM-005','titulo':'Banestes - Desenvolvimento de Sistemas - Simulado 05','data':'2026-12-01','meta':50,'tipo':'conhecimentos_especificos','objetivo':'Novo treino autoral, com rodízio de objetivos em relação aos 200 itens de SIM-001, SIM-002, SIM-003 e SIM-004.','distribuicao':'Quotas iniciais de treino preservadas; não representam incidência oficial da FCC.','estado':'PLANEJADO','elaboradores':[],'questoes':[],'historico':[{'data':'2026-12-01','evento':'Plano e 50 reservas registrados antes das delegações; autoria em três lotes; auditoria por três responsáveis distintos dos autores.'}],'montagem':{'estado':'NAO_INICIADA'},'resolucaoUsuario':{'estado':'NAO_INICIADA','respondidas':0}}
number=0
for code,(profile,quantity,topics) in enumerate(zip(profiles,QUOTAS,TOPICS),1):
 cc=f'{code:02d}'
 owner='/root/s5_elab_'+('a' if code in [1,2,3,16] else 'b' if code in [4,5,6] else 'c')
 used=[int(p.name[-4:]) for p in (ROOT/'Backend/questoes').glob(f'*/*/BAN-DS-{cc}-*')]
 first=max(used,default=0)+1
 ids=[f'BAN-DS-{cc}-{i:04d}' for i in range(first,first+quantity)]
 materia=previous['elaboradores'][code-1]['materia']
 plan['elaboradores'].append({'codigo':cc,'materia':materia,'quantidade':quantity,'perfil':profile.relative_to(ROOT).as_posix(),'responsavel':owner,'dificuldade':'média com algumas difíceis, estimada; dados suficientes e distratores plausíveis','estado':'PLANEJADA','ids':ids,'topicos':topics})
 for qid,topic in zip(ids,topics):
  number+=1
  folder=f'Backend/questoes/questoes pendentes/{profile.stem}/{qid}'
  plan['questoes'].append({'id':qid,'numero':number,'codigo':cc,'materia':materia,'topicoAtribuido':topic,'responsavel':owner,'versao':None,'pasta':folder,'controle':folder+'/controle.txt','estado':'PLANEJADA','auditorias':{p:{'responsavel':'/root/s5_aud_'+s,'resultado':'NAO_INICIADA','parecer':None} for p,s in [('ESTILO_FCC','estilo'),('PISTAS_DE_RESPOSTA','pistas'),('REDACAO_E_CONFORMIDADE','redacao')]}})
old=[]
preserved=[]
for p in sorted((ROOT/'Backend/simulados').glob('*/*/*')):
 if p.is_file():
  preserved.append({'caminho':p.relative_to(ROOT).as_posix(),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
  if p.name=='simulado.json':
   data=json.loads(p.read_text(encoding='utf-8-sig'))
   old.extend({'simulado':data['id'],**{k:q[k] for k in ['id','materia','topico','enunciado','alternativas']}} for q in data['questoes'])
assert len(old)==200
(BASE/'entregas').mkdir(exist_ok=True)
for name,data in [('plano.json',plan),('questoes-anteriores.json',old),('preservacao-anteriores.json',preserved)]:
 (BASE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['PLANO E ACOMPANHAMENTO - SIM-005','Data: 2026-12-01','Meta: 50 questões específicas.','Estado: PLANEJADO','Quotas de treino; não representam distribuição oficial da FCC.','Detalhes de cada ID, tópico, perfil, responsável e auditorias: plano.json.','Inéditas em relação aos objetivos dos simulados anteriores; refinamento dos tópicos deve respeitar o escopo e ser informado.']
for t in plan['elaboradores']:
 lines.append(f"{t['codigo']} | {t['materia']} | {t['quantidade']} | {t['responsavel']} | {', '.join(t['ids'])}")
lines.extend(['Total: 50. Elaboradas: 0. Aprovadas: 0.','Auditores previstos: /root/s5_aud_estilo, /root/s5_aud_pistas, /root/s5_aud_redacao.','Auditorias não iniciadas. Montagem não iniciada. Pasta de entrega ainda não criada.','Resolução do estudante: não iniciada.'])
(BASE/'plano-e-acompanhamento.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'simulado':'SIM-005','total':number,'anteriores':len(old),'reservas':[{k:t[k] for k in ['codigo','quantidade','ids','responsavel']} for t in plan['elaboradores']]},ensure_ascii=True))
