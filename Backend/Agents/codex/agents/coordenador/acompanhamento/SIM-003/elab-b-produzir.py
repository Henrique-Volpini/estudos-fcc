import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
BASE = Path(__file__).resolve().parent
PLAN = json.loads((BASE / 'plano.json').read_text(encoding='utf-8'))
AUTHOR = '/root/elab_b'
LETTERS = 'ABCDE'
FCC_FILE = 'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL = 'https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
CONTENT_FILE = 'Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'
QUESTIONS = []

def source(title, url, loc):
    return {'titulo':title, 'url':url, 'localizador':loc + ' Consulta efetiva em 2026-11-30.'}

def add(qid, topico, enunciado, alternatives, key, resolution, explanations, sources, scope, style_question=32, style_page=8, style_trait=None, difficulty='média'):
    task = next(q for q in PLAN['questoes'] if q['id'] == qid)
    if style_trait is None:
        style_trait = 'Cenário de trabalho em TI seguido de comando direto e cinco afirmações sobre a conduta ou comportamento aplicável.'
    ref = {'orgao':'Tribunal Regional do Trabalho da 4ª Região', 'cargo':'Analista Judiciário — Área Apoio Especializado — Especialidade Tecnologia da Informação', 'ano':2022, 'caderno':'A14, Tipo 001', 'questao':style_question, 'pagina':style_page, 'origem':FCC_FILE + '; PDF correspondente em ' + FCC_URL, 'caracteristicaAplicada':style_trait, 'limites':'Comparação editorial com uma questão concreta; a cópia local é de origem secundária e não mede frequência de formatos nem comprova o conteúdo técnico da questão autoral.'}
    q = {'id':qid, 'numero':task['numero'], 'materia':task['materia'], 'topico':topico, 'versao':'v01', 'enunciado':enunciado, 'alternativas':dict(zip(LETTERS, alternatives)), 'gabarito':key, 'justificativas':dict(zip(LETTERS, explanations)), 'resolucao':resolution, 'fontes':sources + [{'titulo':'FCC — TRT4/2022 — Analista Judiciário, Tecnologia da Informação — A14, Tipo 001', 'url':FCC_URL, 'arquivo':FCC_FILE, 'localizador':f'{FCC_FILE}, seção === PAGINA {style_page} ===, questão {style_question}. Referência de construção editorial consultada em 2026-11-30; ' + style_trait}, {'titulo':'Conteúdo programático local — Conhecimentos específicos, Desenvolvimento de Sistemas', 'arquivo':CONTENT_FILE, 'localizador':CONTENT_FILE + ', bloco ' + task['materia'] + ', item: ' + scope + '. Delimitação do escopo.'}], 'autor':AUTHOR, 'dificuldadeEstimada':difficulty, 'verificacoes':['Documental: fontes técnicas primárias indicadas consultadas pela web em 2026-11-30; conferidos os conceitos, versões e condições usados no gabarito.', 'Analítica: solução desenvolvida e cinco alternativas examinadas individualmente; execução de código ou de SGBD não realizada.', f'Editorial: questão {style_question}, página {style_page}, do TRT4/2022 lida na extração local; comparados comando, apresentação e alternativas. Histórico de SIM-001 e SIM-002 consultado para rodízio do objetivo.'], 'referenciasEstilo':[ref], 'escopoBase':scope}
    assert len(alternatives) == len(explanations) == 5 and key in LETTERS
    QUESTIONS.append(q)

add('BAN-DS-04-0013', 'PostgreSQL 15: filtros de linhas e de grupos em SQL', '''No PostgreSQL 15, a tabela movimento(agencia text, valor integer, situacao text) contém somente as linhas abaixo, sem valores nulos:

agencia | valor | situacao
A       | 60    | confirmado
A       | 40    | confirmado
A       | 100   | cancelado
B       | 120   | confirmado
B       | 1     | cancelado
C       | 40    | confirmado
C       | 50    | confirmado
D       | 100   | confirmado
D       | 20    | confirmado

Um Analista executa:

SELECT agencia, SUM(valor) AS total
FROM movimento
WHERE situacao = 'confirmado'
GROUP BY agencia
HAVING SUM(valor) >= 100 AND COUNT(*) >= 2
ORDER BY agencia;

As linhas retornadas, na ordem apresentada pela consulta, são''',
['(A, 200) e (D, 120).', '(A, 100), (B, 120) e (D, 120).', '(A, 100), (C, 90) e (D, 120).', '(A, 100) e (D, 120).', '(B, 120) e (D, 120).'], 'D',
'WHERE retira as duas linhas canceladas antes do agrupamento. Os grupos restantes são A: duas linhas, total 100; B: uma linha, total 120; C: duas linhas, total 90; D: duas linhas, total 120. HAVING exige simultaneamente total de pelo menos 100 e duas linhas. A e D atendem às duas condições, nessa ordem por ORDER BY agencia.',
['Não atende: o total 200 de A inclui a linha cancelada, eliminada por WHERE.', 'Não atende: B tem somente uma linha após WHERE e falha em COUNT(*) >= 2.', 'Não atende: o total 90 de C falha em SUM(valor) >= 100.', 'Atende: A e D são os únicos grupos que satisfazem as duas condições de HAVING.', 'Não atende: exclui A indevidamente e inclui B sem cumprir a quantidade mínima.'],
[source('PostgreSQL 15 — Table Expressions', 'https://www.postgresql.org/docs/15/queries-table-expressions.html', 'Seções 7.2.2 The WHERE Clause e 7.2.3 The GROUP BY and HAVING Clauses; filtragem das linhas antes da agregação e dos grupos após a agregação.')],
'comandos SQL: DML, DDL e DCL;', 43, 10, 'Fragmento técnico completo, comando para identificar a representação resultante e cinco alternativas com dados comparáveis; aplicação autoral a linhas de uma consulta SQL.')

