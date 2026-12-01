"""Produção autoral de /root/s5_elab_b; não emite aprovação de auditoria."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[6]
OWNER = '/root/s5_elab_b'
PLAN = json.loads((BASE/'plano.json').read_text(encoding='utf-8-sig'))
LETTERS = 'ABCDE'
ITEMS = []
FCC = 'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL = 'https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
CONTENT = 'Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'
SCOPES = {
 '04': ['uso de subconsultas, Common Table Expressions (CTEs) e funções analíticas (window functions);', 'uso de subconsultas, Common Table Expressions (CTEs) e funções analíticas (window functions);', 'PostgreSQL versões 14 e 15;', 'SQL, PL/SQL e PL/pgSQL;', 'SQL, PL/SQL e PL/pgSQL;', 'conceitos de modelagem dimensional (fatos, dimensões, métricas, esquemas estrela e floco de neve);'],
 '05': ['HTML5, CSS3, Bootstrap 5, JavaScript, TypeScript, Python e .NET;', 'HTML5, CSS3, Bootstrap 5, JavaScript, TypeScript, Python e .NET;', 'contratos de API (OpenAPI/Swagger);', 'usabilidade, experiência do usuário (UX) e acessibilidade digital conforme WCAG versões 2.1/2.2 e ABNT NBR 17225:2025;', 'frameworks JavaScript (React, React Native, Angular, Vue.js ou equivalentes) e ambiente de execução Node.js;'],
 '06': ['padrões arquiteturais MVC, DDD (Domain-Driven Design), arquitetura hexagonal e arquiteturas cloud-native;', 'arquiteturas orientadas a eventos, filas e mensageria;', 'padrões de resiliência: API Gateway, Service Discovery, circuit breaker, retries e timeouts;', 'padrões arquiteturais MVC, DDD (Domain-Driven Design), arquitetura hexagonal e arquiteturas cloud-native;'],
}

def source(title, url, section):
 return {'titulo': title, 'url': url, 'localizador': section+' Consulta efetiva em 2026-12-01.'}

def add(code,index,topic,statement,alternatives,answer,comments,solution,sources,style=32,level='média'):
 task = next(t for t in PLAN['elaboradores'] if t['codigo']==code)
 qid = task['ids'][index]
 record = next(q for q in PLAN['questoes'] if q['id']==qid)
 assert len(alternatives)==len(comments)==5 and answer in LETTERS
 page = {32:8,38:9,43:10,57:13}[style]
 traits = {
  32:'Cenário técnico seguido de comando direto; as cinco alternativas são afirmações comparáveis sobre o comportamento ou organização solicitados.',
  38:'Itens numerados apresentados no enunciado e comando de seleção do conjunto que atende ao critério; alternativas com combinações dos itens.',
  43:'Fragmento técnico e condições fornecidos no enunciado, seguidos de cinco representações alternativas da saída solicitada.',
  57:'Contexto técnico seguido de comando para determinar uma grandeza; cinco alternativas numéricas curtas.'}
 applications = {
  32:'Foram criados cenário e distratores próprios para distinguir a interpretação que atende ao comando nas condições declaradas.',
  38:'Três casos autorais são avaliados por critério explicitamente indicado; alternativas distinguem a combinação dos casos admitidos, sem reutilizar o tema da prova.',
  43:'Os dados e o código autorais são completos; as cinco alternativas representam resultados ou instâncias comparáveis, sem copiar o XML/JSON da referência.',
  57:'O cálculo usa dados autorais e premissas suficientes; as alternativas mantêm a apresentação numérica direta.'}
 scope = SCOPES[code][index]
 editorial = {'orgao':'Tribunal Regional do Trabalho da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Especialidade Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo 001','questao':style,'pagina':page,'origem':FCC+'; PDF correspondente: '+FCC_URL,'caracteristicaAplicada':traits[style]+' '+applications[style],'limites':'Exemplo editorial consultado na cópia local da prova; não mede frequência da banca nem comprova a correção técnica do item autoral.'}
 allsources = sources+[
  {'titulo':'FCC — TRT4/2022 — Analista Judiciário, Tecnologia da Informação — A14, Tipo 001','url':FCC_URL,'arquivo':FCC,'localizador':f'{FCC}, seção === PAGINA {page} ===, questão {style}. Leitura editorial em 2026-12-01. '+traits[style]},
  {'titulo':'Conteúdo programático local — Conhecimentos específicos, Desenvolvimento de Sistemas','arquivo':CONTENT,'localizador':CONTENT+', bloco '+task['materia']+', item: '+scope+' Delimitação do escopo.'}]
 q = {'id':qid,'numero':record['numero'],'materia':task['materia'],'topico':topic,'versao':'v01','enunciado':statement.strip(),'alternativas':dict(zip(LETTERS,alternatives)),'gabarito':answer,'justificativas':dict(zip(LETTERS,comments)),'resolucao':solution.strip(),'fontes':allsources,'autor':OWNER,'dificuldadeEstimada':level,'verificacoes':['Documental: fontes primárias online efetivamente consultadas em 2026-12-01 nas seções registradas.','Analítica: solução desenvolvida e cinco alternativas conferidas pelo elaborador; não se declara execução do banco, navegador, framework ou sistema descrito.','Editorial: referência FCC local lida; cotejados enunciados e tópicos anteriores dos blocos 04, 05 e 06 para rodízio do objetivo.'],'referenciasEstilo':[editorial]}
 ITEMS.append((q,task,record,scope,sources))

add('04',0,'PostgreSQL 15: ausência de correspondência com NOT IN e NOT EXISTS diante de NULL',r'''
No PostgreSQL 15, as tabelas candidato(id integer PRIMARY KEY) e impedimento(id integer) contêm somente os seguintes dados:

candidato.id: 10, 20, 30
impedimento.id: 20, NULL

Executam-se, separadamente:

-- Consulta I
SELECT c.id FROM candidato AS c
WHERE c.id NOT IN (SELECT i.id FROM impedimento AS i)
ORDER BY c.id;

-- Consulta II
SELECT c.id FROM candidato AS c
WHERE NOT EXISTS (
  SELECT 1 FROM impedimento AS i WHERE i.id = c.id
)
ORDER BY c.id;

Os IDs retornados pelas consultas I e II são, respectivamente,
''',[
'10 e 30; 10 e 30.',
'10 e 30; nenhum ID.',
'nenhum ID; 10 e 30.',
'10; 30.',
'nenhum ID; 10, 20 e 30.'
],'C',[
'Não atende: para 10 e 30, a presença do nulo torna NOT IN desconhecido; essas linhas não passam pelo WHERE da consulta I.',
'Não atende: inverte os resultados; NOT EXISTS encontra ausência de correspondência para 10 e 30.',
'Atende: I não seleciona linhas; em II, apenas 20 possui uma linha com igualdade verdadeira na subconsulta.',
'Não atende: 10 e 30 têm o mesmo comportamento em cada consulta; nenhum deles encontra igualdade com o valor 20.',
'Não atende: a subconsulta de II encontra o impedimento de ID 20, e NOT EXISTS o exclui.'
],'''Em I, o teste para 20 é falso. Para 10 e 30, a comparação com 20 é diferente, mas a comparação com NULL é desconhecida; NOT IN não se torna verdadeiro. O WHERE conserva apenas condições verdadeiras, portanto I não retorna linhas. Em II, a igualdade i.id = c.id é verdadeira somente para o candidato 20. Para 10 e 30 não há linha correspondente, logo NOT EXISTS é verdadeiro e ambos são retornados.''',[
source('PostgreSQL 15 — Subquery Expressions','https://www.postgresql.org/docs/15/functions-subquery.html','Seções 9.23.1 EXISTS e 9.23.3 NOT IN: existência de linhas e resultado desconhecido causado por NULL.')],43,'difícil')

add('04',1,'PostgreSQL 15: diferença para a linha anterior com LAG e valor padrão',r'''
No PostgreSQL 15, a tabela movimento(id integer PRIMARY KEY, grupo text, valor integer) contém apenas:

id | grupo | valor
1  | A     | 100
2  | B     | 200
3  | A     | 140
4  | A     | 130
5  | B     | 170

Executa-se:

SELECT id,
       valor - LAG(valor, 1, 0) OVER (
         PARTITION BY grupo ORDER BY id
       ) AS variacao
FROM movimento
ORDER BY id;

A sequência de valores de variacao, na ordem de apresentação, é
''',[
'0, 0, 40, -10 e -30.',
'100, 100, -60, -10 e 40.',
'100, 200, 140, 130 e 170.',
'40, -30, -10, 130 e 170.',
'100, 200, 40, -10 e -30.'
],'E',[
'Não atende: nas primeiras linhas de cada grupo, LAG retorna o padrão 0; subtrair 0 preserva 100 e 200.',
'Não atende: compara linhas consecutivas globais, desconsiderando PARTITION BY grupo.',
'Não atende: conserva o valor original também onde há linha anterior; para o ID 3, por exemplo, a diferença é 40.',
'Não atende: usa os valores da linha seguinte para algumas diferenças, mas LAG acessa a anterior.',
'Atende: as diferenças de A são 100, 40 e -10; as de B são 200 e -30, intercaladas pelo ID externo.'
],'''A partição A possui valores 100, 140 e 130; seus predecessores são 0, 100 e 140. As diferenças são 100, 40 e -10. A partição B possui 200 e 170, com predecessores 0 e 200, produzindo 200 e -30. O ORDER BY externo apresenta as linhas pelos IDs de 1 a 5. O valor padrão é utilizado por falta de predecessor, não substitui o valor atual.''',[
source('PostgreSQL 15 — Window Functions','https://www.postgresql.org/docs/15/functions-window.html','Tabela 9.63, função lag(value, offset, default); separação por partição e ordenação da janela.')],43)

add('04',2,'PostgreSQL 15: unicidade composta com NULLS NOT DISTINCT',r'''
No PostgreSQL 15, cria-se e preenche-se a tabela:

CREATE TABLE identificacao (
  id integer PRIMARY KEY,
  sistema text NOT NULL,
  apelido text,
  UNIQUE NULLS NOT DISTINCT (sistema, apelido)
);
INSERT INTO identificacao VALUES (1, 'X', NULL), (2, 'Y', 'ana');

Cada inserção abaixo é avaliada isoladamente sobre esse estado inicial. Não existem outras restrições nem gatilhos. A inserção aceita é
''',[
"INSERT INTO identificacao VALUES (3, 'Y', NULL);",
"INSERT INTO identificacao VALUES (3, 'X', NULL);",
"INSERT INTO identificacao VALUES (3, 'Y', 'ana');",
"INSERT INTO identificacao VALUES (1, 'Z', 'bia');",
"INSERT INTO identificacao VALUES (3, NULL, 'bia');"
],'A',[
'Atende: o par (Y, NULL) ainda não existe; a chave 3 é nova e sistema não é nulo.',
'Não atende: (X, NULL) repete o par da linha 1, pois os nulos são tratados como não distintos nessa restrição.',
'Não atende: o par (Y, ana) já está presente na linha 2 e viola a unicidade composta.',
'Não atende: a chave primária id = 1 já existe, embora o par de sistema e apelido fosse novo.',
'Não atende: sistema = NULL viola NOT NULL, independentemente da unicidade do par.'
],'''A restrição compara o conjunto das duas colunas: apelido nulo não é proibido, mas passa a participar da detecção de pares repetidos. A linha (X, NULL) já existe, enquanto (Y, NULL) é um par novo. Também devem ser atendidas a chave primária de id e a obrigatoriedade de sistema. Assim, somente a inserção de (3, Y, NULL) atende a todas as restrições.''',[
source('PostgreSQL 15 — Constraints','https://www.postgresql.org/docs/15/ddl-constraints.html','Seção 5.4.3 Unique Constraints: unicidade de grupos de colunas e cláusula NULLS NOT DISTINCT; seções 5.4.2 e 5.4.4: NOT NULL e chave primária.')],43)

add('04',3,'PL/pgSQL: SELECT INTO sem STRICT, ausência de linha e FOUND',r'''
No PostgreSQL 15, a tabela tarifa(id integer PRIMARY KEY, valor integer) contém somente (1, 12) e (2, 18). Executa-se o bloco PL/pgSQL:

DO $$
DECLARE
  v_valor integer := 99;
BEGIN
  SELECT valor INTO v_valor FROM tarifa WHERE id = 9;
  RAISE NOTICE 'valor=%, found=%', v_valor, FOUND;
END;
$$;

Imediatamente antes do RAISE NOTICE, os valores de v_valor e FOUND são, respectivamente,
''',[
'99 e true.',
'99 e false.',
'NULL e true.',
'NULL e false.',
'indefinidos, pois o SELECT lança NO_DATA_FOUND.'
],'D',[
'Não atende: a ausência de linha não preserva o valor inicial e não torna FOUND verdadeiro.',
'Não atende: FOUND é falso, mas o destino recebe NULL em vez de conservar 99.',
'Não atende: o destino é nulo, porém FOUND somente seria verdadeiro se uma linha fosse obtida.',
'Atende: sem STRICT e sem linha retornada, o destino recebe NULL e FOUND fica falso.',
'Não atende: nesse SELECT INTO sem STRICT, a ausência de linhas não lança NO_DATA_FOUND.'
],'''A busca não encontra id = 9. O SELECT INTO sem STRICT atribui nulos ao destino quando não há linha, e define FOUND como falso. A inicialização com 99 não serve como valor substituto para uma consulta vazia. A execução alcança o RAISE NOTICE; a alternativa trata dos valores internos, sem depender da representação textual usada para imprimir NULL.''',[
source('PostgreSQL 15 — PL/pgSQL Basic Statements','https://www.postgresql.org/docs/15/plpgsql-statements.html','Seção 43.5.3 Executing a Command with a Single-Row Result, parágrafo If STRICT is not specified; seção 43.5.5 Obtaining the Result Status, SELECT INTO e FOUND.')],43)

add('04',4,'Oracle 19c PL/SQL: transferência de valores pelos modos IN e IN OUT',r'''
No Oracle Database 19c, com DBMS_OUTPUT habilitado e sem erros, executa-se:

DECLARE
  v_delta NUMBER := 3;
  v_total NUMBER := 10;
  PROCEDURE somar(p_delta IN NUMBER, p_total IN OUT NUMBER) IS
  BEGIN
    p_total := p_total + p_delta;
  END;
BEGIN
  somar(v_delta, v_total);
  v_delta := v_delta + 2;
  somar(v_delta, v_total);
  DBMS_OUTPUT.PUT_LINE(v_delta || ',' || v_total);
END;

Os valores numéricos finais de v_delta e v_total são, respectivamente,
''',[
'3 e 18.',
'5 e 18.',
'5 e 15.',
'5 e 10.',
'3 e 13.'
],'B',[
'Não atende: a atribuição v_delta := v_delta + 2 altera a variável do bloco de 3 para 5.',
'Atende: a primeira chamada eleva o total a 13; após o incremento local de delta para 5, a segunda o eleva a 18.',
'Não atende: 15 considera somente a segunda parcela sobre o total inicial; a primeira chamada já devolveu 13.',
'Não atende: IN OUT devolve ao argumento o valor atualizado; o total não permanece em 10.',
'Não atende: ignora a atualização de v_delta e a segunda chamada da procedure.'
],'''IN recebe o valor de v_delta em cada chamada. IN OUT recebe o total corrente e o devolve atualizado ao término normal. Primeiro: 10 + 3 = 13. A atribuição do bloco altera delta para 5. Na segunda chamada: 13 + 5 = 18. Os argumentos são variáveis distintas; não há aliasing, NOCOPY ou término por exceção que exija outra hipótese.''',[
source('Oracle Database 19c — Subprogram Parameters','https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/subprogram-parameters.html','Subprogram Parameter Modes, tabelas 8-1 e 8-2: IN recebe valor; IN OUT recebe valor inicial e devolve valor atualizado; nota sobre término normal.')],43)

add('04',5,'Modelagem dimensional: saldo como medida semi-aditiva no tempo',r'''
Uma tabela fato de posição diária possui o grão de uma linha por conta e data, sem duplicidades. As duas únicas contas pertencem à mesma carteira, e a medida saldo_final representa o saldo de encerramento do dia:

conta | data       | saldo_final
A     | 2026-10-05 | 100
B     | 2026-10-05 | 200
A     | 2026-10-06 | 120
B     | 2026-10-06 | 230

Deseja-se o saldo total da carteira no encerramento de 6 de outubro, sem calcular saldo médio ou movimentação. Considerando a aditividade dessa medida, a interpretação adequada é
''',[
'650, pois o saldo final é aditivo em todas as dimensões e as quatro linhas devem participar da soma.',
'325, pois o saldo da carteira é a média da soma das posições dos dois dias.',
'350, pois somam-se as contas na data desejada, sem acumular suas posições ao longo dos dias.',
'50, pois o saldo da carteira corresponde à diferença entre os totais das duas datas.',
'175, pois o saldo não pode ser somado entre contas e deve ser obtido pela média das posições do dia.'
],'C',[
'Não atende: 650 soma posições de dias diferentes, contando os saldos de encerramento mais de uma vez no tempo.',
'Não atende: 325 é a média dos totais diários 300 e 350, mas não se pediu saldo médio.',
'Atende: na data de 6 de outubro, 120 + 230 = 350; a soma entre contas é válida nessa posição temporal.',
'Não atende: 50 representa a variação do total, não o saldo de encerramento solicitado.',
'Não atende: 175 é a média entre contas; os saldos das duas contas podem ser somados na mesma data.'
],'''As linhas são posições, não fluxos. Para a data solicitada, o total é 120 + 230 = 350. Esse saldo é semi-aditivo: pode ser somado entre contas na mesma data, mas sua soma ao longo dos dias não representa o saldo de encerramento. As outras operações propostas respondem a perguntas diferentes ou acumulam posições indevidamente.''',[
source('Kimball Group — Additive, Semi-Additive, and Non-Additive Facts','https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/additive-semi-additive-non-additive-fact/','Parágrafo que classifica saldos como medidas semi-aditivas, com restrição de soma na dimensão tempo.')],32)

add('05',0,'JavaScript: captura de vínculos por iteração em laço com let',r'''
Em JavaScript conforme ECMAScript 2023, executa-se integralmente o código síncrono abaixo, sem outras alterações nos dados:

const funcoes = [];
for (let i = 1; i <= 3; i++) {
  funcoes.push(() => i * 2);
}
const a = funcoes[0]();
const b = funcoes[2]();

Os valores de a e b são, respectivamente,
''',[
'2 e 8.',
'6 e 6.',
'8 e 8.',
'2 e 6.',
'1 e 3.'
],'D',[
'Não atende: a terceira função conserva o vínculo da iteração com i = 3, não o valor 4 após o laço.',
'Não atende: as funções não compartilham um único vínculo de i com valor final 3.',
'Não atende: esse resultado corresponderia ao uso de um vínculo compartilhado final com i = 4; o let do laço cria vínculos por iteração.',
'Atende: a primeira função usa i = 1 e a terceira usa i = 3; multiplicadas por 2, produzem 2 e 6.',
'Não atende: 1 e 3 são os valores capturados de i, mas cada função retorna o dobro deles.'
],'''A declaração let no cabeçalho desse for produz um vínculo de i próprio para cada iteração. As funções guardadas referenciam os vínculos de 1, 2 e 3. Ao chamá-las depois do laço, a primeira calcula 1 × 2 e a terceira calcula 3 × 2. Não há agendamento assíncrono nem mutação posterior dos vínculos capturados.''',[
source('ECMA International — ECMAScript 2023, 14ª edição','https://262.ecma-international.org/14.0/#sec-createperiterationenvironment','Seções 14.7.4.2 ForLoopEvaluation, 14.7.4.3 ForBodyEvaluation e 14.7.4.4 CreatePerIterationEnvironment: vínculos lexicais por iteração.')],43)

add('05',1,'CSS Grid: dimensões de área entre linhas explícitas e espaçamentos',r'''
Uma página utiliza CSS Grid Layout Level 1. O contêiner .painel tem escrita horizontal da esquerda para a direita, sem bordas ou preenchimento. Não há outras regras de estilo que alterem a grade. Seu único item é .item:

.painel {
  display: grid;
  grid-template-columns: 100px 100px 100px;
  grid-template-rows: 40px 60px;
  column-gap: 10px;
  row-gap: 5px;
}
.item {
  grid-column: 2 / 4;
  grid-row: 1 / 3;
}

A largura e a altura da área da grade delimitada para .item são, em pixels CSS, respectivamente,
''',[
'200 e 100.',
'210 e 105.',
'320 e 105.',
'210 e 60.',
'100 e 105.'
],'B',[
'Não atende: soma as trilhas, mas omite o espaçamento de 10 entre colunas e de 5 entre linhas abrangidas.',
'Atende: a área abrange duas colunas de 100 com um intervalo de 10 e duas linhas de 40 e 60 com um intervalo de 5.',
'Não atende: 320 é a largura das três colunas e dos dois intervalos; a área começa na linha de coluna 2.',
'Não atende: a área vai da linha de grade 1 à 3 e abrange as duas trilhas de linhas, não somente a segunda.',
'Não atende: entre as linhas de coluna 2 e 4 existem duas trilhas, e não apenas uma.'
],'''As linhas de coluna 2 e 4 delimitam a segunda e a terceira colunas: 100 + 10 + 100 = 210. As linhas de grade 1 e 3 delimitam a primeira e a segunda trilhas de linhas: 40 + 5 + 60 = 105. Os números do posicionamento identificam linhas delimitadoras, não quantidades de colunas ou de linhas a ocupar.''',[
source('W3C — CSS Grid Layout Module Level 1','https://www.w3.org/TR/css-grid-1/#line-placement','Seções 8.3 Line-based Placement e 8.4 Placement Shorthands: grid-column e grid-row; seção 10.1 Gutters: inclusão dos espaçamentos entre trilhas.')],57)

add('05',2,'OpenAPI 3.0.3: presença obrigatória de propriedade que aceita valor nulo',r'''
O corpo JSON de uma requisição é validado exclusivamente pelo seguinte Schema Object de um contrato OpenAPI 3.0.3, sem outras restrições:

type: object
required: [codigo]
properties:
  codigo:
    type: string
    nullable: true
  apelido:
    type: string

Qual corpo atende ao schema?
''',[
'{}',
'{"codigo": 7}',
'{"codigo": "Q", "apelido": null}',
'{"apelido": "Lia"}',
'{"codigo": null, "apelido": "Lia"}'
],'E',[
'Não atende: required exige que a propriedade codigo esteja presente, mesmo podendo conter valor nulo.',
'Não atende: codigo admite string ou null; o número 7 não pertence a esses tipos.',
'Não atende: codigo é válido, mas apelido, quando presente, deve ser string e não foi declarado nullable.',
'Não atende: apelido é string válida, porém a propriedade obrigatória codigo foi omitida.',
'Atende: codigo está presente com null autorizado por nullable; apelido contém uma string.'
],'''required e nullable tratam de condições diferentes. required: [codigo] exige a presença da propriedade. type: string junto com nullable: true admite que seu valor seja string ou null. Já apelido é opcional, mas seu schema não permite null quando a propriedade aparece. O último corpo atende cumulativamente a essas condições.''',[
source('OpenAPI Initiative — OpenAPI Specification 3.0.3','https://spec.openapis.org/oas/v3.0.3#schema-object','Seções 4.7.24.1 Properties: required segue JSON Schema; 4.7.24.2 Fixed Fields, nullable: true adiciona null ao tipo explicitamente definido.'),
source('JSON Schema — Validation, draft-04','https://json-schema.org/draft-04/json-schema-validation','Seção 5.4.3 required: presença dos nomes de propriedades na instância de objeto; regra incorporada pelo Schema Object do OpenAPI.')],43)

add('05',3,'WCAG 2.2: aplicação das exceções de espaçamento e de alvo em linha no critério 2.5.8',r'''
Uma equipe avalia exclusivamente o critério de sucesso 2.5.8 — Tamanho do alvo (mínimo), nível AA, da WCAG 2.2. Considere os casos independentes:

I. Um botão de 20 × 20 pixels CSS possui espaçamento tal que o círculo de 24 pixels CSS de diâmetro centrado em seu retângulo delimitador não intersecta outro alvo nem o círculo correspondente a outro alvo pequeno.
II. Dois botões de 20 × 20 pixels CSS estão tão próximos que os círculos de 24 pixels CSS centrados em seus retângulos se sobrepõem.
III. Um link de 18 × 18 pixels CSS está inserido em uma frase de texto corrido.

Os tamanhos são definidos pelo autor; não há controles equivalentes na página nem apresentação essencial ou imposição legal. Além das condições descritas, não se aplica outra exceção. Atendem ao critério, nos aspectos apresentados, APENAS
''',[
'I e III.',
'I e II.',
'II e III.',
'I, II e III.',
'III.'
],'A',[
'Atende: I satisfaz a exceção de espaçamento, e III é um alvo em linha no texto; II não dispõe de exceção aplicável.',
'Não atende: II possui alvos menores que 24 × 24 sem o espaçamento exigido; III foi indevidamente excluído.',
'Não atende: II falha na condição de espaçamento, enquanto I a atende.',
'Não atende: inclui II, embora os círculos se sobreponham e não exista outra exceção aplicável.',
'Não atende: III é admitido, mas I também satisfaz o critério pela exceção de espaçamento.'
],'''O critério usa como referência 24 × 24 pixels CSS e prevê exceções. I atende ao espaçamento exigido para alvos menores. II não atende ao tamanho e perde a exceção de espaçamento devido à sobreposição; o enunciado exclui outras exceções. III é admitido por estar inserido em uma frase. Portanto, somente I e III atendem nos aspectos avaliados; isso não certifica a página em todos os critérios de acessibilidade.''',[
source('W3C — Web Content Accessibility Guidelines 2.2','https://www.w3.org/TR/WCAG22/#target-size-minimum','Critério 2.5.8 Target Size (Minimum), nível AA: tamanho de 24 × 24 pixels CSS e exceções Spacing e Inline.'),
source('W3C WAI — Understanding SC 2.5.8 Target Size (Minimum)','https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html','Success Criterion, Spacing e Inline; documento explicativo oficial sobre os círculos centrados nos retângulos delimitadores.')],38)

add('05',4,'Vue.js 3: invalidação e reutilização do resultado de computed',r'''
Em um módulo Vue.js 3 com Composition API, ref e computed são importados do pacote vue. Executa-se, de forma síncrona:

const quantidade = ref(3);
const dobro = computed(() => quantidade.value * 2);
const a = dobro.value;
quantidade.value = 4;
const b = dobro.value;
const c = dobro.value;

O getter de dobro depende somente de quantidade.value e não produz efeitos colaterais. Não há outras alterações de estado. Os valores de a, b e c, e o comportamento da última leitura, são
''',[
'6, 6 e 6; o valor calculado é fixado quando computed é criado.',
'6, 8 e 8; o getter é executado novamente em toda leitura, mesmo sem mudança de dependências.',
'6, 8 e 8; a leitura de c reutiliza o resultado calculado na leitura de b.',
'6, 6 e 8; o novo valor só fica disponível depois de uma leitura intermediária.',
'8, 8 e 8; a alteração da referência atualiza retroativamente o valor guardado em a.'
],'C',[
'Não atende: quantidade é dependência reativa; sua alteração invalida o resultado calculado anteriormente.',
'Não atende: os valores estão certos, mas computed reutiliza o resultado enquanto as dependências reativas não mudam.',
'Atende: a primeira leitura resulta em 6; após a mudança, a leitura seguinte calcula 8, reutilizado na última leitura.',
'Não atende: a leitura de b já observa a dependência alterada e obtém 8; não existe essa leitura de atraso.',
'Não atende: a guarda o número 6 obtido antes da mudança; ele não é uma referência computada que passe a valer 8.'
],'''A primeira leitura de dobro.value usa quantidade = 3 e produz 6. A atribuição de 4 invalida o valor em cache. A leitura de b calcula 8, e a de c reaproveita esse resultado porque a dependência permanece igual. a, b e c guardam os valores numéricos das leituras, não o próprio computed ref.''',[
source('Vue.js — Computed Properties, documentação Vue 3','https://vuejs.org/guide/essentials/computed.html','Basic Example: computed ref e acesso por .value; Computed Caching vs. Methods: cache segundo dependências reativas e reavaliação após mudança.')],43)

add('06',0,'Arquitetura hexagonal: múltiplos adaptadores concretos para uma mesma porta',r'''
Uma aplicação de câmbio utiliza arquitetura hexagonal. Para a única interação de obtenção de cotação, o núcleo define a porta CotarMoeda, com um contrato estável independente de protocolo. Há dois adaptadores que implementam esse contrato: um acessa um provedor REST e outro fornece cotações fixas em testes.

Será acrescentado um terceiro adaptador para um provedor SOAP. Ele atenderá ao mesmo contrato, e a composição da aplicação escolherá a implementação a utilizar. Não haverá nova interação nem alteração no contrato do núcleo. Desconsiderando outras funções da aplicação, após essa inclusão, as quantidades de portas de cotação e de implementações de adaptadores descritas serão, respectivamente,
''',[
'1 e 2.',
'1 e 3.',
'2 e 3.',
'3 e 1.',
'3 e 3.'
],'B',[
'Não atende: a porta continua única, mas o adaptador SOAP se soma aos dois adaptadores existentes.',
'Atende: os três adaptadores atendem ao mesmo contrato de cotação, representado por uma única porta.',
'Não atende: a adição de uma tecnologia externa não exige outra porta quando a finalidade e o contrato são os mesmos.',
'Não atende: inverte os papéis; REST, teste e SOAP são três implementações externas do contrato único.',
'Não atende: confunde quantidade de adaptadores com quantidade de portas; uma porta pode possuir implementações alternativas.'
],'''Uma porta representa o contrato de uma interação com determinada finalidade. Um adaptador concretiza esse contrato para uma tecnologia ou situação externa. Como CotarMoeda permanece o único contrato e já admite duas implementações, o adaptador SOAP é a terceira implementação da mesma porta. O desenho não impõe uma correspondência de uma porta para cada protocolo nem uma quantidade fixa de seis portas.''',[
source('Alistair Cockburn — Hexagonal architecture, artigo original de 2005','https://alistair.cockburn.us/hexagonal-architecture','Nature of the Solution: protocolo da porta definido pela finalidade da conversa e vários adaptadores que atendem à mesma porta; exemplos de interface, testes e persistência.')],57)

add('06',1,'Mensageria: consumidores concorrentes e ordem de conclusão das tarefas',r'''
Um intermediário entrega tarefas de uma única fila FIFO a dois consumidores concorrentes. Em uma execução sem falhas ou reentregas, entrega a tarefa A ao consumidor C1 no instante 0 s e a tarefa B ao consumidor C2 no instante 1 s, nessa ordem.

Cada consumidor inicia imediatamente a tarefa recebida, sem aguardar a conclusão da tarefa do outro. A exige exatamente 8 s de processamento e B exige exatamente 2 s. Não há outras tarefas nem custos adicionais de tempo. Nesse cenário,
''',[
'A conclui antes de B, pois FIFO estabelece a mesma ordem para a entrega e para a conclusão.',
'B somente inicia após a conclusão de A, pois consumidores da mesma fila processam de forma serial.',
'C1 e C2 processam cópias de A e B, pois cada consumidor recebe todas as tarefas da fila.',
'A é cancelada quando B termina, pois a confirmação de uma tarefa encerra as demais em processamento.',
'B conclui antes de A, embora A tenha sido entregue primeiro, pois as tarefas são processadas em paralelo.'
],'E',[
'Não atende: FIFO organiza a entrega; os tempos e o paralelismo definidos não preservam a ordem de término.',
'Não atende: C2 inicia B em 1 s, por determinação expressa, sem aguardar C1.',
'Não atende: consumidores concorrentes dividem as tarefas; o cenário entrega A a C1 e B a C2, sem copiar ambas para cada um.',
'Não atende: o término de B não cancela a tarefa distinta que C1 está processando.',
'Atende: B termina em 1 + 2 = 3 s; A termina em 0 + 8 = 8 s, apesar da ordem de entrega A, B.'
],'''A conclusão de A ocorre em 8 s. B é entregue depois, mas conclui em 3 s. A ordem de retirada ou entrega de uma fila não estabelece, por si só, a ordem de conclusão quando consumidores trabalham em paralelo e as tarefas têm durações diferentes. A afirmação limita-se à execução descrita, que exclui falhas e reentregas.''',[
source('RabbitMQ — Work Queues, tutorial oficial','https://www.rabbitmq.com/tutorials/tutorial-two-python','What This Tutorial Focuses On e Round-robin dispatching: tarefas compartilhadas entre múltiplos trabalhadores e paralelização. Tempos de execução são dados autorais do enunciado.'),
source('RabbitMQ — Queues, documentação oficial','https://www.rabbitmq.com/docs/queues#message-ordering','Message Ordering: ordem FIFO de enfileiramento e entrega; distinção das condições com consumidores ativos e reentregas. O cenário fixa as entregas e exclui reentregas.')],32)

add('06',2,'Circuit breaker: transições após falha, prazo de abertura e tentativa de recuperação',r'''
Um cliente utiliza circuit breaker com a seguinte política: no estado fechado, duas falhas consecutivas abrem o circuito; no estado aberto, chamadas comuns são rejeitadas sem acessar o serviço; após 10 s nesse estado, o circuito passa a semiaberto e admite uma chamada de teste. Se essa chamada falhar, o circuito volta a aberto; se tiver sucesso, volta a fechado.

Partindo do estado fechado, ocorrem duas falhas consecutivas. Não há nova chamada durante os 10 s seguintes. Encerrado esse prazo, uma chamada de teste é admitida e falha.

Os estados imediatamente após a segunda falha, após o prazo de 10 s antes da chamada de teste, e após a falha dessa chamada são, respectivamente,
''',[
'fechado, aberto e semiaberto.',
'aberto, fechado e semiaberto.',
'semiaberto, aberto e fechado.',
'aberto, semiaberto e aberto.',
'aberto, semiaberto e fechado.'
],'D',[
'Não atende: o limiar de duas falhas já abre o circuito, e a tentativa de recuperação só aparece após o prazo.',
'Não atende: o prazo permite uma tentativa em semiaberto; ele não demonstra recuperação para fechar o circuito.',
'Não atende: semiaberto não é o estado alcançado ao atingir o limiar inicial de falhas.',
'Atende: o limiar abre o circuito; o prazo leva ao semiaberto; a falha da chamada de teste o abre novamente.',
'Não atende: a última transição seria para fechado se a chamada de teste tivesse sucesso; ela falhou.'
],'''As duas falhas acionam o limiar e colocam o circuito em aberto. O prazo de abertura termina sem provar a recuperação do serviço, por isso se permite apenas a chamada de teste no estado semiaberto. A falha dessa chamada restabelece o estado aberto e o período de proteção. Os valores de limiar e prazo são a política explícita da questão, e não constantes universais do padrão.''',[
source('Microsoft — Circuit Breaker pattern','https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker','Solution, Closed, Open e Half-Open: bloqueio temporário, admissão limitada de teste e retorno ao estado aberto se a tentativa falha.')],32)

add('06',3,'DDD: linguagem ubíqua compartilhada entre conversas, modelo e código',r'''
Dentro de um mesmo contexto delimitado, especialistas e desenvolvedores de uma instituição distinguem dois conceitos: reservar recursos, mantendo-os retidos provisoriamente, e liquidar uma operação, efetuando a transferência definitiva. Nas reuniões usam esses termos, mas o código e os testes chamam ambas as ações de processar, exigindo traduções frequentes para explicar qual regra foi implementada.

Para aplicar a linguagem ubíqua de DDD a esse problema, a equipe deve
''',[
'construir em conjunto os significados de reserva e liquidação e expressar essa distinção de modo consistente nas conversas, no modelo, no código e nos testes.',
'preservar processar no modelo e no código e concentrar os significados de reserva e liquidação em um glossário utilizado pelos especialistas nas reuniões.',
'adotar termos técnicos escolhidos pelos desenvolvedores no modelo e no código, deixando aos especialistas a tradução para os conceitos empregados nas reuniões.',
'padronizar reserva e liquidação nas telas e nos documentos, mantendo a distinção entre as regras fora do vocabulário dos testes e do modelo.',
'selecionar reserva como nome único para as duas ações no modelo e nos testes, mantendo liquidação apenas como expressão informal utilizada pelos especialistas.'
],'A',[
'Atende: a linguagem é compartilhada por especialistas e desenvolvedores e conecta o entendimento dos conceitos à representação no software.',
'Não atende: mantém a tradução entre a linguagem das conversas e a do modelo e do código, justamente o problema descrito.',
'Não atende: estabelece uma linguagem técnica separada para os desenvolvedores, em vez de uma linguagem construída e usada pela equipe.',
'Não atende: a linguagem fica restrita à apresentação e à documentação, sem alcançar o modelo e os testes que representam as regras.',
'Não atende: apaga do vocabulário do modelo uma distinção de domínio relevante que a equipe já identificou.'
],'''Linguagem ubíqua é desenvolvida conjuntamente e deve representar os conceitos do domínio de forma coerente no contexto delimitado. O problema é a distância entre os termos compartilhados nas conversas e a representação genérica no software. A distinção entre reservar e liquidar precisa integrar o modelo e suas expressões em código e testes, com significados acordados. Um glossário isolado ou a imposição de termos de apenas um grupo mantém a tradução e não resolve a divergência descrita.''',[
source('Vaughn Vernon — Getting Started with Domain-Driven Design, How To Do DDD','https://www.informit.com/articles/article.aspx?p=1944876&seqNum=3','Ubiquitous Language: linguagem desenvolvida conjuntamente por especialistas e desenvolvedores; Table 1.5 e discussão sobre expressar os conceitos de domínio no código. Artigo do autor publicado pela editora InformIT em 9/11/2012.')],32)

assert len(ITEMS)==15
assert len({q['id'] for q,_,_,_,_ in ITEMS})==15
returns = []
for q,task,record,scope,tech in ITEMS:
 folder = ROOT/record['pasta']
 assert not folder.exists(), 'Não sobrescrever questão existente: '+q['id']
 version = folder/'v01'
 version.mkdir(parents=True)
 control = [f"ID: {q['id']}",f"Matéria: {task['codigo']} - {q['materia']}",f"Arquivo do elaborador: {task['perfil']}",f'Tópico do conteúdo: {scope}',f"Objetivo da questão: {q['topico']}",'Tarefa de origem: SIM-005',f'Responsável pela elaboração: {OWNER}',f"Dificuldade estimada: {q['dificuldadeEstimada']}",'Estado: PENDENTE_AUDITORIA','Versão atual completa: v01','Versão em elaboração: nenhuma',f"Enunciado atual: {record['pasta']}/v01/questao.txt",f"Gabarito atual: {record['pasta']}/v01/gabarito-comentado.txt",'Pendências: nenhuma de elaboração; aguardando os três perfis de auditoria.','Histórico:',f'- 2026-12-01 | v01 | Elaboração e conferência dos componentes concluídas | {OWNER} | Primeira entrega para auditoria.']
 question = [f"ID: {q['id']}",'Versão: v01',f"Matéria: {q['materia']}",f"Tópico: {q['topico']}",'','ENUNCIADO',q['enunciado'],'',*[f"{k}) {q['alternativas'][k]}" for k in LETTERS]]
 er = q['referenciasEstilo'][0]
 key = [f"ID: {q['id']}",'Versão: v01',f"Gabarito proposto: {q['gabarito']}",'O que o comando pede: selecionar a única alternativa que atende ao comando nas condições declaradas.','','RESOLUÇÃO',q['resolucao'],'','ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',*[f"{k}) {q['justificativas'][k]}" for k in LETTERS],'','FONTES TÉCNICAS CONSULTADAS']
 for s in tech+[q['fontes'][-1]]:
  key.append('- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador'])
 key.extend(['','REFERÊNCIAS REAIS DE ESTILO FCC',f"- Órgão, cargo e ano: {er['orgao']} | {er['cargo']} | {er['ano']}.",f"- Caderno, questão e página: {er['caderno']} | questão {er['questao']} | página {er['pagina']}.",f"- Origem verificável: {er['origem']}",f"- Característica observada e aplicação nesta questão autoral: {er['caracteristicaAplicada']}",f"- Limites da referência: {er['limites']}",'','VERIFICAÇÕES REALIZADAS',*['- '+v for v in q['verificacoes']],'','PENDÊNCIAS','Nenhuma de elaboração; aguardando avaliações independentes de ESTILO_FCC, PISTAS_DE_RESPOSTA e REDACAO_E_CONFORMIDADE.'])
 for path,lines in [(folder/'controle.txt',control),(version/'questao.txt',question),(version/'gabarito-comentado.txt',key)]:
  path.write_text('\n'.join(lines)+'\n',encoding='utf-8')
 returns.append({'simulado':'SIM-005','responsavel':OWNER,'papel':'ELABORADOR','questao':q['id'],'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','controle':record['controle'],'enunciado':record['pasta']+'/v01/questao.txt','gabaritoComentado':record['pasta']+'/v01/gabarito-comentado.txt','pendencias':'nenhuma de elaboração; aguardando auditorias'})
for code in ['04','05','06']:
 data = {'elaborador':code,'responsavel':OWNER,'questoes':[q for q,t,_,_,_ in ITEMS if t['codigo']==code]}
 assert len(data['questoes'])==next(t['quantidade'] for t in PLAN['elaboradores'] if t['codigo']==code)
 (BASE/'entregas'/f'{code}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'retornos-elab-b.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('SIM-005: 15 questões v01 completas por /root/s5_elab_b; aguardam auditorias.')
