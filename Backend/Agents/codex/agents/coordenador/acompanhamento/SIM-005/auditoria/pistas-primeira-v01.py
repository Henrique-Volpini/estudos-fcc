from pathlib import Path
from datetime import datetime, timezone, timedelta
import json

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
NOTES={
'BAN-DS-04-0025':'As opções trazem pares de conjuntos de IDs; não há comentário resolvido no enunciado. A presença de NULL é dado da consulta, exigindo interpretar a semântica dos predicados.',
'BAN-DS-04-0026':'Cinco sequências numéricas no mesmo formato; LAG, partição e ordenação integram o problema e não anunciam a sequência de saída.',
'BAN-DS-04-0027':'As cinco opções são INSERT completos com o mesmo molde. As diferenças de valores são os dados que precisam ser confrontados com as restrições.',
'BAN-DS-04-0028':'As quatro combinações valor/booleano e a possibilidade de exceção respondem ao mesmo ponto do fluxo; o comando não indica o resultado e exige conhecer SELECT INTO.',
'BAN-DS-04-0029':'Os pares numéricos são paralelos e a saída não está comentada no código; nomes delta e total exercem função identificadora, sem indicar a opção.',
'BAN-DS-04-0030':'A data-alvo, a ausência de média e a medida de encerramento delimitam o objetivo de agregação. As alternativas oferecem valores e interpretações, sem opção marcada ou explicação resolvida no enunciado.',
'BAN-DS-05-0021':'As opções são pares numéricos equivalentes na forma; as closures não contêm comentários com o resultado e o comando exige acompanhar os vínculos de let.',
'BAN-DS-05-0022':'A área solicitada e os gaps delimitam a grandeza a calcular; todos os pares usam a mesma unidade e nenhum recebe tratamento editorial distinto.',
'BAN-DS-05-0023':'As alternativas são objetos JSON e o enunciado fornece o schema a aplicar. O maior número de propriedades em algumas opções é conteúdo de validação, não explicação editorial da resposta.',
'BAN-DS-05-0024':'Os casos I–III descrevem situações a julgar e as opções combinam os mesmos rótulos. APENAS incide na combinação, sem destaque seletivo de uma proposição.',
'BAN-DS-05-0025':'As cinco opções combinam valores e comportamento de leitura. A condição de getter sem efeito colateral delimita o cenário e não declara a reutilização de c.',
'BAN-DS-06-0017':'Os pares de quantidades são homogêneos. A estabilidade da porta e a nova implementação são dados do modelo; o estudante ainda precisa contar os papéis distintos, sem correspondência verbal exclusiva com uma opção.',
'BAN-DS-06-0018':'As opções descrevem ordens ou efeitos da concorrência com justificativas. O horário inicial e as durações permitem raciocínio temporal; a alternativa sobre conclusão em paralelo não tem marca de correção.',
'BAN-DS-06-0019':'O enunciado declara uma política para simulação de estados e a sequência de eventos; as cinco opções são trincas com os mesmos termos e exigem acompanhar as transições.',
'BAN-DS-06-0020':'As alternativas distribuem o vocabulário entre conversas, modelo, código e testes. A opção de consistência compartilhada não se destaca por forma ou vocabulário estranho às demais; o julgamento depende do conceito de linguagem ubíqua.',
'BAN-DS-07-0013':'As opções trazem uma decisão e uma razão em formatos comparáveis. A identidade autorizada é condição da política a aplicar; assinatura e atestação não contêm rótulo da decisão.',
'BAN-DS-07-0014':'As cinco opções concluem o que ocorre com o arquivo e expõem uma razão técnica. A preservação do volume é dado necessário para distinguir seu ciclo de vida do container.',
'BAN-DS-07-0015':'Todas as opções propõem um mecanismo de correlação. A palavra trace aparece em várias delas; preservar o identificador não é favorecido apenas por repetição exclusiva.',
'BAN-DS-08-0009':'A–D têm estrutura quase idêntica e E modifica a região protegida; valores e posições de wait/post são precisamente o objeto do conhecimento avaliado.',
'BAN-DS-08-0010':'As cinco opções indicam vínculo/configuração de GPO. A repetição de OU Estacoes em uma opção aponta para os objetos do cenário, mas sua escolha exige saber o escopo de configuração de computador.',
'BAN-DS-09-0013':'Todos os candidatos são representações IPv6, sem marca ou comentário; diferenças de zeros e dois-pontos são parte essencial da competência sintática.',
'BAN-DS-09-0014':'As opções são pares de conjuntos de portas, sem destaque; a tabela inicialmente vazia é dado de aprendizagem e não revela a sequência de encaminhamento.',
'BAN-DS-09-0015':'Todos os candidatos informam próximos saltos e custo. A repetição de custo 8 em várias opções impede associação verbal exclusiva com a alteração descrita.',
'BAN-DS-10-0009':'Pista observável: a frase inicial já diz SIP para estabelecer as chamadas e RTP para transportar o áudio, enquanto a opção A repete SIP sinaliza início/encerramento e RTP transporta áudio. A correspondência pode ser feita sem conhecimento de INVITE, BYE ou dos protocolos; A é favorecida pelo próprio enunciado.',
'BAN-DS-10-0010':'As opções indicam papéis distintos de serviço. A descrição de encaminhamento aos servidores internos constitui o cenário a classificar; não contém o rótulo proxy reverso ou equivalente exclusivo.',
'BAN-DS-11-0017':'As opções descrevem efeitos sobre usuários/permissões com estruturas comparáveis. A ausência de hierarquia/cache delimita a aplicação do modelo; não há comentário que dê o conjunto final.',
'BAN-DS-11-0018':'Todas as opções trazem sucesso/falha e razão. O byte alterado é dado necessário ao problema; a oposição aparência/bytes é o conceito avaliado e não uma marca extrínseca.',
'BAN-DS-11-0019':'As cinco opções são ações de segurança. A proposta de manter camadas deve ser julgada pelo conceito de defesa em profundidade; o vocabulário preventivo/detectivo não associa uma sigla a uma resposta já declarada.',
'BAN-DS-11-0020':'As cinco opções definem ação quanto ao token e justificativa. Os valores N1/N2 são premissas do problema, não exemplos resolvidos da validação de nonce.',
'BAN-DS-12-0009':'As opções são pares de modalidades de escala. Os dados distinguem tamanho de instância e quantidade, sem empregar vertical/horizontal no enunciado.',
'BAN-DS-12-0010':'A divisão contratual é a regra dada para julgar uma proposta concreta. Todas as alternativas indicam condutas; a opção que preserva a atribuição não tem marca ou construção singular.',
'BAN-DS-13-0005':'Os pares de commits são homogêneos e E acrescenta a hipótese de merge, uma confusão conceitual do comando. O refspec é informação operacional, sem resultado comentado.',
'BAN-DS-14-0005':'O código e as definições de cobertura delimitam o cálculo; cinco pares percentuais equivalentes na forma não indicam qual caminho foi coberto.',
'BAN-DS-15-0005':'A política fornece responsabilidades para uma mudança ainda não aprovada. As opções são encaminhamentos possíveis; o fluxo de aprovação exige aplicar a regra ao caso, sem mero rótulo de alternativa exposto.',
}

manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
public={}
for filename in (BASE/'v01').glob('publico-*.json'):
 for q in json.loads(filename.read_text(encoding='utf-8-sig')):
  public[q['id']]=q
rows=[]
for item in manifest['questoes']:
 if item['id'] not in NOTES:
  continue
 q=public[item['id']]
 rows.append({'id':item['id'],'versao':item['versao'],'sha256Textos':item['sha256Textos'],'publico':q,'observacao':NOTES[item['id']],'alternativaFavorecida':'A' if item['id']=='BAN-DS-10-0009' else None})
assert len(rows)==34
destination=BASE/'primeira-pistas-v01-34.json'
assert not destination.exists()
destination.write_text(json.dumps({'simulado':'SIM-005','responsavel':'/root/s5_aud_pistas','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','registradoEm':datetime.now(timezone(timedelta(hours=-3))).isoformat(),'questoes':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('34 primeiras leituras registradas sem consulta aos gabaritos.')
