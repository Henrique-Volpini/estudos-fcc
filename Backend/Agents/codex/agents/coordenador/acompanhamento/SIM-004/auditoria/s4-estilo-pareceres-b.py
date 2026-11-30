"""Emite decisões editoriais individualmente examinadas pelo auditor /root/s4_aud_estilo."""
import hashlib
import json
from pathlib import Path
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
OWNER='/root/s4_aud_estilo'
SOURCE='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
URL='https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
def read(p): return Path(p).read_text(encoding='utf-8-sig').replace('\r\n','\n')
def load(p): return json.loads(read(p))
def save(p,d):
 Path(p).parent.mkdir(parents=True,exist_ok=True)
 Path(p).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
M=load(BASE/'parcial-b/manifesto.json')['questoes']
P={q['id']:q for q in load(BASE/'parcial-b/publico.json')}
FIRST={q['id']:q for q in load(BASE/'v01/primeiras-observacoes-estilo.json')}
ANALYSES={
'BAN-DS-04-0019':([43,57], 'A questão43 fornece um fragmento e solicita sua representação em cinco opções; a57 apresenta comando de valor com cinco respostas numéricas. Aqui, tabela e consulta constituem o material de entrada e o pedido é uma sequência de valores. O formato de output é homogêneo e o cenário não imita o XML/JSON da referência.', 'A PARTITION, a janela e a ordenação estão em bloco próprio, seguidos de comando curto; identificadores e vocabulário pertencem ao cenário de banco declarado. A extensão adicional serve para delimitar dados e consulta.', 'Cinco sequências com o mesmo número de componentes, separação e unidade; nenhuma observação de solução foi incorporada às opções.'),
'BAN-DS-04-0020':([57,43], 'O comando de resultado numérico da57 sustenta as alternativas de contagem; a43 sustenta a apresentação de fragmento técnico a ser interpretado. A autora usa duas consultas identificadas, não a pergunta sobre ICMP, e solicita os dois resultados na ordem.', 'A enumeração I/II identifica consultas inteiras, sem misturar proposições e respostas. O paralelismo entre os dois blocos torna a comparação legível.', 'Os cinco pares numéricos completam o mesmo comando com respectivamente; não há troca de unidade ou tipo de resposta entre opções.'),
'BAN-DS-04-0021':([43,57], 'A estrutura de dados/fragmento seguida de alternativas de resultado na43 e o comando de valor da57 sustentam a escolha de três leituras em sequência. A linha do tempo é autoral e não reproduz a matéria das referências.', 'Sessões T1/T2 e passos1 a7 são identificados uniformemente. As restrições sobre outras operações e consultas qualificam o cenário, em vez de funcionar como digressão.', 'Todas as opções são triplas de valores na mesma ordem solicitada. A conclusão editorial não atesta quais valores técnicos são corretos.'),
'BAN-DS-04-0022':([43,41], 'A referência43 apresenta código nas opções, mas seu comando não é idêntico ao desta questão. Por isso ampliei a comparação com a41, que situa PostgreSQL e exige selecionar um comando entre cinco instruções. O novo item aplica a forma de seleção de comando a restrições declaradas, com DDL autoral.', 'DDL, hipótese de tabela vazia e condição de consideração isolada estão separados do pedido de seleção. Nomes de tabela, campos e instruções são consistentes na construção textual.', 'As cinco alternativas são INSERTs com a mesma estrutura sintática aparente e três posições de valores; a apresentação permite comparar instruções, sem certificação de sua aceitação pelo SGBD.'),
'BAN-DS-04-0023':([57,43], 'A57 oferece comando direto de valor; a43 usa fragmento técnico integral antes do pedido. A nova questão apresenta bloco PL/SQL e solicita uma saída numérica, mantendo a construção de enunciado e cinco opções curtas.', 'Versão, tabela e ambiente de saída delimitam a leitura. O bloco conserva indentação e o comando final se refere explicitamente ao valor numérico exibido.', 'As opções são cinco números, sem comentários de implementação ou de gabarito; a apresentação não reproduz o enunciado de ICMP.'),
'BAN-DS-04-0024':([32], 'Na32, um mecanismo de TI é contextualizado e seguem cinco afirmações sobre sua operação. Aqui, duas ações sobre um relatório são descritas e o comando solicita suas denominações na ordem. O uso de vocabulário técnico e opções comparáveis é coerente com esse traço, sem exigir identidade de tema.', 'A hierarquia e a sequência primeiro/depois estão explícitas. As exclusões adicionais delimitam o tipo de transformação pedido e mantêm o registro objetivo.', 'Cinco pares de termos completam o mesmo comando; a variação está nas operações nomeadas, e não no formato da resposta.'),
'BAN-DS-05-0016':([43,42,32], 'A43 fornece um fragmento e opções de resultado; a42 demonstra seleção entre alternativas envolvendo TypeScript; a32 sustenta afirmações técnicas paralelas. A combinação é pertinente para comparar código TypeScript seguido de afirmações sobre compilação e execução, sem atribuir à42 um teste de execução que ela não contém.', 'O código é isolado, a hipótese de emissão/executar é declarada e os termos de tipagem e execução são usados de maneira estável. As explicações curtas nas opções permanecem ligadas ao comportamento descrito.', 'Todas as alternativas classificam a verificação e o resultado/efeito de execução. Há opções de categorias distintas porque o próprio comando delimita essas possibilidades, sem uma exigência inventada de tamanho igual.'),
'BAN-DS-05-0017':([43,57], 'A43 sustenta o padrão fragmento fornecido e representação de resultado; a57, o comando de resultado determinado. A sequência de eventos substitui valores numéricos por registros de abrir/fechar, preservando cinco saídas comparáveis.', 'Código e linha temporal de montagem, commits e desmontagem estão organizados em blocos separados. As condições de produção e conclusão dos efeitos delimitam a leitura do cenário.', 'As cinco opções utilizam as mesmas expressões de registro e setas para ordenar eventos; diferenças de número de componentes representam resultados alternativos do mesmo processo.'),
'BAN-DS-05-0018':([43,57], 'A apresentação de fragmento técnico na43 e o pedido de valor da57 sustentam o CSS seguido de escolha de coordenadas. O item faz a própria construção geométrica e não modifica dados da referência como se fosse uma cópia.', 'Há separação entre estilos, hipóteses de dimensões e definição do referencial de coordenadas. O vocabulário é próprio de CSS e o comando explica os dois tipos de número solicitados.', 'As cinco alternativas informam três topos e uma coordenada esquerda, com unidades coerentes e estrutura repetida que facilita a comparação.'),
'BAN-DS-05-0019':([57,32], 'A57 fundamenta comando de valor em alternativas curtas; a32, a contextualização técnica com condições delimitadas. Aqui o pedido é um par de IDs após eventos declarados no contrato, com dados inteiramente autorais.', 'Contrato, conjunto inicial e inserções aparecem em sequência; o comando remete ao cursor recebido, evitando uma mudança editorial de cenário.', 'Todas as opções são pares de IDs e completam a mesma frase. A avaliação se limita à apresentação, sem resolver a paginação como certificação técnica.'),
'BAN-DS-05-0020':([32], 'A32 parte de contexto de TI e segue com opções de comportamento do mecanismo. A nova questão faz o mesmo com uma requisição e cinco respostas HTTP acompanhadas do efeito sobre a alteração; cabeçalhos e condições foram construídos para este cenário.', 'A descrição da mudança entre duas leituras é temporalmente identificada; as condições de existência, autenticação e precondições mantêm o foco do comando.', 'As opções conservam código/nome da resposta e indicação de aplicar ou não o PUT. O paralelismo permite escolha de comportamento sem exigir um formato universal que a amostra não demonstraria.'),
'BAN-DS-06-0013':([32], 'A referência32 apresenta contexto de mecanismo e cinco afirmações técnicas. O item autoral delimita um modelo de domínio e pede classificação com cinco combinações de propriedades, aplicando o mesmo tipo de comando conceitual ao DDD.', 'Instâncias e atributos relevantes são fornecidos em bloco curto. O comando distingue igualdade de domínio e identidade, mantendo vocabulário consistente na redação.', 'Cinco alternativas com os mesmos três componentes e a mesma construção verbal; não há mistura com justificativas de gabarito.'),
'BAN-DS-06-0014':([32], 'A32 oferece contexto institucional de configuração e opções sobre a organização de um mecanismo. Aqui, o cenário de sessão e balanceador conduz à escolha de organização de armazenamento. A questão é mais longa que a referência, mas os requisitos desempenham função no comando e não há regra observada que imponha o mesmo comprimento.', 'Problema atual e requisitos futuros estão separados em parágrafos. As condições sobre identificador, instâncias e repositório são usadas de maneira uniforme.', 'As cinco alternativas propõem ações/organizações para a sessão no mesmo cenário. São comparáveis por comportamento arquitetural, sem necessidade de copiar a redação do exemplo.'),
'BAN-DS-06-0015':([32], 'O contexto técnico e a seleção de configuração na32 sustentam o cenário com serviços, canal e assinaturas. A construção autoral acrescenta cardinalidades e requisitos próprios para pedir uma configuração, sem reproduzir o Spring Cloud da referência.', 'Os nomes dos serviços, quantidade de instâncias e capacidades do intermediário estão identificados. A sequência de requisitos é objetiva e o comando final é direto.', 'As cinco opções são configurações de distribuição/entrega para o mesmo evento. A diferença entre alternativas permanece no arranjo proposto, não na forma da frase.'),
'BAN-DS-06-0016':([57], 'A57 é um exemplo concreto de cenário técnico com comando de valor e cinco alternativas numéricas. O item autoral aplica a forma a um orçamento de tempo e pede um máximo, com cinco quantidades; não presume que a referência comprove a técnica de cálculo.', 'Parcelas e condições temporais são explicitadas em dois parágrafos; o comando diferencia número total de tentativas e primeira tentativa para orientar a leitura.', 'As cinco quantidades são do mesmo tipo e completam o comando. A ordem não crescente dos números não é impedimento editorial fundamentado pela referência.'),
}
assert set(ANALYSES)==set(P)==set(FIRST)
refdefs={32:(8,'Contexto de configuração de Spring Cloud e cinco afirmações sobre suporte ou comportamento.'),41:(10,'Contexto PostgreSQL e seleção de comando entre cinco instruções.'),42:(10,'Seleção de declaração de tipo união em TypeScript entre cinco fragmentos.'),43:(10,'Fragmento XML fornecido, comando para representação JSON e cinco alternativas em código.'),57:(13,'Cenário ICMP e pedido de um valor com cinco alternativas numéricas curtas.')}
pdf=ROOT/'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.pdf'
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='1974702329e353e785bb139383712f3a19051a709869019072e4cccd64f730d8'
proof={'responsavel':OWNER,'simulado':'SIM-004','arquivoTexto':SOURCE,'pdf':str(pdf.relative_to(ROOT)).replace('\\','/'),'sha256PdfConferido':True,'referenciasLidas':{str(k):{'pagina':v[0],'caracteristica':v[1]} for k,v in refdefs.items()},'comparacoes':{}}
results=[]
for row in M:
 qid=row['id'];q=P[qid];folder=ROOT/row['pasta'];qt=read(ROOT/row['questao']);kt=read(ROOT/row['gabarito'])
 sha=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()
 assert sha==row['sha256Textos']
 assert f'ID: {qid}' in qt and 'Versão: v01' in qt
 body=qt.split('ENUNCIADO',1)[1].strip()
 expected=q['enunciado']+'\n\n'+'\n'.join(f'{k}) {v}' for k,v in q['alternativas'].items())
 assert body==expected
 refs,comparison,scenario,alternatives=ANALYSES[qid]
 references='\n'.join(f'- FCC, Tribunal Regional do Trabalho da 4ª Região, Analista Judiciário — Tecnologia da Informação, 2022, caderno A14 Tipo001, questão{r}, página{refdefs[r][0]}. {refdefs[r][1]} Origem: {SOURCE}; PDF: {URL}.' for r in refs)
 text=f'''Simulado: SIM-004
Questão: {qid}
Versão examinada: v01
Responsável: {OWNER}
Perfil: ESTILO_FCC
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum
Escopo: avaliação de conformidade editorial no perfil ESTILO_FCC; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {row['controle']} — identificação e versão atual.
- {row['questao']} — texto público v01, cotejado ao lote parcial.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/parcial-b/publico.json — primeira leitura sem resposta.
- {row['gabarito']} — somente seção REFERÊNCIAS REAIS DE ESTILO FCC, após registrar a primeira leitura.
- {SOURCE} — identificação do caderno e questões {', '.join(map(str,refs))} efetivamente lidas.
- Backend/Agents/conteudo/referencias-fcc/fontes.json — origem do material e hash do PDF correspondente, conferido.
- Regras gerais dos auditores, perfil ESTILO_FCC e modelo de parecer em Backend/Agents/codex/agents/.

PRIMEIRA LEITURA SEM GABARITO
{FIRST[qid]['observacao']}
Registro anterior à consulta às referências: auditoria/v01/primeiras-observacoes-estilo.json, entrada {qid}.

CRITÉRIOS EXAMINADOS
- Ordem de leitura: atendida; observação registrada antes da seção de referências do autor.
- Referências verificáveis e efetivamente lidas: atendido; exemplos identificados abaixo, com página, origem e características concretas. Material secundário identificado como tal.
- Tipo de comando e construção do enunciado: atendidos. {comparison}
- Cenário e vocabulário: atendidos. {scenario}
- Organização das alternativas: atendida. {alternatives}
- Formato de fragmentos, valores e proposições quando aplicável: atendido conforme a primeira leitura e a comparação individual; não se impõe um único formato para todos os assuntos.
- Coerência da aplicação e autoria editorial: atendidas; os dados, mecanismos e condições são próprios do novo item, sem simples substituição de nomes ou números do exemplo FCC consultado.
- Limites da amostra e da decisão: reconhecidos; não se infere frequência, dificuldade estatística nem formato universal da FCC. O item não é de inglês técnico; referência específica de idioma não se aplica.

ACHADOS
Nenhum achado impeditivo no escopo ESTILO_FCC.

REFERÊNCIAS DE ESTILO
{references}
Limites: cópia secundária da prova, com identidade do caderno e origem registradas; o hash confere a cópia local com o inventário, não certifica proveniência de download direto da FCC. A comparação é editorial e não comprova a resposta técnica da questão autoral.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma pendência impeditiva no perfil ESTILO_FCC. A fundamentação técnica permanece com o elaborador.

JUSTIFICATIVA DA DECISÃO
APROVADA em ESTILO_FCC porque a comparação individual sustenta a construção editorial do comando, cenário e cinco alternativas, sem reprodução do item de referência nem defeito impeditivo identificado. A decisão não se estende aos outros perfis e não certifica o gabarito.
'''
 target=folder/'parecer-estilo-fcc.txt';assert not target.exists()
 target.write_text(text,encoding='utf-8')
 results.append({'id':qid,'versao':'v01','resultado':'APROVADA','parecer':target.relative_to(ROOT).as_posix(),'pendencias':'nenhuma no perfil ESTILO_FCC','sha256Textos':sha})
 proof['comparacoes'][qid]={'referencias':refs,'comparacao':comparison,'cenarioVocabulário':scenario,'alternativas':alternatives,'resultado':'APROVADA'}
save(BASE/'v01/referencias-estilo-verificadas.json',proof)
save(BASE/'retornos-estilo.json',{'simulado':'SIM-004','responsavel':OWNER,'perfil':'ESTILO_FCC','questoes':results})
print(f'{len(results)} pareceres ESTILO_FCC e retornos individuais salvos; outras questões ainda não avaliadas.')
