import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
public=json.loads((BASE/'parcial-b/publico.json').read_text(encoding='utf-8-sig'))
observations={
'BAN-DS-04-0019':'Tabela curta e SQL completos, seguidos de pedido de sequência numérica; opções homogêneas de cinco valores. A densidade do bloco é funcional ao comando e permite comparação editorial com questões de consulta e resultado.',
'BAN-DS-04-0020':'Duas consultas identificadas I e II, dados explicitados e comando de correspondência na ordem. Todas as alternativas fornecem dois números; apresentação de comparação delimitada.',
'BAN-DS-04-0021':'Linha do tempo com sessões e passos numerados, hipóteses delimitadas e pedido de três valores respectivamente. Alternativas com estrutura idêntica; leitura editorial sem necessidade de certificar o isolamento.',
'BAN-DS-04-0022':'DDL seguido de comando direto de seleção de instrução. Cinco comandos INSERT comparáveis e completos; condições de consideração isolada evitam confusão de leitura.',
'BAN-DS-04-0023':'Cenário de banco e bloco PL/SQL integral, comando direto sobre valor exibido e cinco alternativas numéricas. Formatação e nomes mantêm o foco no código.',
'BAN-DS-04-0024':'Cenário de relatório com duas transformações sequenciais, comando de identificação de operações na ordem e cinco pares terminológicos. Enunciado técnico em registro objetivo.',
'BAN-DS-05-0016':'Código TypeScript delimitado e alternativas que descrevem compilação e execução com justificativas curtas. Condições adicionais fazem parte da delimitação do comportamento avaliado; não identifico formato editorial estranho pela primeira leitura.',
'BAN-DS-05-0017':'Código React acompanhado de sequência temporal de commits e desmontagem, com pedido de ordem de eventos. Opções são sequências do mesmo vocabulário; extensão justificada pelo cenário.',
'BAN-DS-05-0018':'Regras CSS completas e hipóteses geométricas explícitas, pedindo posições. Cinco opções seguem formato coordenadas/topos; separação de código e condições favorece leitura.',
'BAN-DS-05-0019':'Contrato de paginação e inserções descritos em cenário fechado; comando pede dois IDs. Todas as opções são pares de IDs, sem comentário de resolução no texto público.',
'BAN-DS-05-0020':'Troca de versões de recurso com cabeçalhos e condições do pedido, seguida de escolha de resposta HTTP. Cinco alternativas padronizadas por código, nome e efeito no PUT.',
'BAN-DS-06-0013':'Objeto de valor e entidade contextualizados com pequenas instâncias, comando sobre classificação em três componentes. Opções mantêm a mesma estrutura lógica e o mesmo registro técnico.',
'BAN-DS-06-0014':'Situação institucional de sessão distribuída com requisitos operacionais e comando para escolher organização. Alternativas são ações de arquitetura comparáveis; cenário mais longo exige referência que também aceite contextualização técnica.',
'BAN-DS-06-0015':'Cenário com três serviços e multiplicidade de consumidores, capacidade do intermediário explicitada e cinco configurações propostas. Relação de componentes e comando são compreensíveis; verificar depois comparação com exemplos FCC de configuração.',
'BAN-DS-06-0016':'Orçamento de tempo com parcelas declaradas e comando de máximo de tentativas. Cinco quantidades; ordem não crescente das alternativas não configura por si defeito editorial nem regra FCC violada.',
}
assert set(observations)=={q['id'] for q in public}
rows=[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'responsavel':'/root/s4_aud_estilo','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','observacao':observations[q['id']]} for q in public]
target=BASE/'v01/primeiras-observacoes-estilo.json'
target.parent.mkdir(exist_ok=True)
assert not target.exists()
target.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(f'{len(rows)} primeiras observações registradas antes das referências e gabaritos.')