add('BAN-DS-04-0014', 'PostgreSQL 15: EXISTS correlacionado e multiplicidade de resultados', '''No PostgreSQL 15, as tabelas cliente(id integer PRIMARY KEY) e pagamento(id integer PRIMARY KEY, cliente_id integer, quitado boolean) contêm somente:

cliente: 1, 2, 3 e 4.

pagamento:
id | cliente_id | quitado
10 | 1          | true
11 | 1          | true
12 | 2          | false
13 | 4          | true

Considere a consulta:

SELECT c.id
FROM cliente AS c
WHERE EXISTS (
  SELECT 1
  FROM pagamento AS p
  WHERE p.cliente_id = c.id AND p.quitado = true
)
ORDER BY c.id;

Os valores retornados na coluna id são''',
['1 e 4, uma vez cada.', '1, 1 e 4, nessa ordem.', '1, 2 e 4, uma vez cada.', '1, 2, 3 e 4, uma vez cada.', '4, uma única vez.'], 'A',
'Para cada linha de cliente, EXISTS verifica se existe ao menos um pagamento quitado com o mesmo cliente_id. Para 1 há dois, para 2 não há quitado, para 3 não há pagamento e para 4 há um quitado. O teste booleano não multiplica a linha externa: a saída contém 1 e 4, cada um uma vez.',
['Atende: somente 1 e 4 possuem correspondência quitada e cada linha externa é mantida uma vez.', 'Não atende: duas correspondências internas tornam EXISTS verdadeiro, mas não duplicam o cliente 1.', 'Não atende: o pagamento de 2 é false e não satisfaz a condição interna.', 'Não atende: o cliente 3 não tem pagamento e o de 2 não está quitado.', 'Não atende: ter dois pagamentos quitados não exclui o cliente 1; EXISTS exige ao menos um.'],
[source('PostgreSQL 15 — Subquery Expressions', 'https://www.postgresql.org/docs/15/functions-subquery.html', 'Seção 9.23.1 EXISTS; referências à consulta externa e produção de no máximo uma linha externa por teste verdadeiro.')],
'uso de subconsultas, Common Table Expressions (CTEs) e funções analíticas (window functions);', 43, 10, 'Dados e fragmento técnico seguidos de cinco representações alternativas do resultado; o conteúdo autoral verifica uma subconsulta correlacionada.')

add('BAN-DS-04-0015', 'PostgreSQL 15: profundidade em CTE recursiva sobre hierarquia', '''No PostgreSQL 15, a tabela setor(id integer PRIMARY KEY, pai integer) contém apenas as linhas (1, NULL), (2, 1), (3, 1), (4, 2), (5, 4) e (6, NULL). Não há ciclos na hierarquia.

Um Analista executa:

WITH RECURSIVE arvore(id, nivel) AS (
  SELECT id, 0
  FROM setor
  WHERE id = 2
  UNION ALL
  SELECT s.id, a.nivel + 1
  FROM setor AS s
  JOIN arvore AS a ON s.pai = a.id
)
SELECT COUNT(*) AS quantidade, MAX(nivel) AS maior_nivel
FROM arvore;

Os valores de quantidade e maior_nivel são, respectivamente,''',
['2 e 1.', '3 e 3.', '4 e 2.', '2 e 2.', '3 e 2.'], 'E',
'O termo inicial gera (2, 0). A primeira iteração encontra o setor 4, filho de 2, gerando (4, 1). A seguinte encontra 5, filho de 4, gerando (5, 2). Como 5 não tem filhos, a recursão termina. O conjunto possui três linhas e o maior nível é 2. O setor 1 é ancestral, e 3 e 6 não são descendentes de 2.',
['Não atende: considera apenas os setores 2 e 4 e deixa de percorrer o descendente 5.', 'Não atende: há três linhas, mas o nível começa em zero, de modo que o máximo é 2.', 'Não atende: nenhum quarto setor é alcançado pelo vínculo s.pai = a.id a partir de 2.', 'Não atende: alcançar o nível 2 exige incluir também o setor 5, totalizando três linhas.', 'Atende: os pares produzidos são (2, 0), (4, 1) e (5, 2).'],
[source('PostgreSQL 15 — WITH Queries', 'https://www.postgresql.org/docs/15/queries-with.html', 'Seção 7.8.2 Recursive Queries, Recursive Query Evaluation; termo inicial, tabela de trabalho e recorrência até não haver linhas novas.')],
'uso de subconsultas, Common Table Expressions (CTEs) e funções analíticas (window functions);', 33, 8, 'Cenário técnico seguido de pergunta por dois componentes na ordem indicada e cinco pares de resposta; aplicação a quantidade e profundidade.', difficulty='difícil')

