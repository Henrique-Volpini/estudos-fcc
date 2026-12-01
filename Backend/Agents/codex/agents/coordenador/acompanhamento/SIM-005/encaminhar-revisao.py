from pathlib import Path
import importlib.util

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('gestao',BASE/'gerenciar.py')
manager=importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
plan=manager.load(BASE/'plano.json')
record=next(q for q in plan['questoes'] if q['id']=='BAN-DS-10-0009')
assert record['versao']=='v01'
assert record['auditorias']['PISTAS_DE_RESPOSTA']['resultado']=='REVISAR'
record['estado']='EM_REVISAO'
record['versaoEmElaboracao']='v02'
record['ajusteCoordenacao']={'versaoOrigem':'v01','responsavel':'/root/s5_elab_c','parecer':record['auditorias']['PISTAS_DE_RESPOSTA']['parecer'],'motivo':'Achado 01: associação resolvida no enunciado favorece a opção A.','estado':'ENCAMINHADO_AO_ELABORADOR'}
plan['historico'].append({'data':'2026-12-01','evento':'Parecer real de pistas de BAN-DS-10-0009 v01 encaminhado ao elaborador original /root/s5_elab_c. Solicitada v02 completa e resposta à revisão; todas as auditorias v01 e os textos anteriores serão preservados.','pedido':manager.relative(BASE/'pedido-revisao-voip.txt')})
manager.update_summary(plan)
print('BAN-DS-10-0009 v01 devolvida ao elaborador; v02 solicitada.')
