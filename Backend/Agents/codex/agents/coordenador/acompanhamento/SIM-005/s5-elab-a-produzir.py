"""Lote A autoral do SIM-005, elaborado por /root/s5_elab_a em 01/12/2026."""
from pathlib import Path
from collections import Counter
import json
import sys

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[6]
OWNER = '/root/s5_elab_a'
DATE = '2026-12-01'
PLAN = json.loads((BASE/'plano.json').read_text(encoding='utf-8-sig'))
TASKS = {t['codigo']: t for t in PLAN['elaboradores'] if t['responsavel'] == OWNER}
RECORDS = {q['id']: q for q in PLAN['questoes'] if q['responsavel'] == OWNER}
CONTENT = 'Backend/Agents/conteudo/materia/conhecimentos-especificos-desenvolvimento-de-sistemas.txt'
FCC_TXT = 'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
FCC_URL = 'https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf'
ENGLISH_URL = 'https://www.qconcursos.com/questoes-de-concursos/provas/fcc-2009-trt-7-regiao-ce-analista-judiciario-tecnologia-da-informacao/questoes?discipline_ids%5B%5D=16'
Q = []
DETAILS = {}


def source(title, url, locator):
    return {'titulo': title, 'url': url, 'localizador': locator + ' Consulta efetiva em 2026-12-01.'}


def fcc(number, page, application):
    return {'orgao':'Tribunal Regional do Trabalho da 4ª Região',
            'cargo':'Analista Judiciário — Área Apoio Especializado — Tecnologia da Informação',
            'ano':2022, 'caderno':'A14, Tipo 001', 'questao':number, 'pagina':page,
            'origem':f'{FCC_TXT}, seção === PAGINA {page} ===; PDF {FCC_URL}; cópia secundária identificada em Backend/Agents/conteudo/referencias-fcc/fontes.json.',
            'caracteristicaAplicada':application,
            'limites':'Exemplo efetivamente lido para construção editorial; não é fonte técnica da solução nem evidência de frequência de formatos.'}


def english_ref(identifier, application):
    return {'orgao':'Tribunal Regional do Trabalho da 7ª Região',
            'cargo':'Analista Judiciário — Tecnologia da Informação', 'ano':2009,
            'caderno':'tipo original não obtido',
            'questao':identifier + ', identificador do acervo; numeração original não obtida',
            'pagina':'paginação original não obtida',
            'origem':ENGLISH_URL+'; nota Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt; texto associado visualmente lido em Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/auditoria/v01/referencia-ingles-trt7-2009.jpg.',
            'caracteristicaAplicada':application,
            'limites':'Consulta direta ao acervo secundário Qconcursos. O texto e as alternativas aqui são autorais. Caderno e página originais indisponíveis, sem inferência de frequência atual.'}


def add(qid, statement, options, key, resolution, comments, sources, ref, base_topic, objective, difficulty='média', verification=None):
    record = RECORDS[qid]
    assert len(options) == len(comments) == 5 and len(set(options)) == 5
    delim = {'titulo':'Conteúdo programático local — Conhecimentos específicos de Desenvolvimento de Sistemas',
             'arquivo':CONTENT, 'localizador':CONTENT+'; '+base_topic+' Delimitação do escopo.'}
    style = {'titulo':f"FCC — {ref['orgao']} — {ref['ano']} — referência editorial",
             'url':FCC_URL if ref['ano']==2022 else ENGLISH_URL,
             'localizador':ref['origem']+f" Questão {ref['questao']}; página {ref['pagina']}. "+ref['caracteristicaAplicada']+' Consulta efetiva em 2026-12-01.'}
    if ref['ano'] == 2022:
        style['arquivo'] = FCC_TXT
    checks = ['Documental: fontes primárias efetivamente consultadas nos localizadores informados.',
              'Analítica: cinco alternativas examinadas nas condições declaradas; uma resposta atende ao comando.',
              'Editorial: referência FCC identificada efetivamente lida; texto autoral; objetivo comparado às questões anteriores do SIM-001 ao SIM-004.',
              verification or 'Não houve execução de programa ou simulação desta questão; conferência documental e analítica.']
    q = {'id':qid, 'numero':record['numero'], 'materia':record['materia'], 'topico':record['topicoAtribuido'],
         'versao':'v01', 'enunciado':statement.strip(), 'alternativas':dict(zip('ABCDE',options)),
         'gabarito':key, 'justificativas':dict(zip('ABCDE',comments)), 'resolucao':resolution,
         'fontes':sources+[delim,style], 'referenciasEstilo':[ref], 'autor':OWNER,
         'dificuldadeEstimada':difficulty, 'verificacoes':checks}
    Q.append(q)
    DETAILS[qid] = {'comando':objective, 'trecho':base_topic, 'tecnicas':sources+[delim]}