add('BAN-DS-04-0016', 'Oracle 19c: retomada de fluxo após tratamento de exceção em bloco interno', '''No Oracle Database 19c, a tabela parametro(codigo NUMBER PRIMARY KEY, valor NUMBER) está vazia. Um Analista executa o bloco PL/SQL abaixo, com a exibição de DBMS_OUTPUT habilitada e sem outros erros:

DECLARE
  v_total NUMBER := 10;
  v_lido  NUMBER;
BEGIN
  BEGIN
    SELECT valor INTO v_lido
    FROM parametro
    WHERE codigo = 1;
    v_total := 20;
  EXCEPTION
    WHEN NO_DATA_FOUND THEN
      v_total := v_total + 3;
  END;
  v_total := v_total * 2;
  DBMS_OUTPUT.PUT_LINE(v_total);
END;

O valor numérico exibido é''',
['13.', '20.', '26.', '40.', '46.'], 'C',
'SELECT INTO não encontra linha e levanta NO_DATA_FOUND. A instrução v_total := 20 não é alcançada. O tratador do bloco interno soma 3 ao valor inicial 10, produzindo 13. Depois de END desse bloco, a execução continua no bloco externo, multiplicando por 2 e exibindo 26. O objetivo é o ponto de retomada após o tratamento, e não a simples identificação de uma exceção por cardinalidade.',
['Não atende: 13 é o valor após o tratador, antes da multiplicação no bloco externo.', 'Não atende: corresponde a multiplicar o valor inicial por 2, ignorando o acréscimo de 3 feito no tratador.', 'Atende: o bloco interno resulta em 13 e o bloco externo calcula 13 × 2 = 26.', 'Não atende: v_total := 20 é pulada quando SELECT INTO levanta a exceção.', 'Não atende: soma 3 a 20 e multiplica por 2, mas a atribuição de 20 não é executada.'],
[source('Oracle Database 19c — SELECT INTO Statement', 'https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/SELECT-INTO-statement.html', 'Semantics, select_list: NO_DATA_FOUND quando SELECT INTO não retorna linhas.'), source('Oracle Database 19c — Continuing Execution After Handling Exceptions', 'https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/continuing-execution-handling-exceptions.html', 'Seção 11.11 e exemplo 11-25; tratamento em bloco interno permite continuar na próxima instrução do bloco externo.')],
'SQL, PL/SQL e PL/pgSQL;', 57, 13, 'Comando objetivo ao fim de contexto técnico e cinco valores numéricos comparáveis; a referência é de identificação numérica, enquanto a questão autoral exige rastrear um bloco.', difficulty='difícil')

add('BAN-DS-04-0017', 'H2 Database: efeito de ON DELETE CASCADE', '''Em uma base H2 Database 2.x, com a integridade referencial habilitada, são criadas as tabelas:

CREATE TABLE equipe (
  id INTEGER PRIMARY KEY
);
CREATE TABLE tarefa (
  id INTEGER PRIMARY KEY,
  equipe_id INTEGER NOT NULL,
  FOREIGN KEY (equipe_id) REFERENCES equipe(id)
    ON DELETE CASCADE
);

São inseridas as equipes 1 e 2 e as tarefas (10, 1), (11, 1) e (12, 2), nessa ordem, sem outras linhas. Não existem gatilhos nem outras restrições. Executa-se então, com sucesso:

DELETE FROM equipe WHERE id = 1;

As quantidades de linhas que permanecem em equipe e tarefa são, respectivamente,''',
['1 e 3.', '1 e 1.', '2 e 1.', '0 e 0.', '1 e 2.'], 'B',
'DELETE remove a equipe 1. A ação ON DELETE CASCADE remove as linhas da tabela filha que a referenciam: tarefas 10 e 11. A equipe 2 e sua tarefa 12 permanecem. Portanto, sobra uma linha em cada tabela. A cascata não remove pais não selecionados nem apenas uma das filhas do pai excluído.',
['Não atende: manter três tarefas ignoraria a cascata nas duas referências à equipe 1.', 'Atende: permanecem a equipe 2 e a tarefa 12, uma linha em cada tabela.', 'Não atende: a equipe 1 é excluída pelo DELETE; não permanecem duas equipes.', 'Não atende: a equipe 2 e a tarefa 12 não se relacionam à linha removida.', 'Não atende: ambas as tarefas 10 e 11 referenciam a equipe excluída e são removidas.'],
[source('H2 Database — SQL Grammar', 'https://h2database.com/html/grammar.html#referential_constraint', 'Referential Constraint, References Specification e Referential Action: CASCADE apaga as linhas filhas que conflitam com a exclusão da linha referenciada.')],
'H2 Database;', 33, 8, 'Cenário técnico com condições suficientes e cinco pares na ordem expressamente solicitada; aplicação autoral à contagem de linhas após uma ação referencial.')

