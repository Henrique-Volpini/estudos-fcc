import json
from pathlib import Path
BASE=Path(__file__).resolve().parent
result={'id':'BAN-DS-10-0009','versao':'v02','responsavel':'/root/s5_aud_redacao','perfil':'REDACAO_E_CONFORMIDADE','fase':'Primeira leitura exclusiva do trecho ENUNCIADO e alternativas, antes do gabarito, controle e resposta à revisão.','observacao':'A captura, os protocolos, as mensagens e o fluxo de voz estão identificados. O comando pede descrição de funções e todas as alternativas apresentam associações de SIP/RTP em frases completas. A v02 não define previamente a associação entre cada protocolo e sua função. Não há comando negativo, frase truncada, instrução interna ou defeito impeditivo de redação na leitura pública.'}
destination=BASE/'primeira-redacao-v02.json'
assert not destination.exists()
destination.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Primeira leitura independente v02 registrada.')
