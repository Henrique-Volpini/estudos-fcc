"""Entrega autoral de /root/s4_elab_b. Não emite aprovação de auditoria."""
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
OWNER='/root/s4_elab_b'
PLAN=json.loads((BASE/'plano.json').read_text(encoding='utf-8'))
LETTERS='ABCDE'
ITEMS=[]
FCC='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL='https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
CONTENT='Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'

def source(title,url,section):
 return {'titulo':title,'url':url,'localizador':section+' Consulta efetiva em 2026-11-30.'}

def add(code,index,topic,statement,alternatives,answer,comments,solution,sources,style=32,level='média'):
 task=next(t for t in PLAN['elaboradores'] if t['codigo']==code)
 qid=task['ids'][index]
 record=next(q for q in PLAN['questoes'] if q['id']==qid)
 assert len(alternatives)==len(comments)==5 and answer in LETTERS
 page={32:8,43:10,57:13}[style]
 traits={
 32:'Contexto técnico delimitado seguido de comando direto e cinco alternativas de comportamento ou organização comparáveis.',
 43:'Dados ou fragmento técnico fornecidos no enunciado, seguidos de cinco representações alternativas do resultado solicitado.',
 57:'Contexto técnico com comando para identificar um valor, seguido de cinco alternativas numéricas curtas.'}
 scopes={
  '04':{'window':'uso de subconsultas, Common Table Expressions (CTEs) e funções analíticas (window functions);','union':'comandos SQL: DML, DDL e DCL;','snapshot':'controle de transações;','check':'PostgreSQL versões 14 e 15;','cursor':'SQL, PL/SQL e PL/pgSQL;','olap':'conceitos de data warehouse, data mart, OLAP e data lake em nível conceitual;'},
  '05':['HTML5, CSS3, Bootstrap 5, JavaScript, TypeScript, Python e .NET;','frameworks JavaScript (React, React Native, Angular, Vue.js ou equivalentes) e ambiente de execução Node.js;','HTML5, CSS3, Bootstrap 5, JavaScript, TypeScript, Python e .NET;','princípios de design de APIs (idempotência, paginação, autenticação e autorização);','desenvolvimento de APIs RESTful;'],
  '06':['padrões arquiteturais MVC, DDD (Domain-Driven Design), arquitetura hexagonal e arquiteturas cloud-native;','arquiteturas multicamadas, cliente-servidor e objetos distribuídos;','arquiteturas orientadas a eventos, filas e mensageria;','padrões de resiliência: API Gateway, Service Discovery, circuit breaker, retries e timeouts;']}
 scope=list(scopes['04'].values())[index] if code=='04' else scopes[code][index]
 applied={
 32:'A questão autoral delimita requisitos do cenário e solicita a conduta, configuração ou interpretação que os satisfaz, sem reproduzir o assunto do exemplo.',
 43:'A questão autoral oferece os próprios dados e condições e pede a representação da execução ou transformação, preservando cinco saídas comparáveis.',
 57:'A questão autoral mantém um comando de valor determinado e alternativas numéricas; acrescenta cálculo autoral explicitamente delimitado.'}[style]
 editorial={'orgao':'Tribunal Regional do Trabalho da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Especialidade Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo 001','questao':style,'pagina':page,'origem':FCC+'; PDF correspondente: '+FCC_URL,'caracteristicaAplicada':traits[style]+' '+applied,'limites':'Referência editorial concreta, obtida em cópia secundária; não mede frequência de formatos, não comprova a técnica da questão autoral e não implica identidade de assunto ou dificuldade.'}
 allsources=sources+[
  {'titulo':'FCC — TRT4/2022 — Analista Judiciário, Tecnologia da Informação — A14, Tipo 001','url':FCC_URL,'arquivo':FCC,'localizador':f'{FCC}, seção === PAGINA {page} ===, questão {style}. Leitura editorial em 2026-11-30. '+traits[style]},
  {'titulo':'Conteúdo programático local — Conhecimentos específicos, Desenvolvimento de Sistemas','arquivo':CONTENT,'localizador':CONTENT+', bloco '+task['materia']+', item: '+scope+' Delimitação do escopo.'}]
 q={'id':qid,'numero':record['numero'],'materia':task['materia'],'topico':topic,'versao':'v01','enunciado':statement.strip(),'alternativas':dict(zip(LETTERS,alternatives)),'gabarito':answer,'justificativas':dict(zip(LETTERS,comments)),'resolucao':solution.strip(),'fontes':allsources,'autor':OWNER,'dificuldadeEstimada':level,'verificacoes':['Documental: documentação primária listada consultada pela web em 2026-11-30, nas seções indicadas; verificadas condições e regras usadas na solução.','Analítica: desenvolvida a solução e examinadas individualmente as cinco alternativas; não houve execução da consulta, do componente ou do sistema descrito.','Editorial: questão '+str(style)+', página '+str(page)+', do TRT4/2022 efetivamente lida na extração local. Histórico dos 150 itens anteriores consultado para rodízio de objetivos.'],'referenciasEstilo':[editorial]}
 ITEMS.append((q,task,record,scope,sources))

