from pathlib import Path
import importlib.util

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('gestao', BASE/'gerenciar.py')
manager=importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
plan=manager.load(BASE/'plano.json')
plan['historico'][1]['evento']='Delegações reais concluídas: /root/s5_elab_a (16 questões), /root/s5_elab_b (15), /root/s5_elab_c (19); IDs, tópicos, fontes e instruções encaminhados. Auditorias ainda não iniciadas.'
updates={
 'BAN-DS-02-0013':'COBIT 2019: fatores de desenho e adaptação do sistema de governança ao contexto da organização',
 'BAN-DS-02-0014':'SLA e OLA: cliente interno e responsabilidades de equipes provedoras',
 'BAN-DS-03-0031':'C#/.NET: snapshot materializado por ToList e enumerações posteriores de consulta LINQ',
 'BAN-DS-06-0017':'Arquitetura hexagonal: múltiplos adaptadores concretos para uma mesma porta',
 'BAN-DS-06-0018':'Mensageria: consumidores concorrentes e ordem de conclusão das tarefas',
 'BAN-DS-09-0015':'OSPF: rotas intra-área de igual custo após mudança de enlace (ECMP)',
 'BAN-DS-11-0017':'RBAC: efeito da remoção de uma permissão do papel nas autorizações futuras',
 'BAN-DS-11-0020':'OpenID Connect: vínculo nonce entre resposta e sessão de autenticação',
}
changed={}
for qid, topic in updates.items():
 record=next(q for q in plan['questoes'] if q['id']==qid)
 if record['topicoAtribuido']==topic:
  continue
 record.setdefault('topicoOriginal',record['topicoAtribuido'])
 record['topicoAtribuido']=topic
 task=next(t for t in plan['elaboradores'] if qid in t['ids'])
 task['topicos'][task['ids'].index(qid)]=topic
 changed[qid]=topic
if changed:
 plan['historico'].append({'data':'2026-12-01','evento':'Refinamentos comunicados pelos elaboradores e aceitos pela coordenação para evitar objetivos já cobrados. Quantidades e distribuição inalteradas, total 50.','topicosRefinados':changed})
manager.update_summary(plan)
print('Refinamentos registrados, total 50; acompanhamento em UTF-8.')