add('BAN-DS-04-0018', 'Normalização: eliminar dependência transitiva sem perder associação', '''Considere a relação Equipamento(idEquipamento, codModelo, nomeModelo, idSetor), já em primeira forma normal. Sua única chave candidata é idEquipamento. As dependências funcionais não triviais são geradas por:

idEquipamento → codModelo, idSetor
codModelo → nomeModelo

Cada equipamento pertence a um único modelo e a um único setor; modelos diferentes podem ter o mesmo nome. Deseja-se eliminar a repetição do nome de um modelo entre seus equipamentos, mantendo o vínculo de cada equipamento com seu modelo e seu setor.

A decomposição que atende a esse objetivo e coloca as relações resultantes em terceira forma normal, sem introduzir novos atributos, é''',
['Equipamento(idEquipamento, codModelo, idSetor) e Modelo(codModelo, nomeModelo).', 'Equipamento(idEquipamento, nomeModelo, idSetor) e Modelo(codModelo, nomeModelo).', 'Equipamento(idEquipamento, codModelo, nomeModelo) e Lotacao(idEquipamento, idSetor).', 'Equipamento(idEquipamento, idSetor) e Modelo(codModelo, nomeModelo).', 'Equipamento(idEquipamento, codModelo) e Descricao(idEquipamento, nomeModelo, idSetor).'], 'A',
'O nome é determinado por codModelo, que não é chave da relação original; há dependência transitiva idEquipamento → codModelo → nomeModelo. Separar Modelo(codModelo, nomeModelo) guarda o nome uma vez por código. Equipamento conserva a chave, o código do modelo e o setor. A junção por codModelo recompõe os dados; em cada relação resultante, os determinantes relevantes são suas chaves.',
['Atende: separa codModelo → nomeModelo e preserva codModelo e idSetor em cada equipamento.', 'Não atende: remove o código do equipamento; como nomes podem se repetir, o nome não recompõe univocamente o vínculo com um modelo.', 'Não atende: codModelo → nomeModelo continua em Equipamento, repetindo o nome por equipamento.', 'Não atende: não guarda qual código de modelo pertence a cada equipamento.', 'Não atende: continua armazenando nomeModelo por idEquipamento em Descricao; não elimina a repetição do nome entre equipamentos do mesmo modelo.'],
[source('IBM — What is database normalization?', 'https://www.ibm.com/think/topics/database-normalization', 'Seções The significance of dependencies in database normalization e Third normal form and Boyce-Codd Normal Form; dependência transitiva de atributo não chave e separação dos dados dependentes.')],
'normalização;', 32, 8, 'Requisito técnico explícito e cinco propostas comparáveis de organização; aplicação autoral à decomposição de relações.', difficulty='difícil')

add('BAN-DS-05-0011', 'HTML5: inclusão de controles na submissão de formulário', '''Uma página HTML contém o formulário abaixo:

<form action="/cadastro" method="post">
  <input type="text" name="conta" value="17" readonly>
  <input type="text" name="perfil" value="interno" disabled>
  <input type="text" value="observacao">
  <button type="submit">Enviar</button>
</form>

O usuário aciona Enviar. Não há JavaScript, outros controles nem alterações nos valores. Considerando os pares nome/valor construídos para essa submissão segundo as regras HTML, é incluído''',
['conta=17 e perfil=interno, apenas.', 'perfil=interno, apenas.', 'conta=17 e text=observacao, apenas.', 'conta=17, perfil=interno e text=observacao.', 'conta=17, apenas.'], 'E',
'O controle conta tem name, valor e está habilitado; readonly impede edição pelo usuário, mas não o exclui da lista de submissão. O controle perfil é excluído por disabled. O terceiro input não tem name e não produz par. O botão também não tem name. Assim, somente conta=17 é incluído.',
['Não atende: disabled exclui perfil da construção dos pares de submissão.', 'Não atende: exclui conta indevidamente e inclui o controle desabilitado.', 'Não atende: o tipo text não substitui o atributo name ausente no terceiro input.', 'Não atende: inclui um controle desabilitado e inventa o nome text para outro.', 'Atende: conta é o único controle nomeado e habilitado que gera um par no formulário apresentado.'],
[source('WHATWG — HTML Standard: Form control infrastructure', 'https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#constructing-the-entry-list', 'Seção 4.10.22.4 Constructing the entry list: exclusão de controles disabled e sem name; seção 4.10.19.5 para disabled.')],
'HTML5, CSS3, Bootstrap 5, JavaScript, TypeScript, Python e .NET;', 43, 10, 'Fragmento textual completo e cinco alternativas de representação de dados; aplicação autoral aos pares produzidos pela submissão de formulário.')

add('BAN-DS-05-0012', 'Bootstrap 5: quantidade de colunas por linha em breakpoints', '''Uma página utiliza o CSS padrão do Bootstrap 5.3, sem personalização de breakpoints ou outras regras que alterem o grid. Uma única row possui três elementos, todos com a mesma combinação de classes:

<div class="container">
  <div class="row">
    <div class="col-12 col-md-6 col-lg-4">Primeiro</div>
    <div class="col-12 col-md-6 col-lg-4">Segundo</div>
    <div class="col-12 col-md-6 col-lg-4">Terceiro</div>
  </div>
</div>

Para larguras de viewport de 767 px, 800 px e 1000 px, a quantidade máxima desses elementos que cabe na mesma linha do grid é, respectivamente,''',
['1, 1 e 2.', '1, 2 e 3.', '2, 2 e 3.', '1, 3 e 3.', '3, 2 e 1.'], 'B',
'O grid padrão possui 12 colunas. A 767 px, md ainda não se aplica e col-12 ocupa a linha inteira: cabe um elemento. A 800 px, md já se aplica (mínimo 768 px), mas lg ainda não: col-md-6 permite dois. A 1000 px, lg se aplica (mínimo 992 px), e col-lg-4 permite três. O breakpoint considera a viewport, não a largura interna do container.',
['Não atende: a 800 px md já está ativo, e a 1000 px lg já permite três elementos.', 'Atende: as larguras utilizadas correspondem a 12, 6 e 4 das 12 colunas por elemento.', 'Não atende: a 767 px col-12 mantém apenas um elemento por linha.', 'Não atende: a 800 px col-md-6 ocupa metade da linha e permite dois, não três.', 'Não atende: inverte a progressão; as classes reduzem a fração ocupada quando md e lg passam a valer.'],
[source('Bootstrap 5.3 — Grid system', 'https://getbootstrap.com/docs/5.3/layout/grid/', 'How it works, Grid options e Responsive classes; grid de 12 colunas, md a partir de 768 px e lg a partir de 992 px.')],
'desenvolvimento responsivo (mobile-first);', 33, 8, 'Condições de um cenário técnico, ordem de correspondência explícita e cinco combinações de valores; aplicação autoral aos três tamanhos de viewport.')

