import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
public_path=BASE/'v02/publico-revisadas.json'
public=json.loads(public_path.read_text(encoding='utf-8-sig'))
notes={
'BAN-DS-01-0013':'Na releitura, as cinco opções continuam combinações paralelas de estado da atividade e fluxo de aviso. As propriedades true/false precisam ser interpretadas; não surgiu marca de correção, destaque singular ou concordância seletiva.',
'BAN-DS-01-0014':'Reexaminadas as cinco sequências: quantidade e posição das mensagens compõem os distratores do fragmento UML. A notação e o tamanho das sequências não oferecem vantagem editorial isolada a uma opção.',
'BAN-DS-01-0015':'As três descrições e as cinco permutações foram relidas. Os rótulos de categorias não aparecem como explicação resolvida no cenário, e todas as alternativas mantêm a mesma forma.',
'BAN-DS-01-0016':'As opções continuam pares de tipos de atividades de software. Presença ou ausência de execução são dados legítimos de classificação; não há discrepância gramatical que selecione uma alternativa.',
'BAN-DS-02-0010':'Relidas as cinco propostas de governança de riscos. Todas completam o comando em que; seus qualificadores são afirmações de conteúdo a avaliar e não defeitos de linguagem. A proposta de direção e recursos não se destaca pelo comprimento perante as demais.',
'BAN-DS-02-0011':'Reexaminados os grupos de fases: todos usam dois trios de letras e o comando respectivamente. Não há rótulo, marca ou construção que indique qual correspondência deve prevalecer.',
'BAN-DS-03-0022':'Na nova leitura do programa e das cinco triplas numéricas, não há comentário de solução ou identificador que indique uma opção. Todas as saídas concorrentes têm a mesma construção.',
'BAN-DS-03-0023':'Reexaminadas as alternativas de tamanho e booleano do conjunto. Sua notação é uniforme e não depende de concordância do enunciado; nenhuma alternativa contém explicação editorial privilegiada.',
'BAN-DS-03-0024':'Relidas as cinco strings de saída e o programa de recursos. As letras do código são dados de execução, não códigos de correção; as cinco opções continuam relacionadas ao mesmo comando.',
'BAN-DS-03-0025':'Reexaminado o literal com terminador nulo e os cinco pares numéricos. Não aparece cálculo resolvido ou marca que permita escolher apenas pela redação das opções.',
'BAN-DS-03-0026':'A releitura das passagens de parâmetros e das cinco triplas não apresenta detalhe de formatação ou gênero/número que favoreça uma saída. A seleção requer interpretar o código.',
'BAN-DS-03-0027':'Relidos os cinco passos Then: resultados observáveis e verificações internas são o contraste temático solicitado, sem encaixe gramatical seletivo nem opção assinalada como recomendada.',
'BAN-DS-03-0028':'As cinco propostas continuam verificações acompanhadas da evidência alegada. Reexaminar independência e aderência à versão é o conteúdo do item; não foi identificada vantagem acidental por formato, extensão ou repetição.',
}
assert len(public)==len(notes)==13 and {q['id'] for q in public}==set(notes)
target=BASE/'v02/primeiras-observacoes-pistas.json'
assert not target.exists()
data={'simulado':'SIM-004','responsavel':'/root/s4_aud_pistas','perfil':'PISTAS_DE_RESPOSTA','fase':'PRIMEIRA_LEITURA_V02_ANTES_DOS_NOVOS_GABARITOS','data':'2026-11-30','arquivoPublico':public_path.as_posix(),'gabaritosV02ConsultadosNestaFase':False,'limite':'O auditor conhece as letras e pareceres de v01; esta é releitura do texto público antes de consultar os gabaritos v02, sem alegar desconhecimento das versões anteriores.','questoes':[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'observacao':notes[q['id']],'pistaImpeditivaIdentificada':False,'alternativaFavorecida':None} for q in public]}
target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('13 primeiras observacoes v02 registradas antes dos novos gabaritos.')