add('04',0,'PostgreSQL 15: soma acumulada por partição com quadro ROWS',r'''
No PostgreSQL 15, a tabela lancamento(id integer PRIMARY KEY, grupo text, valor integer) contém somente estas linhas, sem valores nulos:

id | grupo | valor
1  | X     | 10
2  | Y     | 50
3  | X     | 20
4  | X     | -5
5  | Y     | 7

Executa-se:

SELECT id,
       SUM(valor) OVER (
         PARTITION BY grupo
         ORDER BY id
         ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS acumulado
FROM lancamento
ORDER BY id;

A sequência de valores da coluna acumulado, na ordem do resultado, é
''',['10, 60, 80, 75 e 82.','25, 57, 25, 25 e 57.','10, 50, 20, -5 e 7.','10, 50, 30, 25 e 57.','10, 50, 30, 35 e 57.'],'D',[
'Não atende: essa sequência acumula globalmente as linhas, ignorando a separação por grupo.',
'Não atende: esses são os totais completos das partições, repetidos em cada linha; o quadro termina na linha corrente.',
'Não atende: esses são os valores originais, sem a soma das linhas anteriores do mesmo grupo.',
'Atende: X acumula 10, 30 e 25 nos IDs 1, 3 e 4; Y acumula 50 e 57 nos IDs 2 e 5.',
'Não atende: o valor -5 reduz o acumulado de X de 30 para 25; ele não é somado como +5.'
],'''PARTITION BY forma uma partição para X e outra para Y. O quadro ROWS vai do início da respectiva partição à linha corrente, na ordem de id. Para X: 10; 10 + 20 = 30; 10 + 20 - 5 = 25. Para Y: 50; 50 + 7 = 57. O ORDER BY externo intercala esses resultados pelos IDs 1 a 5, produzindo 10, 50, 30, 25 e 57. A função de janela preserva uma linha de saída para cada linha de entrada.''',[
source('PostgreSQL 15 — Window Functions','https://www.postgresql.org/docs/15/tutorial-window.html','Seção 3.5: PARTITION BY, ordenação de janela e diferença entre quadro e partição.'),
source('PostgreSQL 15 — Window Function Calls','https://www.postgresql.org/docs/15/sql-expressions.html#SYNTAX-WINDOW-FUNCTIONS','Seção 4.2.8: frame_clause, ROWS, UNBOUNDED PRECEDING e CURRENT ROW.')],43)

add('04',1,'SQL: cardinalidade de UNION e UNION ALL com repetições',r'''
No PostgreSQL 15, as tabelas origem_a(codigo integer) e origem_b(codigo integer) contêm, respectivamente, os valores 1, 1, 3 e os valores 1, 2, 2, 3, sem outras linhas nem valores nulos. Duas consultas são executadas separadamente:

-- Consulta I
SELECT COUNT(*) FROM (
  SELECT codigo FROM origem_a
  UNION
  SELECT codigo FROM origem_b
) AS u;

-- Consulta II
SELECT COUNT(*) FROM (
  SELECT codigo FROM origem_a
  UNION ALL
  SELECT codigo FROM origem_b
) AS u;

Os resultados das consultas I e II são, respectivamente,
''',['3 e 7.','5 e 7.','3 e 3.','7 e 7.','7 e 3.'],'A',[
'Atende: UNION deixa apenas os códigos distintos 1, 2 e 3; UNION ALL conserva as sete ocorrências.',
'Não atende: UNION não conserva a maior multiplicidade de cada código nas entradas; ele elimina todas as duplicidades do resultado.',
'Não atende: a consulta II usa ALL e, portanto, conserva também as ocorrências repetidas de 1, 2 e 3.',
'Não atende: a consulta I elimina duplicidades e retorna três linhas para a contagem externa.',
'Não atende: a alternativa inverte os comportamentos; quem conserva as sete linhas é UNION ALL.'
],'''A primeira união contém três linhas distintas: 1, 2 e 3. Repetições internas de uma origem e repetições entre origens são eliminadas por UNION. A segunda união mantém as três linhas de origem_a e as quatro de origem_b: 3 + 4 = 7. COUNT(*) conta as linhas de cada resultado derivado; não se pede a soma dos códigos nem a quantidade de origens.''',[
source('PostgreSQL 15 — Combining Queries (UNION, INTERSECT, EXCEPT)','https://www.postgresql.org/docs/15/queries-union.html','Seção 7.4: eliminação de duplicidades em UNION e preservação com UNION ALL.')],57)

add('04',2,'PostgreSQL 15: momento de formação do snapshot em Repeatable Read',r'''
No PostgreSQL 15, a tabela saldo(id integer PRIMARY KEY, valor integer) possui a linha (1, 100). Duas sessões executam a sequência abaixo, exatamente na ordem indicada. Não há outras operações, gatilhos ou erros; os SELECTs são simples, sem cláusulas de bloqueio.

1. T1: BEGIN ISOLATION LEVEL REPEATABLE READ;
2. T2: atualiza valor para 150 na linha id = 1 e confirma com COMMIT.
3. T1: SELECT valor FROM saldo WHERE id = 1;
4. T2: atualiza valor para 200 na linha id = 1 e confirma com COMMIT.
5. T1: SELECT valor FROM saldo WHERE id = 1;
6. T1: COMMIT;
7. T1: em nova transação READ COMMITTED, executa SELECT valor FROM saldo WHERE id = 1;

Os valores lidos por T1 nos passos 3, 5 e 7 são, respectivamente,
''',['100, 100 e 200.','150, 200 e 200.','100, 150 e 200.','150, 150 e 150.','150, 150 e 200.'],'E',[
'Não atende: BEGIN, isoladamente, ainda não forma o snapshot usado pela primeira leitura; a confirmação de 150 precede esse primeiro SELECT.',
'Não atende: o segundo SELECT da mesma transação Repeatable Read mantém o snapshot da primeira leitura e não enxerga a confirmação posterior de 200.',
'Não atende: a primeira leitura já enxerga 150, e a segunda não troca de snapshot para acompanhar uma confirmação externa.',
'Não atende: após COMMIT, a nova transação não herda o snapshot anterior; sua leitura enxerga o valor 200 já confirmado.',
'Atende: o primeiro SELECT fixa o snapshot com 150; o segundo conserva 150; a nova transação lê 200.'
],'''Em Repeatable Read, o snapshot é estabelecido no início da primeira instrução que não seja apenas de controle transacional. Assim, a atualização para 150, confirmada antes do primeiro SELECT de T1, é visível no passo 3. A atualização posterior para 200 não integra esse snapshot e o passo 5 continua lendo 150. O COMMIT encerra a transação e seu snapshot. A nova leitura em Read Committed, iniciada depois da confirmação de 200, retorna 200. Não há atualização por T1 que introduza outro efeito nesse cenário.''',[
source('PostgreSQL 15 — Transaction Isolation','https://www.postgresql.org/docs/15/transaction-iso.html','Seção 13.2.2: snapshot no primeiro comando não transacional e leituras sucessivas em Repeatable Read; seção 13.2.1: snapshot de Read Committed.')],43,'difícil')

