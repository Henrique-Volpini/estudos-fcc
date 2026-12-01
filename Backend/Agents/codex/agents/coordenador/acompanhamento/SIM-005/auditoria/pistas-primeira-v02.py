from pathlib import Path
from datetime import datetime, timezone, timedelta
import json
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
item=next(q for q in manifest['questoes'] if q['id']=='BAN-DS-10-0009')
assert item['versao']=='v02'
text=(ROOT/item['questao']).read_text(encoding='utf-8-sig').replace('\r\n','\n')
body=re.split(r'^ENUNCIADO\s*$',text,flags=re.M)[1].strip()
data={
 'simulado':'SIM-005',
 'responsavel':'/root/s5_aud_pistas',
 'fase':'PRIMEIRA_LEITURA_SEM_GABARITO',
 'registradoEm':datetime.now(timezone(timedelta(hours=-3))).isoformat(),
 'questoes':[{
  'id':item['id'],
  'versao':'v02',
  'sha256Textos':item['sha256Textos'],
  'corpoPublico':body,
  'observacao':'O cenário informa que foram observados SIP, RTP, INVITE/BYE e amostras de voz, sem atribuir a cada protocolo sua função. As cinco opções propõem associações em formato paralelo. A opção A já não reproduz uma associação dada no enunciado: sua escolha exige a distinção entre sinalização e mídia. Não identifiquei comentário resolvido, repetição exclusiva reveladora, concordância seletiva, detalhe editorial singular, distrator descartável por linguagem, marca de correção ou negativa que favoreça alguma letra.',
  'alternativaFavorecida':None,
 }]
}
destination=BASE/'primeira-pistas-v02.json'
assert not destination.exists()
destination.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Primeira leitura de BAN-DS-10-0009 v02 registrada antes da consulta ao gabarito ou à resposta do autor.')