add('BAN-DS-05-0013', 'Node.js: tratamento de rejeição de leitura assíncrona', '''Um programa executado como módulo ECMAScript no Node.js 22 contém:

import { readFile } from 'node:fs/promises';

async function carregar() {
  try {
    const texto = await readFile('config-inexistente.txt', 'utf8');
    return texto.trim();
  } catch (erro) {
    if (erro.code === 'ENOENT') return 'padrao';
    throw erro;
  }
}

console.log(await carregar());

Na execução considerada, readFile rejeita sua Promise com um erro cujo code é ENOENT, e não ocorre outro erro. Nessas condições, o programa''',
['exibe undefined, porque o catch impede que carregar produza um valor.', 'exibe um objeto Promise, porque funções async não permitem obter o valor com await.', 'exibe padrao, porque a rejeição é tratada e carregar retorna esse texto.', 'encerra com rejeição não tratada, porque erros de leitura não alcançam catch.', 'exibe uma linha vazia, porque a rejeição faz readFile retornar uma string vazia.'], 'C',
'await aguarda a Promise de readFile. A rejeição transfere o fluxo para catch. Como code é ENOENT, o return produz padrao e evita throw erro. Por ser async, carregar devolve uma Promise cumprida com esse texto. O await externo obtém o texto, que console.log exibe. A instrução texto.trim() não é executada.',
['Não atende: o return dentro de catch fornece padrao como resultado da função async.', 'Não atende: o await externo obtém o valor de cumprimento da Promise, em vez de exibir a própria Promise.', 'Atende: o ramo ENOENT retorna padrao, e o await externo entrega esse valor a console.log.', 'Não atende: a operação é aguardada dentro de try, permitindo que catch trate sua rejeição.', 'Não atende: rejeição não equivale a cumprimento com string vazia; o valor exibido vem do return de catch.'],
[source('Node.js 22 — File system', 'https://nodejs.org/docs/latest-v22.x/api/fs.html', 'Promise example, Promises API e fsPromises.readFile(path[, options]); retorno de Promise e exemplo de await dentro de try/catch.')],
'frameworks JavaScript (React, React Native, Angular, Vue.js ou equivalentes) e ambiente de execução Node.js;', 43, 10, 'Fragmento de código completo com contexto de execução e cinco alternativas para seu comportamento; aplicação autoral à rejeição de uma operação assíncrona do Node.js.')

add('BAN-DS-05-0014', 'WCAG 2.2: associação explícita entre rótulo visível e campo', '''Ao revisar um formulário segundo as WCAG 2.2, uma Analista deve fornecer o rótulo visível Agência e associá-lo explicitamente a um único campo de texto por meio do elemento label e de seu atributo for. Os IDs são únicos na página e não há JavaScript ou atributos ARIA adicionais.

O fragmento que estabelece corretamente essa associação é''',
['<label for="agencia">Agência</label><input type="text" id="agencia" name="agencia">', '<label for="numero">Agência</label><input type="text" id="agencia" name="numero">', '<label id="agencia">Agência</label><input type="text" id="numero" name="agencia">', '<label name="agencia">Agência</label><input type="text" id="agencia" name="agencia">', '<label for="agencia">Agência</label><input type="text" name="agencia" title="Agência">'], 'A',
'Na associação explícita, for do label deve corresponder exatamente ao id do controle. Isso ocorre em A, com agencia em ambos. name identifica dados de submissão, não substitui id nessa relação. A questão verifica essa técnica e o fornecimento do rótulo; não afirma que o fragmento sozinho certifique toda a conformidade WCAG 2.2.',
['Atende: for="agencia" aponta para o input cujo id é agencia, com rótulo visível.', 'Não atende: for="numero" não corresponde ao id agencia; name="numero" não cria a associação.', 'Não atende: um id no próprio label não estabelece a referência for ao campo.', 'Não atende: name no label não tem a função de for e não associa o rótulo ao input.', 'Não atende: o input não tem id agencia; name e title não satisfazem a associação explícita pedida.'],
[source('W3C — WCAG 2.2', 'https://www.w3.org/TR/WCAG22/#labels-or-instructions', 'Critério de sucesso 3.3.2 Labels or Instructions, nível A: rótulos ou instruções para conteúdo que requer entrada de dados.'), source('W3C WAI — Labeling Controls', 'https://www.w3.org/WAI/tutorials/forms/labels/', 'Associating labels explicitly; correspondência exata entre for do label e id do controle.')],
'usabilidade, experiência do usuário (UX) e acessibilidade digital conforme WCAG versões 2.1/2.2 e ABNT NBR 17225:2025;', 44, 10, 'Requisito de interface seguido de cinco fragmentos de sintaxe comparáveis; aplicação autoral ao relacionamento entre elementos HTML.')