add('04',3,'PostgreSQL 15: restrições CHECK e presença de NULL',r'''
No PostgreSQL 15, cria-se a tabela:

CREATE TABLE estoque (
  id integer PRIMARY KEY,
  quantidade integer CHECK (quantidade > 0),
  minimo integer NOT NULL CHECK (minimo >= 0)
);

Cada comando das alternativas é considerado isoladamente, sobre a tabela vazia. Não existem outras restrições, gatilhos ou valores padrão. Qual comando é aceito pelas restrições declaradas?
''',[
'INSERT INTO estoque VALUES (1, 0, 0);',
'INSERT INTO estoque VALUES (1, 1, NULL);',
'INSERT INTO estoque VALUES (1, NULL, 0);',
'INSERT INTO estoque VALUES (1, NULL, -1);',
'INSERT INTO estoque VALUES (1, -1, 0);'
],'C',[
'Não atende: quantidade = 0 torna quantidade > 0 falsa e viola seu CHECK.',
'Não atende: minimo = NULL viola NOT NULL, mesmo que um CHECK isolado não rejeitasse o resultado desconhecido.',
'Atende: quantidade = NULL não torna seu CHECK falso; minimo = 0 atende a NOT NULL e a minimo >= 0.',
'Não atende: a ausência de quantidade não impede essa inserção, mas minimo = -1 torna minimo >= 0 falso.',
'Não atende: quantidade = -1 torna quantidade > 0 falsa; minimo válido não compensa essa violação.'
],'''Um CHECK é satisfeito quando sua expressão é verdadeira ou desconhecida por resultar em NULL; ele só rejeita a linha quando a expressão é falsa. Por isso, CHECK (quantidade > 0) não exclui, sozinho, quantidade nula. Já minimo tem duas exigências cumulativas: não ser nulo e ser maior ou igual a zero. A única linha proposta que satisfaz ambas as colunas e a chave primária é (1, NULL, 0). As alternativas são independentes, portanto não ocorre colisão de chave por todas utilizarem id = 1.''',[
source('PostgreSQL 15 — Constraints','https://www.postgresql.org/docs/15/ddl-constraints.html','Seções 5.4.1 e 5.4.2: CHECK com true ou null, restrição NOT NULL e combinação de restrições.')],43)

add('04',4,'Oracle 19c: acumulação em cursor FOR LOOP de PL/SQL',r'''
No Oracle Database 19c, a tabela parcela(id NUMBER PRIMARY KEY, valor NUMBER) contém apenas (1, 8), (2, 12) e (3, 5). Não existem valores nulos. Com DBMS_OUTPUT habilitado e sem outros erros, executa-se:

DECLARE
  CURSOR c IS SELECT id, valor FROM parcela ORDER BY id;
  v_total NUMBER := 0;
BEGIN
  FOR r IN c LOOP
    IF r.id <> 2 THEN
      v_total := v_total + r.valor;
    END IF;
  END LOOP;
  DBMS_OUTPUT.PUT_LINE(v_total);
END;

O valor numérico exibido é
''',['5.','13.','20.','25.','0.'],'B',[
'Não atende: 5 é apenas o valor da última linha; a atribuição soma ao acumulador e não substitui seu conteúdo.',
'Atende: o cursor percorre as três linhas, mas a condição inclui apenas os valores 8 e 5, cuja soma é 13.',
'Não atende: 20 soma os valores dos IDs 1 e 2; a condição exclui o ID 2 e não exclui o ID 3.',
'Não atende: 25 soma todas as parcelas, ignorando a condição r.id <> 2.',
'Não atende: o cursor FOR LOOP abre e percorre o cursor; a ausência de OPEN e FETCH explícitos não impede as iterações.'
],'''O cursor FOR LOOP declara implicitamente o registro r e gerencia a abertura, a busca das linhas e o fechamento do cursor. Na primeira linha, r.id é 1 e v_total passa de 0 para 8. Na segunda, r.id é 2 e a soma é pulada. Na terceira, r.id é 3 e v_total passa de 8 para 13. Depois do laço, DBMS_OUTPUT recebe 13. Não há SELECT INTO de linha única nem tratamento de exceção envolvido nesse exemplo.''',[
source('Oracle Database 19c — Cursor FOR LOOP Statement','https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/cursor-FOR-LOOP-statement.html','Semantics: registro de índice implicitamente declarado e utilização de cursor explícito.'),
source('Oracle Database 19c — Processing Query Result Sets','https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/processing-query-result-sets.html','Processing Query Result Sets With Cursor FOR LOOP Statements: abertura, fetch de cada linha e fechamento automáticos.')],57)

