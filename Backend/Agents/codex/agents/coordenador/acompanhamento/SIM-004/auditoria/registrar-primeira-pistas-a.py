import json
from pathlib import Path
import shutil

BASE=Path(__file__).resolve().parent
folder=BASE/'v01'
existing=folder/'primeiras-observacoes-pistas.json'
old=json.loads(existing.read_text(encoding='utf-8-sig'))
assert len(old['questoes'])==34
public=[]
for p in sorted(folder.glob('publico-*.json')):
 public.extend(q for q in json.loads(p.read_text(encoding='utf-8-sig')) if q['id'].split('-')[2] in ['01','02','03','16'])
notes={
'BAN-DS-01-0013':'Cinco combinações de estado da conferência e início do aviso, com construções paralelas. true/false são propriedades do modelo a interpretar, não rótulos de correção nem concordância seletiva.',
'BAN-DS-01-0014':'Cinco sequências de mensagens na mesma notação. A repetição de consultar é objeto do fragmento de interação; nenhuma sequência recebe destaque editorial ou comentário de solução.',
'BAN-DS-01-0015':'Cinco permutações de três categorias de dados, com igual forma e quantidade de termos. A classificação depende das descrições dos conjuntos, sem rótulos de categoria no texto público.',
'BAN-DS-01-0016':'Cinco pares de tipos de trabalho de software no mesmo formato. A menção a execução ou sua ausência delimita a competência estático/dinâmico, sem marca de opção favorecida.',
'BAN-DS-02-0010':'As opções apresentam diferentes arranjos de responsabilidades e condução de riscos, todos em frases completas que se encaixam no comando. A alternativa com várias ações de direção é comparável em comprimento à proposta de certificação; diferenças de conteúdo não são falhas de linguagem.',
'BAN-DS-02-0011':'Cinco pares de grupos de letras, com a mesma quantidade de fases. O comando respectivamente e a enumeração dos trabalhos são dados de correspondência, sem destaque de um par.',
'BAN-DS-02-0012':'Cinco valores monetários com quatro casas decimais e rótulos uniformes. A regra de rateio faz parte do cálculo solicitado; não há demonstração resolvida ou opção com formato singular.',
'BAN-DS-03-0022':'Cinco triplas de saída numérica no mesmo formato. Os identificadores e valores do código integram o programa a analisar e não nomeiam uma alternativa como correta.',
'BAN-DS-03-0023':'Cinco pares de tamanho e booleano com separador idêntico. As opções combinam valores concorrentes sem comentário explicativo ou privilégio gramatical.',
'BAN-DS-03-0024':'Cinco strings de saída de quatro caracteres. As letras A/B/X são nomes e saídas dos recursos do programa, não marcas de alternativas; todas as opções se relacionam à ordem de execução.',
'BAN-DS-03-0025':'Cinco pares numéricos com dois pontos, sem extensão ou unidade discrepantes. O terminador nulo pertence ao literal analisado e não é uma indicação editorial de resposta.',
'BAN-DS-03-0026':'Cinco triplas numéricas no mesmo formato. Os nomes dos parâmetros, referência e soma integram o problema; nenhuma opção tem tratamento singular.',
'BAN-DS-03-0027':'Cinco passos Then, todos referentes ao mesmo pedido e com assertivas de resultado ou implementação. O foco em resultado de negócio delimita o que deve ser distinguido de detalhes internos; a linguagem ao cliente tem função temática, sem concordância seletiva.',
'BAN-DS-03-0028':'Cinco propostas de verificação, todas formuladas em infinitivo e com evidência alegada. As diferenças entre confirmação independente, resultados derivados do próprio trecho e outra versão da biblioteca são o conteúdo avaliado; nenhuma opção é rotulada como recomendada.',
'BAN-DS-16-0007':'As cinco alternativas em português comparam dois fatos do texto inglês. O vocábulo Although é o objeto da compreensão e as repetições de fatos não apontam uma alternativa pela forma.',
'BAN-DS-16-0008':'Cinco pares de agentes no mesmo formato e na mesma ordem solicitada. O candidato precisa compreender quem age nas construções passivas do texto; não há concordância que elimine opções por sua redação.',
}
assert len(public)==len(notes)==16 and {q['id'] for q in public}==set(notes)
data={'simulado':'SIM-004','responsavel':'/root/s4_aud_pistas','perfil':'PISTAS_DE_RESPOSTA','fase':'PRIMEIRA_LEITURA_SEM_GABARITO_LOTE_A','data':'2026-11-30','gabaritosDesteLoteConsultadosNestaFase':False,'limite':'As letras dos34itens B/C já tinham sido consultadas; nenhum gabarito dos16itens A foi acessado antes destas observações.','questoes':[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'observacao':notes[q['id']],'pistaImpeditivaIdentificada':False,'alternativaFavorecida':None} for q in public]}
shutil.copy2(existing,folder/'primeiras-observacoes-pistas-parcial-bc.json')
(folder/'primeiras-observacoes-pistas-lote-a.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
old['questoes']=sorted(old['questoes']+data['questoes'],key=lambda q:q['numero'])
old['arquivoPublico']='auditoria/parcial-bc/publico.json e auditoria/v01/publico-*.json, conforme etapas preservadas.'
old['etapasPreservadas']=['primeiras-observacoes-pistas-parcial-bc.json','primeiras-observacoes-pistas-lote-a.json']
old['observacaoCronologica']='Primeira leitura dos34B/C antes de suas letras; depois primeira leitura dos16A antes de suas letras. Os registros separados preservam essa ordem.'
assert len(old['questoes'])==50
existing.write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('16 primeiras observacoes A registradas, total50, antes de suas letras.')
