import json,shutil
from pathlib import Path
BASE=Path(__file__).resolve().parent
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
public=[q for p in sorted((BASE/'v01').glob('publico-*.json')) for q in load(p) if q['id'].split('-')[2] in ['01','02','03','16']]
obs={
'BAN-DS-01-0013':'Dois modelos comparados com atributo explícito, condições de disparo delimitadas e alternativas sobre dois efeitos em cada modelo. Comando de comportamento e opções com estrutura paralela.',
'BAN-DS-01-0014':'Descrição textual de uma interação UML e fragmento loop, com comando sobre sequência. Cinco sequências do mesmo vocabulário e notação, sem elemento gráfico indispensável à leitura editorial.',
'BAN-DS-01-0015':'Três conjuntos de dados enumerados I–III e pedido de classificação na ordem. Alternativas são trios dos mesmos rótulos técnicos, preservando correspondência e paralelismo.',
'BAN-DS-01-0016':'Duas atividades I/II descritas com suas operações, comando de caracterização e cinco pares. O texto limita execução/leitura e mantém a estrutura de classificação técnica.',
'BAN-DS-02-0010':'Cenário de organização e orientação de gestão, comando para escolha de arranjo. Cinco proposições institucionais relacionadas a papéis e processos; registro formal sem expressão de conversa com o estudante.',
'BAN-DS-02-0011':'Dois grupos de atividades I/II e comando de correspondência a grupos de fases. Opções possuem dois trios de letras com a mesma forma, sem alternância de grau de detalhe.',
'BAN-DS-02-0012':'Cenário financeiro de TI com custos e regra de rateio explícitos, pedindo custo unitário. Cinco valores monetários na mesma precisão e unidade; construção quantitativa objetiva.',
'BAN-DS-03-0022':'Código Python curto, versão identificada e comando direto de saída. Cinco sequências numéricas com mesmo número de componentes; formatação favorece leitura do fragmento.',
'BAN-DS-03-0023':'Programa Java completo, comando sobre saída e opções uniformes em número:booleano. Extensão funcional ao contrato das classes, sem restos de template editorial.',
'BAN-DS-03-0024':'Código C# com versão/ambiente e hipótese de conclusão normal dos recursos; comando de saída. As cinco opções são sequências do mesmo vocabulário, com tamanho uniforme.',
'BAN-DS-03-0025':'Programa C completo e curto, comando de saída e cinco pares numéricos com dois-pontos. O código preserva o literal com escape, que deve permanecer intacto na montagem.',
'BAN-DS-03-0026':'Código PHP completo com valores iniciais e chamada; comando sobre texto exibido. Opções são triplas de números no mesmo separador, mantendo o formato de resultado.',
'BAN-DS-03-0027':'Cenário BDD contextualizado, com partes do comportamento identificadas e pedido de formulação do Then. Cinco sentenças de requisito/implementação em estrutura de resposta comparável.',
'BAN-DS-03-0028':'Situação de revisão de sugestão de código, informações disponíveis e falta de validação explicitadas. Comando pede procedimento e cinco propostas comparáveis de evidência.',
'BAN-DS-16-0007':'Texto autoral em inglês seguido de comando em português sobre relação de contraste. Cinco alternativas em português com a mesma relação entre dois elementos; exigirá referência real FCC de compreensão em inglês.',
'BAN-DS-16-0008':'Texto autoral em inglês com ações e agentes, comando em português de correspondência na ordem e cinco pares de agentes. Exigirá comparação com questões FCC de leitura em inglês, não apenas TI.',
}
assert len(public)==16 and set(obs)=={q['id'] for q in public}
target=BASE/'v01/primeiras-observacoes-estilo.json';old=load(target);assert len(old)==34
backup=BASE/'v01/primeiras-observacoes-estilo-lotes-bc.json';assert not backup.exists();shutil.copy2(target,backup)
rows=old+[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'responsavel':'/root/s4_aud_estilo','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','observacao':obs[q['id']]} for q in public]
target.write_text(json.dumps(sorted(rows,key=lambda q:q['numero']),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('16 primeiras leituras A registradas antes de suas referencias; total50 preservado.')