add('04',5,'OLAP conceitual: detalhamento e consolidação em hierarquia geográfica',r'''
Um cubo OLAP possui a hierarquia geográfica País → Estado → Cidade e medidas de quantidade e valor de operações. Um relatório mostra o valor de 2026 agregado por Estado. A Analista primeiro expande cada Estado em suas Cidades, mantendo o mesmo conjunto de dados e o filtro de ano. Depois retorna à apresentação agregada por Estado. Não há troca das medidas, seleção de um subconjunto de localidades nem rotação dos eixos.

As duas operações conceituais realizadas, na ordem, são
''',['slice e dice.','roll-up e drill-down.','pivot e slice.','drill-down e roll-up.','dice e pivot.'],'D',[
'Não atende: slice e dice selecionam subconjuntos por dimensões; as mudanças descritas são de nível na hierarquia.',
'Não atende: a ordem foi invertida; primeiro há maior detalhamento, e somente depois ocorre a consolidação.',
'Não atende: pivot reorganiza os eixos de apresentação e slice seleciona um recorte; nenhum descreve a sequência inteira.',
'Atende: descer de Estado para Cidade detalha a hierarquia; subir de Cidade para Estado agrega os valores novamente.',
'Não atende: não se seleciona um subcubo por várias dimensões nem se rotaciona a apresentação.'
],'''Drill-down leva a visualização a um nível mais detalhado da hierarquia, neste caso de Estado para Cidade. Roll-up realiza a consolidação no sentido inverso, agrupando novamente as cidades em seus estados. O filtro de 2026 é conservado nas duas operações. A tarefa permanece conceitual: não exige sintaxe MDX, o operador SQL ROLLUP ou a construção física de um cubo.''',[
source('IBM — What is OLAP?','https://www.ibm.com/think/topics/olap','Seções Drill-down, Roll up, Slice and dice e Pivot: diferenciação das operações conceituais.')],32)

add('05',0,'TypeScript: readonly, aliasing e mutabilidade de objeto interno',r'''
Considere o código TypeScript 5.x, com a biblioteca padrão disponível:

interface Cadastro {
  readonly id: number;
  dados: { nome: string };
}

const base = { id: 7, dados: { nome: 'Ana' } };
const visao: Readonly<Cadastro> = base;
base.id = 9;
visao.dados.nome = 'Bia';
console.log(visao.id, base.dados.nome);

O código é verificado normalmente e, se não houver erro de tipos, seu JavaScript emitido é executado sem alterações adicionais, Object.freeze ou bibliotecas de imutabilidade. Nessas condições,
''',[
'compila e exibe 7 e Bia, porque Readonly copia as propriedades externas para outro objeto.',
'compila e exibe 9 e Bia, porque há compartilhamento do objeto e readonly não congela sua estrutura em execução.',
'compila e exibe 9 e Ana, porque a alteração de nome é silenciosamente descartada pelo JavaScript emitido.',
'não compila, porque Readonly torna também nome uma propriedade somente para leitura do objeto interno.',
'compila, mas lança TypeError em base.id = 9, porque Readonly impede alterações feitas por qualquer referência.'
],'B',[
'Não atende: a anotação não cria uma cópia; base e visao referem-se ao mesmo objeto.',
'Atende: base.id continua gravável pelo tipo de base; dados.nome também é gravável. As leituras observam 9 e Bia.',
'Não atende: nome é uma propriedade mutável do objeto interno; sua atribuição é efetivada.',
'Não atende: Readonly aplica a restrição às propriedades do nível descrito, não a todas as propriedades internas recursivamente.',
'Não atende: a restrição de tipos não instala congelamento em execução; a escrita por base é válida e não gera esse TypeError.'
],'''Readonly<Cadastro> impede reatribuir as propriedades externas por visao, mas não transforma a atribuição visao = base em clonagem e não aplica congelamento em JavaScript. O objeto inferido para base possui id mutável, logo base.id = 9 é aceito. A propriedade externa dados é somente para leitura por visao, mas o tipo do objeto referenciado continua contendo nome mutável. Assim, visao.dados.nome = 'Bia' também é aceito e altera o objeto compartilhado. As leituras finais retornam 9 e Bia.''',[
source('TypeScript Handbook — Object Types','https://www.typescriptlang.org/docs/handbook/2/objects.html','Seção readonly Properties: efeito apenas na checagem, mutação interna e alterações por aliasing.'),
source('TypeScript Handbook — Utility Types','https://www.typescriptlang.org/docs/handbook/utility-types.html#readonlytype','Readonly<Type>: construção de tipo com propriedades somente para leitura; distinção em relação a Object.freeze.')],43,'difícil')

add('05',1,'React: ordem de setup e cleanup de useEffect com dependência',r'''
Um componente React utiliza:

import { useEffect } from 'react';

const eventos = [];
function registrar(texto) { eventos.push(texto); }

function Painel({ canal }) {
  useEffect(() => {
    registrar('abrir ' + canal);
    return () => registrar('fechar ' + canal);
  }, [canal]);
  return null;
}

Considere execução em produção, sem StrictMode, remontagens ou outras chamadas a registrar. O componente é montado com canal = 'A', sofre um novo commit ainda com 'A', depois um commit com 'B' e, por fim, é desmontado. Cada etapa só ocorre após a conclusão dos efeitos da anterior.

A sequência completa armazenada em eventos é
''',[
'abrir A → abrir A → abrir B → fechar B.',
'abrir A → fechar B → abrir B → fechar B.',
'abrir A → abrir B → fechar A → fechar B.',
'abrir A → fechar A → abrir A → fechar A → abrir B → fechar B.',
'abrir A → fechar A → abrir B → fechar B.'
],'E',[
'Não atende: um commit com a mesma dependência não repete o setup; além disso, a mudança para B exige o cleanup do efeito anterior.',
'Não atende: o cleanup do efeito criado com A usa os valores daquele efeito e registra fechar A, não fechar B.',
'Não atende: quando a dependência muda, o cleanup anterior ocorre antes do novo setup.',
'Não atende: a alternativa inclui um novo par cleanup/setup no commit que conserva a dependência A.',
'Atende: a montagem abre A; o commit com A não muda o efeito; a mudança fecha A e abre B; a desmontagem fecha B.'
],'''Na montagem, o setup registra abrir A. O segundo commit conserva canal = 'A'; portanto, a comparação da dependência não exige nova execução. Ao mudar para B, React chama primeiro o cleanup guardado do efeito anterior, que registra fechar A, e então o novo setup, que registra abrir B. A desmontagem chama o cleanup mais recente e registra fechar B. A premissa de produção sem StrictMode exclui a execução adicional de verificação observada em certos cenários de desenvolvimento.''',[
source('React — useEffect','https://react.dev/reference/react/useEffect','Reference, Parameters e Usage/Connecting to an external system: comparação de dependências, cleanup com valores antigos, novo setup e desmontagem; caveat de StrictMode em desenvolvimento.')],43)