add('BAN-DS-01-0017',
'''Durante uma Sprint, o Product Owner e os Developers detalham e dividem itens do Product Backlog que poderão ser selecionados no planejamento seguinte. Um integrante propõe interromper essa atividade, alegando que o Scrum Guide 2020 exige realizá-la como evento formal entre duas Sprints.

De acordo com o Guia, a equipe deve considerar que''',
['o refinamento é um evento que sucede a Sprint Review e antecede a Sprint Retrospective.',
 'o refinamento transfere ao Scrum Master a responsabilidade por selecionar os itens da próxima Sprint.',
 'o detalhamento durante a Sprint exige cancelar a Sprint atual para preservar a ordenação do backlog.',
 'o refinamento é uma atividade contínua, e os Developers selecionam itens em discussão com o Product Owner no Sprint Planning.',
 'o detalhamento substitui o Sprint Planning quando os itens já têm tamanho suficiente para uma Sprint.'],
'D',
'O refinamento torna itens do Product Backlog mais precisos e pode ocorrer ao longo da Sprint; não é um evento formal adicional entre Sprints. No Sprint Planning, os Developers discutem com o Product Owner e selecionam os itens para a Sprint. Portanto, a atividade descrita pode continuar e não substitui o planejamento.',
['Não atende: inventa uma posição obrigatória para um evento que o Guia não define.',
 'Não atende: a seleção para a Sprint não passa ao Scrum Master por causa do refinamento.',
 'Não atende: detalhar itens futuros não exige cancelar a Sprint em andamento.',
 'Atende: diferencia o detalhamento contínuo da seleção de itens no planejamento.',
 'Não atende: itens mais precisos continuam sujeitos ao Sprint Planning.'],
[source('Schwaber e Sutherland — The Scrum Guide, novembro de 2020','https://scrumguides.org/scrum-guide.html','Seções The Sprint, Sprint Planning — Topic Two: What can be Done this Sprint?, e Product Backlog; refinamento contínuo e seleção de itens pelos Developers com o Product Owner.')],
fcc(32,8,'Cinco afirmações paralelas sobre um mecanismo após contextualização técnica; aplicado à relação entre duas atividades do Scrum.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — métodos ágeis (Scrum, Kanban, XP e similares);',
 'Distinguir o refinamento contínuo da seleção de itens no Sprint Planning.')

add('BAN-DS-01-0018',
'''Um analista modela casos de uso segundo a UML 2.5. Em Solicitar limite, o comportamento Validar identidade será obrigatoriamente reutilizado. O caso Solicitar limite é completo sem Notificar representante, cujo comportamento será inserido somente quando existir representante cadastrado, em um ponto de extensão definido no caso base.

Indicando cada relação por origem → destino, a modelagem adequada utiliza''',
['include: Validar identidade → Solicitar limite; extend: Solicitar limite → Notificar representante.',
 'include: Solicitar limite → Validar identidade; extend: Notificar representante → Solicitar limite.',
 'extend: Solicitar limite → Validar identidade; include: Notificar representante → Solicitar limite.',
 'include: Solicitar limite → Validar identidade; extend: Solicitar limite → Notificar representante.',
 'extend: Validar identidade → Solicitar limite; include: Solicitar limite → Notificar representante.'],
'B',
'O comportamento reutilizado integra o caso que o inclui: include parte de Solicitar limite e aponta para Validar identidade. Já Notificar representante acrescenta comportamento condicional ao caso base completo: extend parte da extensão e aponta para Solicitar limite.',
['Não atende: inverte tanto a origem de include quanto a de extend.',
 'Atende: a inclusão aponta para Validar identidade, e a extensão aponta para o caso base Solicitar limite.',
 'Não atende: troca os papéis de inclusão e extensão nos dois comportamentos.',
 'Não atende: a inclusão está adequada, mas a extensão deve partir de Notificar representante.',
 'Não atende: troca as relações de reutilização obrigatória e de acréscimo condicional.'],
[source('OMG — Unified Modeling Language 2.5, formal/2015-03-01','https://www.omg.org/spec/UML/2.5/PDF','Seções 18.1.3.2 Extends e 18.1.3.3 Includes, páginas impressas 638–639, páginas 680–681 do PDF; semântica e direção das relações.')],
fcc(33,8,'Cenário de trabalho de analista que exige associar corretamente dois elementos técnicos; aplicado a duas relações e às respectivas direções.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — UML 2.5;',
 'Associar reutilização obrigatória e acréscimo condicional às relações include/extend e suas direções.')

add('BAN-DS-01-0019',
'''O requisito de uma API estabelece: sob a carga de 300 usuários simultâneos e no ambiente de homologação definido no plano, pelo menos 95% das consultas devem terminar em até 2 segundos, medidos do envio ao recebimento da resposta pelo cliente de teste.

Em um ensaio nessas condições, foram concluídas 1.000 consultas: 940 em até 2 segundos, 45 em mais de 2 até 3 segundos e 15 em mais de 3 segundos. Não houve erro ou consulta sem resposta. Com base nesses dados, a avaliação correta é que o requisito''',
['foi atendido, pois todas as consultas foram concluídas sem erro de execução.',
 'foi atendido, pois 98,5% das consultas terminaram em até 3 segundos.',
 'não pode ser avaliado, pois requisitos de desempenho não admitem critérios numéricos.',
 'foi atendido, pois somente 1,5% das consultas levaram mais de 3 segundos.',
 'não foi atendido, pois 94% das consultas terminaram no prazo de 2 segundos.'],
'E',
'O critério verificável combina carga, ambiente, pontos de medição, prazo e proporção mínima. A proporção no prazo é 940/1.000 = 94%, inferior aos 95% exigidos. Concluir sem erros ou em até 3 segundos não satisfaz o limite declarado de 2 segundos.',
['Não atende: ausência de erros não substitui o limite de tempo e de proporção.',
 'Não atende: usa a proporção no prazo de 3 segundos, diferente do exigido.',
 'Não atende: desempenho pode ser especificado por condições e limiares verificáveis.',
 'Não atende: mede a cauda acima de 3 segundos e ignora as 45 consultas que também excederam 2 segundos.',
 'Atende: compara a proporção relevante de 94% com a meta mínima de 95%.'],
[source('NASA — Systems Engineering Handbook, Appendix C: How to Write a Good Requirement','https://www.nasa.gov/reference/appendix-c-how-to-write-a-good-requirement/','C.4, Performance e Verifiability/Testability; requisitos de desempenho e critérios verificáveis. Os números, o cenário e os cálculos são autorais.')],
fcc(43,10,'Dados completos seguidos de alternativas para sua interpretação correta; aplicado a um ensaio e ao critério de desempenho explicitado.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — engenharia de requisitos;',
 'Avaliar o atendimento de um requisito não funcional com proporção e prazo definidos.')

add('BAN-DS-01-0020',
'''Uma equipe adota Extreme Programming (XP). Dois desenvolvedores trabalham na mesma tarefa e estação, alternando quem escreve o código e quem examina sua direção e implicações. Além disso, qualquer integrante pode corrigir um arquivo necessário à tarefa, observando os testes e as convenções da equipe, mesmo que outro integrante o tenha criado.

As práticas descritas são, respectivamente,''',
['programação em pares e integração contínua.',
 'revisão posterior de código e propriedade individual.',
 'programação em pares e propriedade coletiva do código.',
 'planejamento de iteração e propriedade coletiva do código.',
 'revisão posterior de código e integração contínua.'],
'C',
'O trabalho simultâneo e colaborativo de dois programadores na mesma tarefa, com alternância de papéis, caracteriza programação em pares. A possibilidade de integrantes alterarem o código necessário ao trabalho, sem exclusividade do autor original, caracteriza propriedade coletiva. Testes e convenções continuam a orientar as alterações.',
['Não atende: a primeira prática está adequada; a segunda descrição trata de quem pode alterar o código, não da frequência de integração.',
 'Não atende: o exame ocorre durante o trabalho conjunto e os arquivos não são exclusivos de um autor.',
 'Atende: associa a colaboração simultânea à programação em pares e a responsabilidade compartilhada à propriedade coletiva.',
 'Não atende: alternar papéis na implementação não descreve planejamento da iteração.',
 'Não atende: substitui o trabalho simultâneo por revisão posterior e confunde permissão de mudança com integração.'],
[source('Agile Alliance — Pair Programming','https://agilealliance.org/glossary/pair-programming/','What is Pair Programming?; trabalho compartilhado, driver/navigator e alternância de papéis.'),
 source('Agile Alliance — Collective Ownership','https://agilealliance.org/glossary/collective-ownership/','What is Collective Ownership?, Expected Benefits e Origins; alteração de arquivos pelos integrantes e papel dos testes/convenções em XP.')],
fcc(33,8,'Associação de duas descrições técnicas a dois conceitos, com cinco pares de respostas; aplicado às práticas de XP.'),
'PROCESSO DE DESENVOLVIMENTO DE SOFTWARE — métodos ágeis (Scrum, Kanban, XP e similares);',
 'Identificar as duas práticas de XP a partir de comportamentos da equipe.')

add('BAN-DS-02-0013',
'''Uma instituição empregava um desenho de governança de informação e tecnologia baseado no COBIT 2019. Após passar a ofertar um serviço digital sujeito a exigências adicionais de conformidade, alterou sua estratégia e o papel da TI no negócio. Um gestor propõe manter as mesmas prioridades e os mesmos níveis-alvo de capacidade porque o modelo de referência continua sendo o COBIT 2019.

Em relação aos fatores de desenho, a orientação adequada é''',
['reexaminar o desenho diante do contexto alterado, ajustando prioridades e níveis-alvo conforme os fatores aplicáveis.',
 'manter as prioridades anteriores e alterar somente os nomes dos objetivos para refletir o novo serviço.',
 'substituir a análise dos fatores pela adoção de um mesmo nível-alvo para todos os objetivos do modelo.',
 'transferir a definição das prioridades ao fornecedor, pois requisitos de conformidade ficam fora do desenho.',
 'preservar o desenho inicial até que seja publicada outra edição do COBIT, independentemente da estratégia.'],
'A',
'No COBIT 2019, o modelo de referência serve de ponto de partida para um desenho adaptado. Mudanças na estratégia, na função da TI e nas exigências de conformidade justificam reavaliar os fatores de desenho e suas consequências para prioridades e níveis-alvo. Não é necessário aguardar uma edição nova do framework.',
['Atende: aplica a adaptação do desenho às características atuais da instituição.',
 'Não atende: mudar nomes não reavalia os efeitos da nova estratégia e da conformidade.',
 'Não atende: um nível uniforme ignora a priorização orientada pelos fatores de desenho.',
 'Não atende: conformidade influencia o desenho e não transfere a decisão organizacional ao fornecedor.',
 'Não atende: a revisão do contexto não depende de mudança da edição do COBIT.'],
[source('ISACA — Designing Your Organization’s Custom COBIT, 04/03/2019','https://www.isaca.org/resources/news-and-trends/industry-news/2019/designing-your-organizations-custom-cobit','Parágrafos sobre contexto, processo iterativo de desenho, fatores e determinação de prioridades e target capability levels.'),
 source('ISACA — COBIT Design Factors, 04/02/2019','https://www.isaca.org/resources/news-and-trends/industry-news/2019/cobit-design-factors','Seção COBIT Design Factors: The Solution; princípios Dynamic governance system e Tailored to enterprise needs.')],
fcc(32,8,'Cenário técnico seguido de cinco afirmações discriminando uma orientação válida; aplicado à mudança do contexto de governança.'),
'GESTÃO E GOVERNANÇA DE TECNOLOGIA DA INFORMAÇÃO — COBIT 2019;',
 'Aplicar os fatores de desenho à revisão de prioridades e níveis-alvo diante de mudança do contexto.')

add('BAN-DS-02-0014',
'''A área de negócios de uma instituição é cliente interna de um serviço mantido pela própria área de TI. Um documento registra, entre negócios e TI, as metas do serviço e as responsabilidades das duas partes. Outro documento registra, entre as equipes de aplicações e infraestrutura que compõem a TI provedora, os compromissos operacionais necessários para apoiar a entrega. Não há fornecedor externo nessa relação.

Na gestão de níveis de serviço, esses documentos caracterizam, respectivamente,''',
['um OLA e um SLA, pois a área de negócios pertence à mesma instituição.',
 'dois OLAs, pois um SLA requer cliente situado fora da instituição.',
 'um SLA e um contrato de apoio, pois toda equipe de infraestrutura atua como fornecedor externo.',
 'um SLA e um OLA, considerando o papel de cliente da área de negócios e os compromissos internos da TI provedora.',
 'dois SLAs, pois qualquer compromisso entre equipes constitui acordo direto com o cliente.'],
'D',
'O cliente do serviço pode ser interno. Assim, o compromisso de nível do serviço entre negócios e a TI provedora é um SLA. Já os compromissos entre equipes que apoiam a operação da TI provedora caracterizam um OLA. O papel desempenhado por cada parte, e não apenas sua localização na instituição, distingue os documentos.',
['Não atende: inverte o acordo com o cliente e os compromissos internos de suporte.',
 'Não atende: um cliente interno também pode celebrar SLA com o provedor.',
 'Não atende: infraestrutura foi apresentada como parte da TI, sem fornecedor externo.',
 'Atende: distingue a relação cliente–provedor da relação operacional dentro do provedor.',
 'Não atende: o acordo entre equipes provedoras apoia o SLA, sem se tornar por isso um SLA com o cliente.'],
[source('IBM Redbooks — Best Practices for SOA Management, Redpaper REDP-4233, 2007','https://www.redbooks.ibm.com/redpapers/pdfs/redp4233.pdf','Seção 2.2.1, Relationship of non-functional requirements and SLAs, página impressa 24, página 37 do PDF; cliente interno/externo e função de OLAs. Referência conceitual de SLA/OLA, sem atribuição à ITIL Version 5.')],
fcc(33,8,'Descrição de duas funções e identificação em pares; aplicado aos documentos de relação com cliente interno e de suporte operacional.'),
'GESTÃO E GOVERNANÇA DE TECNOLOGIA DA INFORMAÇÃO — gestão de níveis de serviço (SLAs e OLAs);',
 'Distinguir SLA com cliente interno e OLA entre equipes do provedor.')

add('BAN-DS-02-0015',
'''Em uma iniciativa de melhoria contínua, a equipe definiu a meta de reduzir a taxa de reabertura de chamados de 12% para, no máximo, 8%, usando a mesma fórmula e a mesma janela mensal de medição. Depois de testar um novo roteiro de atendimento em um piloto, apurou taxa de 6% e compara esse resultado com a meta, antes de decidir pela adoção mais ampla.

No ciclo PDCA, essa comparação corresponde à etapa''',
['Plan, pois medir o piloto define pela primeira vez a oportunidade de mudança.',
 'Do, pois a comparação equivale à execução do roteiro no atendimento.',
 'Act, pois confrontar um indicador com a meta já significa padronizar o roteiro.',
 'Plan, pois qualquer análise de resultado exige reiniciar o planejamento.',
 'Check, pois examina o resultado do teste diante do objetivo previamente definido.'],
'E',
'Plan definiu a mudança e a meta; Do correspondeu à realização do piloto. Confrontar o resultado de 6% com a meta de até 8% é Check. A decisão e as ações de adotar, ajustar ou ampliar a mudança pertencem a Act e ainda não foram tomadas no cenário.',
['Não atende: a oportunidade e a meta já foram definidas antes do piloto.',
 'Não atende: o piloto já ocorreu; o trecho focaliza sua avaliação.',
 'Não atende: a comparação antecede a decisão de padronizar ou ampliar a mudança.',
 'Não atende: a análise do teste é uma etapa própria, sem reinício automático do planejamento.',
 'Atende: identifica a verificação do resultado, usando indicador e critério previamente fixados.'],
[source('ASQ — What is the Plan-Do-Check-Act (PDCA) Cycle?','https://asq.org/quality-resources/pdca-cycle','The Plan-do-check-act Procedure, passos Plan, Do, Check e Act; análise dos resultados do teste em Check e ação posterior em Act. Dados do piloto autorais.')],
fcc(48,11,'Situação de uma analista com ações delimitadas, seguida da identificação da abordagem; aplicado à etapa do PDCA que realiza a comparação indicada.'),
'GESTÃO E GOVERNANÇA DE TECNOLOGIA DA INFORMAÇÃO — melhoria contínua;',
 'Identificar Check e distinguir avaliação de resultados de execução e padronização.')

add('BAN-DS-03-0029',
'''Em Python 3.14, um analista executa o programa abaixo:

valores = [2, 5, 8]
fator = 3
gerador = (n * fator for n in valores)
primeiro = next(gerador)
fator = 4
restante = list(gerador)
print(primeiro, restante, list(gerador))

A saída produzida é''',
['6 [15, 24] []',
 '6 [20, 32] []',
 '8 [20, 32] []',
 '6 [20, 32] [8, 20, 32]',
 '6 [8, 20, 32] []'],
'B',
'next consome o primeiro valor quando fator vale 3: 2 × 3 = 6. Os itens restantes são calculados após fator receber 4: 5 × 4 = 20 e 8 × 4 = 32. A conversão em lista esgota o gerador; a conversão seguinte resulta em lista vazia. A saída é 6 [20, 32] [].',
['Não atende: congela fator em 3 para os valores ainda não produzidos.',
 'Atende: considera a avaliação sob demanda e o consumo definitivo do iterador.',
 'Não atende: aplica fator=4 ao valor já consumido antes da atribuição.',
 'Não atende: supõe reinício automático do gerador depois de esgotado.',
 'Não atende: inclui novamente o primeiro elemento que next já consumiu.'],
[source('Python Software Foundation — Python 3.14 Language Reference, Expressions','https://docs.python.org/3.14/reference/expressions.html#generator-expressions','Seção 6.2.9 Generator expressions; avaliação sob demanda. A saída foi também conferida pela execução local indicada nas verificações.')],
fcc(43,10,'Fragmento completo no enunciado e cinco representações alternativas de seu resultado; aplicado a saída de programa autoral.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; estruturas de controle e repetição;',
'Determinar os valores gerados, o efeito da mudança de uma variável e o estado após consumo.',
verification='Execução local em CPython '+sys.version.split()[0]+' (Windows), pelo arquivo verificar-python-a.py; saída observada: 6 [20, 32] [].')

add('BAN-DS-03-0030',
'''Considere o programa Java 17:

public class Exemplo {
    public static void main(String[] args) {
        String a = "saldo";
        String b = a;
        a.concat("!");
        b = b.substring(0, 3);
        System.out.print(a + "/" + b);
    }
}

Ao executar normalmente esse programa, o texto exibido é''',
['saldo!/sal',
 'sal/sal',
 'saldo/saldo',
 'saldo/sal',
 'saldo!/saldo!'],
'D',
'String é imutável. concat retorna uma string cujo valor, neste código, é descartado; a continua com "saldo". substring(0,3) retorna "sal", atribuído somente a b. A concatenação final produz saldo/sal.',
['Não atende: atribui a concat um efeito de alteração do objeto original.',
 'Não atende: trata a atribuição de substring a b como se também reatribuísse a.',
 'Não atende: ignora a atribuição do resultado de substring a b.',
 'Atende: mantém a e altera a referência b para a substring retornada.',
 'Não atende: supõe concat mutável e ignora a nova atribuição a b.'],
[source('Oracle — Java SE 17 API, java.lang.String','https://docs.oracle.com/en/java/javase/17/docs/api/java.base/java/lang/String.html','Descrição da classe: imutabilidade; métodos concat(String) e substring(int beginIndex, int endIndex), com limite final exclusivo.')],
fcc(43,10,'Fragmento estruturado completo seguido da representação correta de seu efeito; aplicado ao estado de duas referências e à saída do programa.'),
'PROGRAMAÇÃO — variáveis, literais e strings;',
 'Distinguir imutabilidade do objeto String e reatribuição de uma referência.')

add('BAN-DS-03-0031',
'''Em C# 12 com .NET 8, considere o programa:

using System;
using System.Collections.Generic;
using System.Linq;

class Exemplo {
    static void Main() {
        var origem = new List<int> { 1, 3, 5 };
        var consulta = origem.Where(n => n >= 3);
        var copia = consulta.ToList();
        origem.Add(7);
        Console.WriteLine(string.Join(",", copia));
        Console.WriteLine(string.Join(",", consulta));
        origem.Remove(3);
        Console.WriteLine(string.Join(",", consulta));
    }
}

Nas alternativas, o símbolo / separa as linhas da saída. As três linhas exibidas são, nessa ordem,''',
['3,5 / 3,5 / 3,5',
 '3,5,7 / 3,5,7 / 5,7',
 '3,5 / 3,5,7 / 5,7',
 '3,5 / 3,5,7 / 3,5,7',
 '3,5 / 5,7 / 5,7'],
'C',
'ToList materializa 3 e 5 antes de Add(7), e essa lista de inteiros não muda com a origem. A primeira enumeração posterior de consulta encontra 3,5,7. Após Remove(3), a próxima enumeração encontra 5,7. Não há modificação durante uma enumeração: cada alteração termina antes da chamada que a percorre. As barras nas alternativas separam linhas.',
['Não atende: trata as enumerações de consulta como se reutilizassem a lista materializada.',
 'Não atende: inclui 7 na copia, embora ToList tenha sido chamado antes de Add(7).',
 'Atende: distingue a cópia materializada das duas enumerações posteriores da consulta.',
 'Não atende: ignora a remoção de 3 antes da última enumeração.',
 'Não atende: antecipa a remoção de 3 para a enumeração feita antes de Remove(3).'],
[source('Microsoft — Enumerable.ToList<TSource>, .NET 8','https://learn.microsoft.com/en-us/dotnet/api/system.linq.enumerable.tolist?view=net-8.0','Remarks; materialização imediata dos resultados em List<T>.'),
 source('Microsoft — Deferred execution and lazy evaluation','https://learn.microsoft.com/en-us/dotnet/standard/linq/deferred-execution-lazy-evaluation','Deferred execution; avaliação quando o resultado é solicitado; aplicado a nova enumeração após alterações anteriores ao percurso.')],
fcc(43,10,'Material estruturado no enunciado, com cinco resultados alternativos completos; aplicado à leitura de uma sequência de enumerações.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; arcabouço de desenvolvimento .NET;',
'Distinguir snapshot materializado por ToList de enumerações posteriores da consulta.',
difficulty='difícil')

add('BAN-DS-03-0032',
'''Em C11, considere o programa abaixo. Os valores intermediários cabem nos tipos utilizados e todas as operações com ponteiros permanecem no array declarado.

#include <stdio.h>
#include <stddef.h>

int main(void) {
    int v[] = {11, 22, 33, 44, 55};
    int *p = v + 1;
    int *q = v + 4;
    ptrdiff_t d = q - p;
    p += 2;
    printf("%td %d %d", d, *p, *(q - 1));
    return 0;
}

O texto exibido é''',
['3 44 44',
 '3 33 44',
 '4 44 55',
 '3 44 55',
 '4 33 44'],
'A',
'p inicia no índice 1 e q no índice 4. A diferença q-p é 3 elementos, guardada em d. Após p+=2, p aponta para o índice 3, cujo valor é 44. q-1 também aponta para o índice 3. A saída é 3 44 44, independentemente do número de bytes ocupado por int.',
['Atende: usa diferença em elementos e localiza ambos os acessos no índice 3.',
 'Não atende: avança p somente um elemento, em vez dos dois indicados por p+=2.',
 'Não atende: usa distância errada e lê q, em vez de q-1.',
 'Não atende: os dois primeiros valores estão adequados, mas q-1 acessa 44, não 55.',
 'Não atende: erra a distância entre índices e o avanço de p.'],
[source('Microsoft — C Additive Operators','https://learn.microsoft.com/en-us/cpp/c-language/c-additive-operators?view=msvc-170','Operadores aditivos de C e remissão a Additive Operators: + and -.'),
 source('Microsoft — Additive Operators: + and -','https://learn.microsoft.com/en-us/cpp/cpp/additive-operators-plus-and?view=msvc-170','Pointer addition e Pointer subtraction; avanço por elementos e resultado ptrdiff_t na subtração de ponteiros do mesmo array. Regras comuns ao caso de C analisado; não há uso de recurso exclusivo de C++.')],
fcc(43,10,'Fragmento delimitado e cinco interpretações completas do resultado; aplicado a valores obtidos por ponteiros no mesmo array.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; operadores e precedência;',
 'Determinar diferença de ponteiros em elementos e os valores após avanço dentro do array.')

add('BAN-DS-03-0033',
'''Em PHP 8.3, considere o programa:

<?php
$codigo = "07";
$numero = 7;
$texto = "7";
echo ($codigo == $numero ? "1" : "0"),
     ($codigo === $numero ? "1" : "0"),
     ($codigo === $texto ? "1" : "0");

O texto exibido é''',
['111',
 '000',
 '101',
 '100',
 '110'],
'D',
'Na comparação ==, a string numérica "07" e o inteiro 7 têm igualdade numérica, produzindo 1. === exige também o mesmo tipo: string e inteiro não são idênticos, produzindo 0. Entre duas strings, === preserva seus conteúdos distintos: "07" difere de "7", produzindo 0. A saída é 100.',
['Não atende: transforma igualdade numérica em identidade nas duas últimas comparações.',
 'Não atende: ignora a igualdade numérica reconhecida pelo primeiro operador.',
 'Não atende: considera idênticas strings com sequências de caracteres diferentes.',
 'Atende: distingue a conversão usada em == das exigências de ===.',
 'Não atende: considera idênticos os valores de tipos string e inteiro na segunda comparação.'],
[source('PHP Group — PHP Manual, Comparison Operators','https://www.php.net/manual/en/language.operators.comparison.php','Tabela Comparison Operators: == Equal e === Identical; regras de comparação de string numérica com número, aplicáveis a PHP 8.3.')],
fcc(43,10,'Fragmento completo seguido da representação compatível com ele; aplicado à sequência de três resultados de comparação.'),
'PROGRAMAÇÃO — conhecimento das linguagens PHP, Python, C, Java e C#; tipos primitivos de dados; operadores e precedência;',
 'Distinguir igualdade com conversão e identidade de tipos e conteúdos em PHP.')

add('BAN-DS-03-0034',
'''Uma interface de programação define o seguinte contrato para sacar(valor): para qualquer valor positivo que não exceda o saldo disponível, a operação deve concluir normalmente e reduzir o saldo exatamente nesse valor. Não há outras restrições de saque no contrato. Um cliente foi escrito usando apenas essa interface.

Considerando o princípio de substituição de Liskov, a implementação que viola o contrato ao substituir a interface é a que''',
['mantém o mesmo saldo final e registra a operação em uma estrutura interna de auditoria.',
 'utiliza outro algoritmo de verificação e aceita todos os valores admitidos no contrato.',
 'armazena o saldo em outra representação e preserva os resultados observáveis prometidos.',
 'acrescenta outro método e mantém o comportamento contratado de sacar(valor).',
 'recusa com exceção todo saque inferior a 100, mesmo havendo saldo suficiente para ele.'],
'E',
'O cliente pode solicitar qualquer valor positivo até o saldo, inclusive 20. Recusar esse valor por exigir mínimo de 100 acrescenta uma precondição ausente e invalida uma chamada permitida pelo contrato. Mudar algoritmo, representação ou acrescentar operações não constitui por si só essa violação quando o comportamento contratado é preservado.',
['Não atende: o registro interno não rompe o saldo final nem a conclusão normal prometidos.',
 'Não atende: um algoritmo diferente pode preservar o conjunto de chamadas válidas.',
 'Não atende: representação interna diferente é compatível se o contrato observável permanece válido.',
 'Não atende: acrescentar método não invalida, por si só, o comportamento da operação existente.',
 'Atende: a restrição mínima fortalece a precondição e rejeita chamadas que o cliente pode legitimamente fazer.'],
[source('Barbara Liskov e Jeannette Wing — A Behavioral Notion of Subtyping, ACM TOPLAS 16(6), 1994','https://www.cs.cmu.edu/~wing/publications/LiskovWing94.pdf','Seção 5.2.1, páginas impressas 1822–1823, páginas 12–13 do PDF; pre-condition rule, post-condition rule e preservação do comportamento dos métodos. Contrato e exemplo autorais.')],
fcc(32,8,'Cinco afirmações alternativas sobre as condições de uso de um mecanismo; aplicado a um contrato comportamental explicitado.'),
'PROGRAMAÇÃO — princípios de orientação a objetos e princípios SOLID;',
 'Reconhecer fortalecimento indevido de precondição em implementação substituível.')

add('BAN-DS-03-0035',
'''Uma equipe utiliza o GitFlow descrito por Vincent Driessen, com os ramos permanentes master e develop. master contém a versão em produção; develop contém funcionalidades ainda não liberadas. É necessário corrigir um defeito urgente da produção sem incluir essas funcionalidades. Não existe ramo release em andamento e a correção também deve integrar o próximo desenvolvimento.

O fluxo adequado para o ramo hotfix é''',
['originar em develop e reintegrar somente em master, deixando develop com a correção original.',
 'originar em master e reintegrar em master e develop após concluir a correção.',
 'originar em develop e reintegrar em master e develop, levando as funcionalidades pendentes à produção.',
 'originar em master e reintegrar somente em develop, mantendo master sem novo commit.',
 'originar em master e reintegrar somente em master, descartando a correção no desenvolvimento.'],
'B',
'No cenário sem release ativo, o hotfix parte de master para trabalhar sobre a versão de produção. A correção concluída retorna a master e também a develop, preservando-a no desenvolvimento futuro. Partir de develop arriscaria incluir as funcionalidades que o enunciado exige manter fora da liberação urgente.',
['Não atende: partir de develop usa a linha com funcionalidades ainda não liberadas.',
 'Atende: isola a correção da produção e a mantém nas duas linhas permanentes necessárias.',
 'Não atende: explicita a inclusão das funcionalidades que deveriam ficar fora da liberação.',
 'Não atende: sem reintegração a master, a linha de produção fica sem a correção.',
 'Não atende: omite a propagação da correção ao desenvolvimento, exigida no cenário.'],
[source('Vincent Driessen — A successful Git branching model, 05/01/2010','https://nvie.com/posts/a-successful-git-branching-model/','Seções Hotfix branches, Creating the hotfix branch e Finishing a hotfix branch; origem em master, integração em master/develop e exceção para release ativo, explicitamente ausente no cenário. A nota de 2020 do autor delimita a aplicabilidade do modelo, sem torná-lo obrigatório para todo projeto.')],
fcc(32,8,'Condições de configuração expostas no enunciado e escolha de uma afirmação operacional; aplicado a uma necessidade de manutenção com ramos delimitados.'),
'PROGRAMAÇÃO — fluxos de trabalho colaborativos (GitFlow, pull requests e code review);',
 'Selecionar origem e destinos do hotfix no GitFlow sem ramo release ativo.')

add('BAN-DS-16-0009',
'''Considere o texto técnico autoral em inglês:

Before deploying the new release, the team stores the previous package in a separate repository so that the on-call engineer can restore it if the new version fails. The package is kept for seven days. The procedure does not replace the tests that must run before deployment.

No texto, a finalidade de armazenar o pacote anterior é''',
['permitir que o engenheiro de plantão restaure a versão anterior em caso de falha da nova.',
 'permitir que a equipe deixe de executar os testes anteriores à implantação.',
 'impedir que a nova versão seja implantada enquanto o pacote estiver armazenado.',
 'manter a nova versão em teste durante sete dias antes de disponibilizá-la.',
 'transferir ao repositório a responsabilidade de corrigir as falhas da nova versão.'],
'A',
'A oração introduzida por so that apresenta a finalidade de guardar o pacote: dar ao engenheiro de plantão a possibilidade de restaurá-lo se a nova versão falhar. O prazo de sete dias se refere à guarda. A última frase afirma que os testes anteriores à implantação continuam necessários.',
['Atende: preserva o objetivo expresso em so that e a condição if the new version fails.',
 'Não atende: contradiz does not replace the tests.',
 'Não atende: o armazenamento ocorre antes da implantação e não é apresentado como impedimento.',
 'Não atende: os sete dias se referem à guarda do pacote, não a um período de teste da nova versão.',
 'Não atende: restore significa restaurar; o texto não atribui ao repositório a correção de código.'],
[source('BBC Learning English — Grammar Challenge: To, for, so that, 2007','https://downloads.bbc.co.uk/worldservice/learningenglish/grammarchallenge/pdfs/gc_37_to_for_sothat.pdf','Catherine’s Grammar Explanation, páginas 1–2: so that seguido de sujeito e verbo para expressar finalidade. Texto técnico inteiramente autoral.')],
english_ref('Q128173','Texto em inglês e comando em português que pede uma informação apoiada na passagem, com cinco interpretações alternativas; aqui se avalia a finalidade expressa por so that.'),
'INGLÊS TÉCNICO.',
 'Compreender a finalidade e a condição expressas em texto técnico em inglês.')

add('BAN-DS-16-0010',
'''Considere o texto técnico autoral em inglês:

Operators must record the release identifier before starting the deployment. They should also add a short note about the expected duration; this note is recommended, but the deployment may proceed without it. If they wish, operators may attach a diagram to the record. The release identifier, however, cannot be omitted.

Segundo as orientações do texto,''',
['registrar o identificador é facultativo, e a nota de duração constitui exigência para iniciar a implantação.',
 'anexar um diagrama é obrigatório, e o identificador pode ser incluído depois da implantação.',
 'a nota de duração e o diagrama são exigidos, enquanto o identificador é apenas recomendado.',
 'o identificador é exigido antes da implantação, a nota é recomendada e o diagrama é facultativo.',
 'o identificador e o diagrama são facultativos, e a nota pode substituir o registro da versão.'],
'D',
'Must record e cannot be omitted tornam o identificador obrigatório, antes da implantação. Should expressa a recomendação sobre a nota, esclarecida pela possibilidade de prosseguir sem ela. May attach e if they wish permitem o diagrama sem obrigá-lo. A alternativa D conserva essas três relações.',
['Não atende: inverte a obrigatoriedade do identificador e a recomendação da nota.',
 'Não atende: may não exige o diagrama e before não permite adiar o identificador.',
 'Não atende: transforma recomendações/permissões em exigências e enfraquece must.',
 'Atende: preserva o momento obrigatório, a recomendação e a faculdade indicados.',
 'Não atende: o texto proíbe omitir o identificador e não autoriza substituí-lo pela nota.'],
[source('British Council — Suggestions and obligations','https://learnenglish.britishcouncil.org/free-resources/grammar/english-grammar-reference/suggestions-obligations','Suggestions e Obligations; should para conselho e must para obrigação.'),
 source('British Council — Modals: permission and obligation','https://learnenglish.britishcouncil.org/free-resources/grammar/b1-b2/modals-permission-obligation','Permission — can e may; Obligation — must. As permissões e recomendações também são explicitadas no texto autoral.')],
english_ref('Q128174','Comando Segundo o texto e cinco paráfrases em português para verificar informações da passagem inglesa; aqui se comparam obrigação, recomendação e permissão em contexto técnico.'),
'INGLÊS TÉCNICO.',
 'Interpretar obrigação, recomendação e permissão em instruções técnicas em inglês.')


def source_line(s):
    return '- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador']


def write_all():
    assert len(Q)==16 and {q['id'] for q in Q}==set(RECORDS)
    deliveries = {code:{'simulado':'SIM-005','responsavel':OWNER,'codigo':code,'questoes':[]} for code in TASKS}
    returns = []
    for q in Q:
        qid=q['id']; record=RECORDS[qid]; detail=DETAILS[qid]; task=TASKS[record['codigo']]
        folder=ROOT/record['pasta']; version=folder/'v01'
        assert not folder.exists(), (qid,'ID já utilizado')
        version.mkdir(parents=True)
        qpath=record['pasta']+'/v01/questao.txt'; kpath=record['pasta']+'/v01/gabarito-comentado.txt'
        qt='\n'.join([f'ID: {qid}','Versão: v01',f"Matéria: {q['materia']}",f"Tópico: {q['topico']}",'','ENUNCIADO',q['enunciado'],'',*[f"{l}) {q['alternativas'][l]}" for l in 'ABCDE'],''])
        ref=q['referenciasEstilo'][0]
        kt='\n'.join([f'ID: {qid}','Versão: v01',f"Gabarito proposto: {q['gabarito']}",f"O que o comando pede: {detail['comando']}",'','RESOLUÇÃO',q['resolucao'],'','ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',*[f"{l}) {q['justificativas'][l]}" for l in 'ABCDE'],'','FONTES TÉCNICAS CONSULTADAS',*[source_line(s) for s in detail['tecnicas']],'','REFERÊNCIAS REAIS DE ESTILO FCC',f"- Órgão, cargo e ano: {ref['orgao']}; {ref['cargo']}; {ref['ano']}.",f"- Caderno, questão e página: {ref['caderno']}; {ref['questao']}; {ref['pagina']}.",f"- Origem verificável: {ref['origem']}",f"- Característica observada e aplicação nesta questão autoral: {ref['caracteristicaAplicada']}",f"- Limites da referência: {ref['limites']}",'','VERIFICAÇÕES REALIZADAS',*[f'- {v}' for v in q['verificacoes']],'','PENDÊNCIAS','Nenhuma de elaboração; aguardando os três perfis independentes de conformidade.',''])
        ct='\n'.join([f'ID: {qid}',f"Matéria: {record['codigo']} - {q['materia']}",f"Arquivo do elaborador: {task['perfil']}",f"Tópico do conteúdo: {detail['trecho']}",f"Objetivo da questão: {detail['comando']}",'Tarefa de origem: SIM-005; IDs, quantidades e tópicos reservados pelo coordenador.',f'Responsável pela elaboração: {OWNER}',f"Dificuldade estimada: {q['dificuldadeEstimada']}",'Estado: PENDENTE_AUDITORIA','Versão atual completa: v01','Versão em elaboração: nenhuma',f'Enunciado atual: {qpath}',f'Gabarito atual: {kpath}','Pendências: nenhuma de elaboração; aguardando auditorias independentes.','Histórico:',f'- {DATE} | v01 | Elaboração autoral completa com fontes primárias e referência editorial FCC; {OWNER}.',''])
        (version/'questao.txt').write_text(qt,encoding='utf-8')
        (version/'gabarito-comentado.txt').write_text(kt,encoding='utf-8')
        (folder/'controle.txt').write_text(ct,encoding='utf-8')
        deliveries[record['codigo']]['questoes'].append(q)
        returns.append({'simulado':'SIM-005','responsavel':OWNER,'papel':'ELABORADOR','questao':qid,'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','controle':record['controle'],'enunciado':qpath,'gabaritoComentado':kpath,'pendencias':'nenhuma de elaboração; aguardando auditorias'})
    for code,delivery in deliveries.items():
        assert len(delivery['questoes'])==TASKS[code]['quantidade']
        (BASE/'entregas'/f'{code}.json').write_text(json.dumps(delivery,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    (BASE/'retornos-elab-a.json').write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'simulado':'SIM-005','responsavel':OWNER,'total':len(Q),'versao':'v01','resultado':'ELABORACAO_CONCLUIDA','letras':dict(Counter(q['gabarito'] for q in Q))},ensure_ascii=True))


if __name__=='__main__':
    write_all()
