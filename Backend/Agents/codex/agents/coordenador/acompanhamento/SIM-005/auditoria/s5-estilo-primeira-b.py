from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
OBS={
'BAN-DS-04-0025':'Duas consultas completas sobre tabelas com dados enumerados; comando pede dois conjuntos ordenados de IDs, com opções de pares homogêneos. Código legível e sem comentários explicativos de solução.',
'BAN-DS-04-0026':'Tabela de dados, consulta com função de janela e ordenação final; comando de sequência resultante. Cinco sequências numéricas comparáveis; informações suficientes para identificar a tarefa sem julgamento técnico.',
'BAN-DS-04-0027':'DDL e estado inicial, com cinco instruções de inserção. Comando de identificação da inserção aceita; avaliação independente das opções está expressa, evitando leitura cumulativa.',
'BAN-DS-04-0028':'Bloco PL/pgSQL completo em contexto de versão e dados declarados; comando pede o par de valores em ponto nomeado do fluxo. Opções são pares e uma hipótese de exceção, relacionada ao comando.',
'BAN-DS-04-0029':'Bloco PL/SQL com procedimento e duas chamadas; comando solicita valores finais de duas variáveis. Cinco pares homogêneos. A habilitação de saída e ausência de erros são premissas editoriais delimitadoras.',
'BAN-DS-04-0030':'Cenário dimensional com grão definido, tabela de contas e datas e objetivo de total em data específica; alternativas associam número e interpretação, em paralelo. Não são proposições abstratas sem contexto.',
'BAN-DS-05-0021':'Código JavaScript curto com laço e funções, versão explícita; comando de dois valores. Alternativas curtas e homogêneas; não há exigência editorial de contexto bancário adicional.',
'BAN-DS-05-0022':'Regras CSS completas com orientação de escrita e condições de grade; comando de dimensões da área, em par numérico. As cinco opções usam a mesma unidade definida no comando.',
'BAN-DS-05-0023':'Schema Object indentado, versão OpenAPI declarada e comando interrogativo de validade do corpo. Cinco objetos JSON são respostas do mesmo tipo, sem mistura de comandos e explicações.',
'BAN-DS-05-0024':'Três casos I–III com condições e exceções explicitadas; comando APENAS destacado e alternativas de combinações. Formato requer comparação com referência FCC de proposições, além dos itens de código.',
'BAN-DS-05-0025':'Código Vue com duas primitivas importadas e premissas sobre efeitos/dependências; comando reúne valores e comportamento da última leitura. Alternativas apresentam o mesmo triplo seguido de explicação.',
'BAN-DS-06-0017':'Cenário de porta e adaptadores, mudança delimitada e pergunta de duas quantidades. A descrição extensa separa contrato de implementação; opções são pares numéricos comparáveis.',
'BAN-DS-06-0018':'Duas tarefas e consumidores, instantes/durações explícitos, comando de comportamento no cenário. Cinco afirmações causais respondem ao mesmo fluxo; sem necessidade de formato de proposições.',
'BAN-DS-06-0019':'Política de estados descrita e sequência de eventos; comando pede três estados em instantes determinados. Cinco triplos homogêneos, vocabulário constante; tamanho do cenário tem função delimitadora.',
'BAN-DS-06-0020':'Cenário de termos de negócio e código divergente; comando pede ação da equipe segundo DDD. Alternativas de intervenção no vocabulário e artefatos, completas e em paralelo.',
}
m=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
records={q['id']:q for q in m['questoes']}
target=BASE/'primeira-estilo-v01-lote-b.json'
assert not target.exists()
target.write_text(json.dumps({'simulado':'SIM-005','responsavel':'/root/s5_aud_estilo','perfil':'ESTILO_FCC','fase':'primeira leitura dos textos públicos, antes das referências e comentários do elaborador B','data':'2026-12-01','questoes':[{'id':qid,'versao':records[qid]['versao'],'observacao':obs} for qid,obs in OBS.items()]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('15 observações independentes do lote B registradas.')