add('05',2,'CSS Flexbox: distribuição no eixo principal vertical',r'''
Um contêiner e seus três filhos utilizam estas regras CSS, sem outras regras que alterem suas dimensões ou alinhamento:

.painel {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  align-items: center;
  width: 300px;
  height: 200px;
}
.item {
  flex: none;
  width: 40px;
  height: 20px;
}

Há exatamente três filhos .item. Contêiner e filhos não possuem bordas, margens ou padding, e não há gap. Considere writing-mode: horizontal-tb, direction: ltr e as coordenadas em pixels a partir do canto superior esquerdo da área de conteúdo do contêiner.

Os topos dos três itens, na ordem, e a coordenada esquerda comum a eles são
''',[
'topos 0, 20 e 40; esquerda 130.',
'topos 70, 90 e 110; esquerda 130.',
'topos 0, 90 e 180; esquerda 130.',
'topos 0, 70 e 140; esquerda 130.',
'topos 0, 90 e 180; esquerda 0.'
],'C',[
'Não atende: esses topos correspondem a itens juntos no início do eixo principal, sem distribuir o espaço livre entre eles.',
'Não atende: esses topos centralizam o conjunto de 60 pixels no eixo principal; space-between distribui o espaço entre os itens.',
'Atende: sobram 140 pixels no eixo vertical, divididos em dois intervalos de 70; os topos são 0, 90 e 180, e a centralização horizontal resulta em 130.',
'Não atende: 70 é o intervalo livre, não a distância entre topos; deve-se acrescentar também a altura de 20 de cada item anterior.',
'Não atende: a distribuição vertical está correta, mas align-items: center centraliza os itens de 40 na largura de 300.'
],'''Com flex-direction: column, o eixo principal é vertical. Os filhos ocupam 3 × 20 = 60 pixels de altura; o espaço livre é 200 - 60 = 140. space-between coloca o primeiro no início, o último no fim e divide os 140 pixels pelos dois intervalos: 70 em cada. Assim, os topos são 0, 20 + 70 = 90 e 90 + 20 + 70 = 180. No eixo transversal horizontal, align-items: center produz a coordenada esquerda (300 - 40)/2 = 130 para os três itens.''',[
source('W3C — CSS Flexible Box Layout Module Level 1, Candidate Recommendation Draft de 14/10/2025','https://www.w3.org/TR/2025/CRD-css-flexbox-1-20251014/','Seções 2, 5.1, 7.1, 8.2 e 8.3: eixos, column, flex: none, space-between e align-items: center. Regras do mecanismo Flexbox; documento identificado como rascunho de recomendação, não como recomendação final.')],43)

add('05',3,'APIs: continuidade de paginação por cursor com inserções entre requisições',r'''
Uma API lista registros por id inteiro único e imutável, em ordem crescente, com páginas de no máximo dois registros. Seu contrato define que o cursor guarda o último id devolvido e que a próxima página lê os dados atuais, selecionando apenas IDs estritamente maiores que o cursor. Não há snapshot que congele o conjunto entre requisições.

Inicialmente, os IDs são 10, 20, 30 e 40. A primeira página devolve 10 e 20, com cursor 20. Antes da próxima requisição, são inseridos os IDs 15 e 25. Não há outras alterações.

Usando o cursor recebido, os IDs da segunda página são
''',['25 e 30.','20 e 25.','30 e 40.','15 e 25.','20 e 30.'],'A',[
'Atende: entre os dados atuais, os dois primeiros IDs maiores que 20 são 25 e 30.',
'Não atende: 20 não é estritamente maior que o cursor; ele reapareceria ao deslocar duas posições no conjunto atualizado, não ao aplicar o contrato de cursor.',
'Não atende: essa resposta pressupõe ignorar a inserção de 25 ou congelar o conjunto inicial; a API lê os dados atuais.',
'Não atende: 15 foi inserido antes da posição lógica já ultrapassada pelo cursor e não satisfaz id > 20.',
'Não atende: inclui novamente 20 e pula 25, contrariando tanto a comparação estrita quanto a ordenação dos dados atuais.'
],'''Depois das inserções, a ordenação é 10, 15, 20, 25, 30, 40. O cursor não é a quantidade de posições a pular: representa o último valor da chave já devolvido. Aplicar id > 20 e limitar a dois resultados produz 25 e 30. O registro 15 não será recuperado por essa continuação, pois foi inserido antes do cursor. Essa conclusão não transforma paginação por cursor em garantia de snapshot ou de inclusão de todas as inserções concorrentes.''',[
source('Microsoft — Pagination, EF Core','https://learn.microsoft.com/en-us/ef/core/querying/pagination','Seções Keyset pagination e Warning sobre ordenação completamente única: continuar pelos valores da última chave em vez de aplicar offset. O contrato concreto da API e a visibilidade de inserções são explicitados no enunciado.')],57)

