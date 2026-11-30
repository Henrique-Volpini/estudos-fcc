import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
OBS={
'BAN-DS-04-0018':'Relação, chave e dependências precedem um objetivo único de decomposição; as cinco opções usam a mesma notação de esquemas. A primeira leitura pública não identifica incompatibilidade editorial de comando, cenário ou alternativas.',
'BAN-DS-05-0011':'Formulário HTML completo e condições de submissão antecedem comando autônomo que pede a lista completa; cinco listas de pares nome/valor respondem à mesma tarefa, sem comentários de resolução no enunciado.',
'BAN-DS-11-0012':'Três exposições de produção e a preparação de configuração repetível delimitam o cenário; as cinco alternativas são conjuntos paralelos de medidas sobre exemplos, credenciais e erros, com grau de detalhe comparável.',
'BAN-DS-12-0006':'Cenário novo de incompatibilidade de esquema e falha persistente, com condições de ordem e recursos disponíveis; o comando pede política e as cinco opções são sequências de providências operacionais. O objetivo é distinguível do cenário anterior de duplicação de cobrança.',
}
if __name__=='__main__':
 p=BASE/'auditoria/v02/publico-revisadas.json'
 public=json.loads(p.read_text(encoding='utf-8-sig'))
 assert {q['id'] for q in public}==set(OBS)
 target=BASE/'auditoria/v02/primeiras-observacoes-estilo.json'
 assert not target.exists()
 target.write_text(json.dumps({'simulado':'SIM-003','responsavel':'/root/aud_estilo','perfil':'ESTILO_FCC','fase':'Primeira leitura pública v02 registrada antes das novas referências ou comentários','questoes':[{'id':q['id'],'numero':q['numero'],'versao':'v02','observacao':OBS[q['id']]} for q in public]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('Quatro primeiras observações v02 salvas sem gabarito.')