add('BAN-DS-05-0015', 'XML: namespace padrão de elementos e atributo sem prefixo', '''Considere o documento XML, interpretado segundo Namespaces in XML 1.0:

<p:registro xmlns:p="urn:cadastro" xmlns="urn:controle" codigo="7">
  <item p:codigo="9"/>
</p:registro>

O namespace do elemento item e o namespace do atributo codigo="7" são, respectivamente,''',
['urn:cadastro e urn:cadastro.', 'urn:controle e urn:controle.', 'nenhum e urn:controle.', 'urn:controle e nenhum.', 'urn:cadastro e nenhum.'], 'D',
'O namespace padrão urn:controle alcança o elemento item, que não tem prefixo. Ele não se aplica diretamente a atributos sem prefixo; por isso codigo="7" não pertence a namespace. O prefixo p vincula registro e p:codigo a urn:cadastro, mas não muda o namespace de item nem do atributo codigo sem prefixo.',
['Não atende: atribui o namespace do prefixo p a nomes que não usam esse prefixo.', 'Não atende: o namespace padrão aplica-se a item, mas não ao atributo codigo sem prefixo.', 'Não atende: item está no escopo do namespace padrão, e codigo sem prefixo não o herda.', 'Atende: item usa urn:controle, enquanto codigo="7" é um atributo sem namespace.', 'Não atende: o elemento item não possui p e usa o namespace padrão urn:controle.'],
[source('W3C — Namespaces in XML 1.0, Third Edition', 'https://www.w3.org/TR/xml-names/', 'Seções 6.1 Namespace Scoping e 6.2 Namespace Defaulting; nome expandido de elementos e atributos e ausência de namespace em atributo sem prefixo.')],
'XML: criação, declaração, definição de elementos e atributos, e XML Schema;', 33, 8, 'Dois componentes de um fragmento técnico perguntados em ordem fixa, com cinco pares de alternativas; aplicação autoral a namespaces XML.')

add('BAN-DS-06-0009', 'DDD: raiz de agregado como fronteira de invariantes', '''Em um modelo DDD, Pedido é a raiz de um agregado que contém seus Itens. A soma das quantidades dos itens não pode exceder o limite definido no Pedido, e essa regra deve permanecer satisfeita após toda alteração concluída. Os itens não são compartilhados com outros agregados. A equipe deseja impedir que qualquer cliente do modelo contorne a verificação, inclusive ao alterar um item existente.

A organização coerente com essa responsabilidade do agregado é''',
['Manter a coleção mutável pública e validar o limite apenas na tela que envia cada alteração ao servidor.', 'Encapsular os itens e alterar suas quantidades por operações do Pedido que preservem o limite do agregado.', 'Permitir alteração direta de qualquer Item e conferir o limite ao carregar novamente o Pedido do banco.', 'Delegar a regra ao relatório de conferência, que sinaliza pedidos excedidos depois do fechamento diário.', 'Gravar cada Item independentemente e ajustar o total em um consumidor de eventos executado posteriormente.'], 'B',
'A regra cruza o estado dos itens e do Pedido e foi exigida após cada alteração concluída. A raiz deve controlar as operações que modificam esse estado, sem expor uma via de mutação que a ignore. Validar apenas a interface ou detectar posteriormente admite estados inválidos por outros clientes do modelo. A estratégia não exige que toda regra de qualquer sistema fique em uma única entidade; aplica-se à fronteira declarada deste agregado.',
['Não atende: clientes podem modificar a coleção pública sem passar pela validação da tela.', 'Atende: as operações da raiz controlam a mudança e preservam a invariante envolvendo os itens.', 'Não atende: a alteração já pode concluir em estado inválido; conferir apenas na próxima carga não impede isso.', 'Não atende: detecção diária permite violar o limite durante o intervalo, contrariando o requisito imediato.', 'Não atende: o ajuste posterior admite temporariamente um agregado inválido após a gravação independente.'],
[source('Microsoft — Design validations in the domain model layer', 'https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/domain-model-layer-validations', 'Introdução e Implement validations in the domain model layer; responsabilidade do agregado, especialmente da raiz, de preservar invariantes em mudanças de estado.')],
'padrões arquiteturais MVC, DDD (Domain-Driven Design), arquitetura hexagonal e arquiteturas cloud-native;', 32, 8)