add('05',4,'APIs REST: atualização condicionada por If-Match e ETag forte',r'''
Um cliente leu /documentos/7 e recebeu ETag forte "r4". Outro cliente alterou o recurso, cuja representação atual passou a ter ETag forte "r5". O primeiro cliente envia PUT /documentos/7 com If-Match: "r4" e uma nova alteração que ainda não foi aplicada.

O recurso existe, autenticação e autorização foram bem-sucedidas, a mensagem é válida e não há outro motivo de erro. O servidor de origem avalia as precondições segundo a RFC 9110 antes de aplicar a alteração.

A resposta compatível com essa situação é
''',[
'200 (OK), aplicando o PUT à representação atual.',
'304 (Not Modified), sem aplicar o PUT à representação atual.',
'409 (Conflict), sem aplicar o PUT à representação atual.',
'412 (Precondition Failed), sem aplicar o PUT à representação atual.',
'428 (Precondition Required), sem aplicar o PUT à representação atual.'
],'D',[
'Não atende: a comparação forte entre r4 e r5 falha, e a alteração não foi aplicada anteriormente; não há sucesso a reconhecer.',
'Não atende: 304 não é a resposta para falha de If-Match em PUT; é associado a certas requisições condicionais de leitura.',
'Não atende: embora conflito seja um conceito geral, a precondição If-Match falsa tem a resposta específica 412 nas condições fornecidas.',
'Atende: nenhuma tag da lista If-Match corresponde à tag forte atual, e a operação nova não pode ser aplicada.',
'Não atende: a requisição já traz a precondição; o problema é que ela não é satisfeita, e não que esteja ausente.'
],'''If-Match usa comparação forte e condiciona a alteração à correspondência da representação atual com uma das tags enviadas. A tag atual r5 não corresponde a r4. A RFC 9110 impede executar o método quando essa precondição é falsa e prevê 412, ressalvada a hipótese de reconhecer que a mesma alteração já foi aplicada. O enunciado exclui essa hipótese e outros erros anteriores à avaliação. Portanto, o servidor responde 412 sem efetuar o PUT solicitado.''',[
source('IETF — RFC 9110, HTTP Semantics, junho de 2022','https://www.rfc-editor.org/rfc/rfc9110.html','Seções 13.1.1 (If-Match), 13.2.2 (ordem de avaliação) e 15.5.13 (412). Comparação forte, não execução de método com precondição falsa e exceção de alteração já aplicada. A referência a 304 é contrastada com a seção 13.1.2.'),
source('IETF — RFC 6585, Additional HTTP Status Codes, abril de 2012','https://www.rfc-editor.org/rfc/rfc6585.html','Seção 3: 428 Precondition Required, usado quando o servidor exige uma requisição condicional. Contraste com a precondição já fornecida, mas falsa, no cenário.')],32)

add('06',0,'DDD: igualdade de objetos de valor e identidade de entidades',r'''
Em um domínio DDD, Dinheiro é um objeto de valor imutável composto por quantia e moeda, sem identidade própria. Pagamento é uma entidade cuja identidade é o atributo id. Considere instâncias distintas em memória:

a = Dinheiro(50, BRL)
b = Dinheiro(50, BRL)
c = Dinheiro(50, USD)
p1 = Pagamento(id = 101, quantia = 50, moeda = BRL)
p2 = Pagamento(id = 202, quantia = 50, moeda = BRL)

Considerando a igualdade de domínio dos objetos de valor e a identidade das entidades, a classificação é
''',[
'a e b diferentes; a e c diferentes; p1 e p2 representam a mesma entidade.',
'a e b iguais; a e c iguais; p1 e p2 representam entidades diferentes.',
'a e b iguais; a e c diferentes; p1 e p2 representam entidades diferentes.',
'a e b diferentes; a e c diferentes; p1 e p2 representam entidades diferentes.',
'a e b iguais; a e c diferentes; p1 e p2 representam a mesma entidade.'
],'C',[
'Não atende: troca as bases de comparação, distinguindo valores iguais pela instância e igualando entidades de IDs diferentes pelos demais atributos.',
'Não atende: a moeda integra o valor; 50 BRL e 50 USD não são o mesmo Dinheiro no domínio definido.',
'Atende: a e b compartilham quantia e moeda; c difere na moeda; os IDs 101 e 202 identificam entidades distintas.',
'Não atende: a e b não possuem identidade própria e não se distinguem no domínio apenas por serem instâncias separadas em memória.',
'Não atende: a igualdade dos atributos de valor dos pagamentos não substitui a identidade definida por id.'
],'''Objetos de valor são comparados pelos atributos que compõem seu valor, e não por uma identidade individual. Como quantia e moeda integram Dinheiro, a equivale a b, enquanto c não equivale a a. Entidades são acompanhadas por sua identidade: p1 e p2 têm IDs distintos e representam pagamentos distintos, ainda que os outros atributos coincidam. Não se está discutindo a implementação padrão de um operador de uma linguagem, mas os critérios de igualdade explicitamente definidos no modelo de domínio.''',[
source('Microsoft — Implement value objects','https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/implement-value-objects','Introdução e Important characteristics of value objects: identidade de entidades, ausência de identidade em objetos de valor, imutabilidade e igualdade de valores.')],32)

