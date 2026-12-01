"""Conferência estrutural das próprias entregas, sem alterar plano ou emitir parecer."""
import importlib.util
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('gestao_sim005', BASE/'gerenciar.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
plan = json.loads((BASE/'plano.json').read_text(encoding='utf-8-sig'))
ids = []
for code in ['04','05','06']:
 delivery = json.loads((BASE/'entregas'/f'{code}.json').read_text(encoding='utf-8-sig'))
 for q in delivery['questoes']:
  record = next(r for r in plan['questoes'] if r['id']==q['id'])
  module.check_question(record,q)
  ids.append(q['id'])
assert len(ids)==15 and len(set(ids))==15
print('15 entregas próprias conferidas: IDs, versões, textos TXT/JSON, cinco alternativas, resolução, comentários e caminhos.')