add('BAN-DS-06-0010', 'Mensageria: reentrega e efeito idempotente com consumidores concorrentes', '''Três instâncias de um serviço consomem uma mesma fila de comandos de lançamento. A fila utiliza entrega pelo menos uma vez: um comando pode reaparecer se não houver confirmação de consumo. Cada comando possui identificador estável e deve causar um único lançamento no banco compartilhado. O lançamento e o registro dos identificadores processados podem participar da mesma transação nesse banco.

Uma instância confirma a transação do lançamento e falha antes de confirmar o consumo. O mesmo comando é entregue a outra instância.

Para impedir um segundo lançamento nesse cenário, preservando a possibilidade de reentrega, a aplicação deve''',
['confirmar o consumo antes de iniciar a transação e repetir o lançamento quando o identificador reaparecer.', 'guardar os identificadores somente na memória de cada instância e consultar a memória do consumidor atual.', 'reduzir o conjunto a um consumidor e executar de novo cada comando que a fila entregar a essa instância.', 'registrar o identificador em uma transação e efetuar o lançamento em outra, sem vínculo atômico entre elas.', 'registrar o identificador com unicidade e efetuar o lançamento na mesma transação, tratando repetições sem novo efeito.'], 'E',
'A reentrega não pode ser descartada apenas pela distribuição entre consumidores. A aplicação precisa reconhecer o mesmo identificador no estado compartilhado. A unicidade impede processamentos concorrentes do mesmo comando; a transação une o registro e o lançamento, evitando registrar um comando sem seu efeito ou produzir o efeito sem registrar a deduplicação. Na reentrega descrita, o identificador já está confirmado e o consumidor não realiza outro lançamento.',
['Não atende: confirmar antes cria risco de perda caso a transação falhe; repetir o lançamento não deduplica.', 'Não atende: a instância seguinte não possui necessariamente o registro que estava na memória da anterior.', 'Não atende: um único consumidor também pode falhar após o commit e receber novamente o comando.', 'Não atende: uma falha entre as duas transações pode deixar identificador sem lançamento ou lançamento sem proteção equivalente.', 'Atende: o estado durável compartilhado reconhece a repetição e a atomicidade vincula deduplicação ao efeito.'],
[source('Microsoft — Competing Consumers pattern', 'https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers', 'Problems and considerations, Service resiliency requirements e Message ordering; processamento idempotente frente a repetição e consumidores concorrentes.'), source("Amazon Builders’ Library — Making retries safe with idempotent APIs", 'https://aws.amazon.com/builders-library/making-retries-safe-with-idempotent-APIs/', 'Reducing client complexity with idempotent API design; identificador de solicitação e operação ACID que combina seu registro com as mutações do efeito.')],
'arquiteturas orientadas a eventos, filas e mensageria;', 32, 8, difficulty='difícil')

add('BAN-DS-06-0011', 'Arquitetura multicamadas: dependências em camadas fechadas', '''Uma aplicação adota explicitamente três camadas lógicas fechadas, nesta ordem de cima para baixo: Apresentação, Negócio e Acesso a Dados. Nesse projeto, uma camada só pode chamar diretamente a camada imediatamente inferior. A camada de Negócio aplica as regras antes de solicitar a persistência. Não há exceções a essa política de dependências.

Ao implementar a inclusão de um cadastro solicitada pela interface, o fluxo de chamadas diretas que respeita a organização estabelecida é''',
['Apresentação → Acesso a Dados → Negócio.', 'Negócio → Apresentação → Acesso a Dados.', 'Apresentação → Acesso a Dados, com a regra de negócio na interface.', 'Apresentação → Negócio → Acesso a Dados.', 'Acesso a Dados → Negócio → Apresentação.'], 'D',
'A política é de camadas fechadas: cada chamada desce somente para a camada vizinha. A interface inicia em Apresentação, que chama Negócio; após aplicar as regras, Negócio chama Acesso a Dados. A questão não generaliza essa política para toda arquitetura em camadas: camadas abertas admitem saltos, mas foram excluídas do cenário.',
['Não atende: Apresentação salta Negócio, e a chamada de Acesso a Dados para Negócio sobe a ordem definida.', 'Não atende: Negócio chama uma camada superior e o acesso posterior pula a camada intermediária.', 'Não atende: pula Negócio e transfere sua regra para a interface, contrariando as duas restrições do projeto.', 'Atende: cada chamada desce uma camada e a regra é aplicada antes da persistência.', 'Não atende: a sequência sobe as camadas e não parte da interface solicitante.'],
[source('Microsoft — N-tier architecture style', 'https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/n-tier', 'Closed layer architecture e Open layer architecture; diferença entre camadas lógicas e tiers físicos, chamadas apenas à camada imediatamente inferior no modelo fechado.')],
'arquiteturas multicamadas, cliente-servidor e objetos distribuídos;', 50, 11, 'Cenário que delimita responsabilidades arquiteturais e pede a camada ou organização correspondente; a questão autoral explicita três camadas fechadas e compara fluxos.')

add('BAN-DS-06-0012', 'Microsserviços: compensação após transações locais confirmadas', '''Um processo distribuído possui duas etapas, coordenadas por uma saga:

1. Reservas confirma em seu banco uma reserva de limite.
2. Ordens tenta registrar a solicitação em seu próprio banco, mas essa etapa falha definitivamente sem registrar a ordem.

Cada serviço controla apenas a própria transação local; não há transação global, e a reserva confirmada não pode ser desfeita por ROLLBACK remoto. O negócio determina que uma solicitação sem ordem não pode manter o limite reservado.

Nesse caso, a atuação compatível com a saga é''',
['enviar ROLLBACK ao banco de Ordens para cancelar também o commit já realizado no banco de Reservas.', 'considerar a saga concluída com sucesso, pois a confirmação da primeira etapa torna dispensável a segunda.', 'solicitar a Reservas uma operação compensatória que libere o limite e acompanhar sua conclusão.', 'apagar o registro de falha do coordenador para que a reserva existente seja convertida em uma ordem.', 'transferir a reserva para o banco de Ordens, convertendo as duas transações locais em uma única transação retroativa.'], 'C',
'A primeira transação já foi confirmada em outro serviço. A saga não a desfaz por rollback global: aciona uma nova operação de negócio compensatória no serviço Reservas para liberar o limite. É necessário acompanhar e, conforme a política operacional, retomar a compensação se ocorrer falha transitória. A ordem inexistente e o requisito de liberação impedem considerar o processo bem-sucedido.',
['Não atende: o cenário exclui uma transação global, e o rollback local de Ordens não cancela um commit em Reservas.', 'Não atende: a falha definitiva deixa uma reserva sem ordem, estado proibido pelo requisito de negócio.', 'Atende: a compensação é uma nova operação local que reverte o efeito de negócio da reserva e precisa ser concluída.', 'Não atende: apagar o registro não registra a ordem nem libera o limite reservado.', 'Não atende: mover dados não transforma retroativamente commits independentes em uma transação atômica global.'],
[source('Microsoft — Saga distributed transactions pattern', 'https://learn.microsoft.com/en-us/azure/architecture/patterns/saga', 'Solution, compensating transactions e Problems and considerations: transações locais confirmadas, compensação por outra operação e possibilidade de falha da compensação.')],
'arquiteturas orientadas a serviços e a microsserviços em ambientes institucionais.', 32, 8)