add('06',1,'Cliente-servidor: sessão entre instâncias sem afinidade',r'''
Uma aplicação web possui três instâncias atrás de um balanceador. O cliente envia apenas um identificador opaco de sessão; o conteúdo da sessão deve permanecer no servidor. Atualmente, cada instância guarda esse conteúdo somente na própria memória, e uma requisição encaminhada a outra instância não encontra o estado anterior.

O projeto exige que qualquer instância saudável possa atender a próxima requisição da mesma sessão, sem afinidade no balanceador. Há disponível um repositório externo de sessão, acessível às três instâncias, cujas disponibilidade e expiração atendem ao período considerado. Não se permite transferir o conteúdo da sessão para o cliente.

A organização que atende a esses requisitos é
''',[
'Armazenar o conteúdo no repositório externo e usar o identificador recebido para recuperá-lo em qualquer instância.',
'Conservar o conteúdo na memória de cada instância e usar o mesmo identificador opaco em todas as requisições.',
'Vincular o identificador à instância inicial e configurar o balanceador para encaminhar a ela todas as requisições da sessão.',
'Emitir um novo identificador quando a requisição chegar a outra instância e iniciar nela uma sessão independente.',
'Gravar o conteúdo em arquivos no disco local de cada instância, utilizando o identificador como nome de arquivo.'
],'A',[
'Atende: o identificador aponta para o mesmo conteúdo do lado servidor, independentemente da instância que recebeu a requisição.',
'Não atende: o identificador comum não replica nem disponibiliza o conteúdo que só existe na memória de outra instância.',
'Não atende: afinidade pode sustentar sessões locais em outros projetos, mas contradiz a exigência expressa de atendimento sem afinidade.',
'Não atende: cria outro estado em vez de recuperar a sessão que deve continuar entre requisições.',
'Não atende: substituir memória por discos locais separados não torna os arquivos acessíveis às outras instâncias.'
],'''É necessário separar o conteúdo da sessão da instância web que o criou. Um repositório de sessão compartilhado permite que todas as instâncias consultem o mesmo estado por meio do identificador opaco recebido. A aplicação continua possuindo estado de sessão no lado servidor; as instâncias deixam de depender de seu armazenamento local para essa continuidade. Afinidade é uma alternativa existente, mas foi excluída pelo requisito. O cenário não exige que o estado seja armazenado no cliente nem estabelece, por isso, todas as restrições de uma arquitetura REST estritamente sem sessão.''',[
source('Microsoft — Session in ASP.NET Core, documentação ASP.NET Core 8.0','https://learn.microsoft.com/en-us/aspnet/core/fundamentals/app-state?view=aspnetcore-8.0','Seção Session state: diferença entre cache na memória de um servidor, sticky sessions e cache distribuído; separação entre cookie identificador e dados de sessão no servidor.')],32)

add('06',2,'Eventos: assinaturas independentes e concorrência dentro de uma assinatura',r'''
Os serviços Auditoria, Notificação e Estatística precisam receber cada publicação do evento CadastroAtualizado. Auditoria possui duas instâncias para dividir seu trabalho: para uma publicação, o processamento lógico de Auditoria deve caber a apenas uma delas. O publicador deve enviar o evento a um único canal, sem conhecer endereços dos serviços.

Considere um intermediário que oferece tópicos com assinaturas independentes, copiando cada publicação para cada assinatura interessada. Dentro de uma assinatura, os consumidores concorrem pelos itens de sua fila. Para esta questão, considere uma publicação entregue com sucesso, sem falhas nem reentregas.

A configuração que atende ao cenário é
''',[
'Uma única fila compartilhada pelas duas instâncias de Auditoria e pelos consumidores de Notificação e Estatística.',
'Um tópico com três assinaturas, uma por serviço; as duas instâncias de Auditoria consomem a mesma assinatura de Auditoria.',
'Um tópico com quatro assinaturas, uma por instância consumidora, incluindo duas assinaturas independentes para Auditoria.',
'Um tópico com três assinaturas, encaminhando cada publicação a somente uma delas, escolhida pelo hash do identificador do cadastro.',
'Três chamadas HTTP feitas pelo publicador aos endereços de Auditoria, Notificação e Estatística a cada evento produzido.'
],'B',[
'Não atende: na fila única, os quatro consumidores concorrem pelo mesmo item; isso não fornece uma cópia a cada um dos três serviços.',
'Atende: as três assinaturas recebem suas próprias cópias; na assinatura de Auditoria, suas duas instâncias dividem a fila.',
'Não atende: duas assinaturas independentes de Auditoria fornecem duas cópias lógicas ao mesmo serviço, uma para cada instância.',
'Não atende: encaminhar a publicação a apenas uma assinatura divide os eventos entre serviços, em vez de notificar todos os interessados.',
'Não atende: o publicador precisaria conhecer os endereços dos três serviços e fazer três envios, contrariando o canal único exigido.'
],'''A distribuição entre serviços é de publicação/assinatura: cada serviço precisa de uma assinatura independente para receber a publicação. A distribuição entre as instâncias de um mesmo serviço é de consumidores concorrentes: as duas instâncias de Auditoria compartilham a fila de sua assinatura. Isso mantém três destinos lógicos, sem transformar a segunda instância de Auditoria em um novo assinante. As premissas excluem falhas e reentregas; não se deduz uma garantia geral de entrega exatamente uma vez nem se avalia deduplicação de efeitos no banco.''',[
source('Microsoft — Publisher-Subscriber pattern','https://learn.microsoft.com/en-us/azure/architecture/patterns/publisher-subscriber','Solution: canal de publicação, canais de saída dos assinantes e cópia da publicação para os interessados.'),
source('Microsoft — Competing Consumers pattern','https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers','Context and problem e Solution: distribuição de uma mensagem entre consumidores de uma fila; contraste explícito com pub/sub.')],32)

