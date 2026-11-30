import json
from pathlib import Path
BASE=Path(__file__).resolve().parent
public=json.loads((BASE/'v02/publico-revisadas.json').read_text(encoding='utf-8-sig'))
notes={
'BAN-DS-04-0018':'As cinco opções apresentam decomposições de duas relações no mesmo padrão. Identificadores e dependências são insumos do objetivo, sem metadados ou explicações corretivas nas opções. Não se observa vantagem de concordância, precisão ou formatação de uma alternativa. A presença de chave e vínculo é conteúdo legítimo a analisar, sem ter sido resolvido no enunciado.',
'BAN-DS-05-0011':'O comando agora pede a alternativa com o conteúdo completo da lista, construção que aceita um ou vários pares. As opções com um par e as com vários pares encaixam gramaticalmente. Nenhuma fica favorecida só pela cardinalidade. As diferenças readonly, disabled e ausência de name são dados técnicos do formulário; não há comentário corretivo nem destaque editorial.',
'BAN-DS-11-0012':'As cinco alternativas agora propõem ações de configuração sobre exemplos, conta e erros, com extensão e construção paralelas. A/B diferem no uso de credenciais; C/D alteram medidas específicas; E diferencia o público dos detalhes. Não há mais quatro distratores dizendo manter as exposições. Essas diferenças exigem interpretar a medida de segurança e não fornecem chave de escolha por gramática, polaridade ou simples comprimento. Nenhuma opção identificada como favorecida pela forma.',
'BAN-DS-12-0006':'As cinco opções apresentam políticas para falhas persistentes de fila, todas no mesmo modo verbal e com parâmetros/ações concretos. B tem sequência de análise e reprocessamento, mas A/C/D também tratam retenção, alerta ou DLQ em construções comparáveis. A relação entre causa do erro, isolamento e reenvio é o raciocínio solicitado. Não há sigla exclusiva, rótulo de correção ou comentário que forneça uma resposta. Nenhuma vantagem editorial identificada.'
}
rows=[{'id':q['id'],'versao':'v02','numero':q['numero'],'observacao':notes[q['id']],'alternativaFavorecidaPelaForma':None,'gabaritoConsultadoNestaFase':False} for q in public]
assert len(rows)==4
out={'simulado':'SIM-003','responsavel':'/root/aud_pistas','perfil':'PISTAS_DE_RESPOSTA','fase':'PRIMEIRA_LEITURA_SEM_GABARITO_V02','data':'2026-11-30','fontePublica':(BASE/'v02/publico-revisadas.json').as_posix(),'questoes':rows}
target=BASE/'v02/primeiras-observacoes-pistas.json'
assert not target.exists()
target.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Quatro primeiras observacoes v02 registradas antes dos novos gabaritos.')