def render_public(q):
    return f"ID: {q['id']}\nVersão: {q['versao']}\nMatéria: {q['materia']}\nTópico: {q['topico']}\n\nENUNCIADO\n{q['enunciado']}\n\n" + '\n'.join(f'{k}) {q["alternativas"][k]}' for k in LETTERS) + '\n'

def render_key(q):
    lines=[f"ID: {q['id']}", f"Versão: {q['versao']}", f"Gabarito proposto: {q['gabarito']}", 'O que o comando pede: identificar a alternativa que atende ao cenário e ao comando explicitados.', '', 'RESOLUÇÃO', q['resolucao'], '', 'ANÁLISE INDIVIDUAL DAS ALTERNATIVAS']
    lines.extend(f'{k}) {q["justificativas"][k]}' for k in LETTERS)
    lines.extend(['', 'FONTES TÉCNICAS CONSULTADAS'])
    for s in q['fontes']:
        if s['titulo'].startswith('FCC'): continue
        lines.append('- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador'])
    lines.extend(['', 'REFERÊNCIAS REAIS DE ESTILO FCC'])
    for s in q['referenciasEstilo']:
        lines.extend(['- Órgão, cargo e ano: '+s['orgao']+'; '+s['cargo']+'; '+str(s['ano']), f"- Caderno, questão e página: {s['caderno']}; questão {s['questao']}; página {s['pagina']}.", '- Origem verificável: '+s['origem'], '- Característica observada e aplicação nesta questão autoral: '+s['caracteristicaAplicada'], '- Limites da referência: '+s['limites']])
    lines.extend(['', 'VERIFICAÇÕES REALIZADAS', *q['verificacoes'], '', 'PENDÊNCIAS', 'Nenhuma. Elaboração concluída; aguarda auditorias de conformidade.'])
    return '\n'.join(lines)+'\n'

assert len(QUESTIONS) == 15
assert set(q['id'] for q in QUESTIONS) == set(q['id'] for q in PLAN['questoes'] if q['codigo'] in ['04','05','06'])
returns=[]
for q in QUESTIONS:
    task=next(t for t in PLAN['questoes'] if t['id']==q['id'])
    prof=next(t for t in PLAN['elaboradores'] if t['codigo']==task['codigo'])
    directory=ROOT/task['pasta']
    assert not directory.exists(), f'Questão já existe: {directory}'
    version=directory/q['versao']
    version.mkdir(parents=True)
    public_path=version/'questao.txt'
    key_path=version/'gabarito-comentado.txt'
    public_path.write_text(render_public(q),encoding='utf-8')
    key_path.write_text(render_key(q),encoding='utf-8')
    control=f"ID: {q['id']}\nMatéria: {task['codigo']} - {q['materia']}\nArquivo do elaborador: {prof['perfil']}\nTópico do conteúdo: {q['escopoBase']}\nObjetivo da questão: {q['topico']}\nTarefa de origem: SIM-003; plano.json; {task['topicoAtribuido']}\nResponsável pela elaboração: {AUTHOR}\nDificuldade estimada: {q['dificuldadeEstimada']}\nEstado: PENDENTE_AUDITORIA\nVersão atual completa: v01\nVersão em elaboração: nenhuma\nEnunciado atual: {public_path.relative_to(ROOT).as_posix()}\nGabarito atual: {key_path.relative_to(ROOT).as_posix()}\nPendências: nenhuma de elaboração; aguardando os três auditores de conformidade.\nHistórico:\n- 2026-11-30 | v01 | Elaboração concluída por {AUTHOR}; conferência documental e analítica; enviada para auditoria.\n"
    (directory/'controle.txt').write_text(control,encoding='utf-8')
    returns.append({'simulado':'SIM-003','responsavel':AUTHOR,'papel':'ELABORADOR','questao':q['id'],'versao':q['versao'],'resultado':'ELABORACAO_CONCLUIDA','controle':(directory/'controle.txt').relative_to(ROOT).as_posix(),'enunciado':public_path.relative_to(ROOT).as_posix(),'gabaritoComentado':key_path.relative_to(ROOT).as_posix(),'pendencias':'nenhuma de elaboração; aguarda auditoria'})
for code in ['04','05','06']:
    d={'elaborador':code,'responsavel':AUTHOR,'questoes':[{k:v for k,v in q.items() if k!='escopoBase'} for q in QUESTIONS if q['id'].split('-')[2]==code]}
    (BASE/'entregas'/f'{code}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'retornos-elab-b.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'responsavel':AUTHOR,'elaboradas':len(returns),'versoes':{'v01':len(returns)},'retornos':(BASE/'retornos-elab-b.json').relative_to(ROOT).as_posix()},ensure_ascii=True))