add('06',3,'Resiliência: quantidade de tentativas dentro do orçamento de tempo total',r'''
Um endpoint possui orçamento total de 1200 ms. Sua política de planejamento reserva 400 ms para uma chamada posterior ao serviço Y e 50 ms para processamento local. O tempo restante pode ser usado nas tentativas sequenciais de chamada ao serviço X e nos intervalos entre elas.

Para conferir o orçamento no pior caso, a política contabiliza 250 ms para cada tentativa de X e 100 ms de espera entre tentativas consecutivas. Não há espera antes da primeira nem depois da última. As chamadas não ocorrem em paralelo e não existem outros custos de tempo. A configuração precisa respeitar o orçamento mesmo contabilizando integralmente cada parcela prevista.

O maior número total de tentativas de X, incluindo a primeira, que pode ser configurado é
''',['1.','3.','4.','5.','2.'],'E',[
'Não atende: uma tentativa cabe, mas não é o máximo; duas consomem 1050 ms no total contabilizado.',
'Não atende: três tentativas e seus dois intervalos, mais as reservas, totalizam 1400 ms, excedendo 1200.',
'Não atende: quatro tentativas exigem 1000 + 300 + 450 = 1750 ms; esse valor ignora parcelas se considerado viável.',
'Não atende: cinco tentativas exigem 1250 + 400 + 450 = 2100 ms, acima do orçamento.',
'Atende: duas tentativas usam 500 ms, um intervalo usa 100 ms e as reservas usam 450 ms, somando 1050 ms; três já não cabem.'
],'''Para n tentativas, existem n - 1 intervalos. O orçamento contabilizado é 250n + 100(n - 1) + 400 + 50 = 350n + 350 ms. Exigir no máximo 1200 ms resulta em n ≤ 850/350, portanto o maior inteiro permitido é 2. Com duas tentativas, o total é 1050 ms; com três, 1400 ms. Conta-se o total de tentativas, e não apenas as repetições posteriores à primeira. A política usa parcelas reservadas explícitas e não pressupõe que uma falha garanta o uso de todo o orçamento em uma execução real.''',[
source('Microsoft — Retry pattern','https://learn.microsoft.com/en-us/azure/architecture/patterns/retry','Retry strategies, Impact on performance e General guidance: limites de tentativas, intervalos de espera e aumento do atraso em políticas aninhadas. Os números e a regra de orçamento são hipóteses autorais explícitas.')],57)

assert len(ITEMS)==15
assert len({q['id'] for q,_,_,_,_ in ITEMS})==15
returns=[]
for q,task,record,scope,tech in ITEMS:
 folder=ROOT/record['pasta']
 assert not folder.exists(), 'Não sobrescrever questão existente: '+q['id']
 version=folder/'v01'
 version.mkdir(parents=True)
 control=[f"ID: {q['id']}",f"Matéria: {task['codigo']} - {q['materia']}",f"Arquivo do elaborador: {task['perfil']}",f'Tópico do conteúdo: {scope}',f"Objetivo da questão: {record['topicoAtribuido']}",'Tarefa de origem: SIM-004',f'Responsável pela elaboração: {OWNER}',f"Dificuldade estimada: {q['dificuldadeEstimada']}",'Estado: PENDENTE_AUDITORIA','Versão atual completa: v01','Versão em elaboração: nenhuma',f"Enunciado atual: {record['pasta']}/v01/questao.txt",f"Gabarito atual: {record['pasta']}/v01/gabarito-comentado.txt",'Pendências: nenhuma de elaboração; aguardando os três perfis de auditoria.','Histórico:',f'- 2026-11-30 | v01 | Elaboração e conferência dos componentes concluídas | {OWNER} | Primeira entrega para auditoria.']
 question=[f"ID: {q['id']}",'Versão: v01',f"Matéria: {q['materia']}",f"Tópico: {q['topico']}",'','ENUNCIADO',q['enunciado'],'',*[f"{k}) {q['alternativas'][k]}" for k in LETTERS]]
 er=q['referenciasEstilo'][0]
 key=[f"ID: {q['id']}",'Versão: v01',f"Gabarito proposto: {q['gabarito']}",'O que o comando pede: selecionar a única alternativa que representa o resultado ou a organização solicitada nas condições explícitas.','','RESOLUÇÃO',q['resolucao'],'','ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',*[f"{k}) {q['justificativas'][k]}" for k in LETTERS],'','FONTES TÉCNICAS CONSULTADAS']
 for s in tech+[q['fontes'][-1]]:
  key.append('- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador'])
 key.extend(['','REFERÊNCIAS REAIS DE ESTILO FCC',f"- Órgão, cargo e ano: {er['orgao']} | {er['cargo']} | {er['ano']}.",f"- Caderno, questão e página: {er['caderno']} | questão {er['questao']} | página {er['pagina']}.",f"- Origem verificável: {er['origem']}",f"- Característica observada e aplicação nesta questão autoral: {er['caracteristicaAplicada']}",f"- Limites da referência: {er['limites']}",'','VERIFICAÇÕES REALIZADAS',*['- '+v for v in q['verificacoes']],'','PENDÊNCIAS','Nenhuma de elaboração; aguardando avaliações independentes de ESTILO_FCC, PISTAS_DE_RESPOSTA e REDACAO_E_CONFORMIDADE.'])
 for path,lines in [(folder/'controle.txt',control),(version/'questao.txt',question),(version/'gabarito-comentado.txt',key)]:
  path.write_text('\n'.join(lines)+'\n',encoding='utf-8')
 returns.append({'simulado':'SIM-004','responsavel':OWNER,'papel':'ELABORADOR','questao':q['id'],'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','controle':record['controle'],'enunciado':record['pasta']+'/v01/questao.txt','gabaritoComentado':record['pasta']+'/v01/gabarito-comentado.txt','pendencias':'nenhuma de elaboração; aguardando auditorias'})
for code in ['04','05','06']:
 data={'elaborador':code,'responsavel':OWNER,'questoes':[q for q,t,_,_,_ in ITEMS if t['codigo']==code]}
 assert len(data['questoes'])==next(t['quantidade'] for t in PLAN['elaboradores'] if t['codigo']==code)
 (BASE/'entregas'/f'{code}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'retornos-elab-b.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('SIM-004: 15 questões v01 completas por /root/s4_elab_b; aguardam auditorias.')
