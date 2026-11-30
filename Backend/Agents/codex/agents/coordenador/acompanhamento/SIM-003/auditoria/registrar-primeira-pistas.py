import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
notes={
'BAN-DS-01-0009': 'Alternativas em condutas paralelas. D propõe passos e suíte, mas sua escolha depende de distinguir refatoração de mudança funcional e de ajuste indevido dos testes; a preservação de resultados é premissa legítima. Nenhuma marca editorial exclusiva de resposta.',
'BAN-DS-01-0010': 'As cinco opções relacionam a1, a2 e d1 ao mesmo evento; B tem ressalva causal também presente em outras opções. A hipótese de destacamento delimita o cenário e não é comentário corretivo. Sem vantagem gramatical identificada.',
'BAN-DS-01-0011': 'As cinco condutas tratam da distribuição de responsabilidades. A não é singular por formato; as limitações das outras opções são posições de governança a avaliar, sem marca textual que identifique um gabarito.',
'BAN-DS-01-0012': 'Todos os registros usam o mesmo estilo de dicionário de dados. E fornece semântica/unidade; a relação com a divergência de interpretação é o objetivo de conhecimento solicitado, não metadado corretivo. As opções têm campos e extensão comparáveis.',
'BAN-DS-02-0007': 'Cinco valores em reais no mesmo formato. A informação de capacitação incluída é premissa de contagem, sem exemplo resolvido. A ausência de ordenação crescente da última opção não indica correção.',
'BAN-DS-02-0008': 'Cinco seleções de iniciativas no mesmo formato. Restrições e pontos são dados necessários à decisão; nenhuma soma, marca de correção ou justificativa aparece nas opções.',
'BAN-DS-02-0009': 'As cinco alternativas são ações de comunicação com construção paralela. B menciona planejamento e retorno, mas a distinção em relação às demais depende de avaliar necessidades dos públicos; não há concordância exclusiva ou anotação corretiva.',
'BAN-DS-03-0015': 'Alternativas são listas numéricas com a mesma grafia. Elementos e comprimentos diferentes decorrem dos possíveis recortes, sem destaque ou etiqueta de resposta no código.',
'BAN-DS-03-0016': 'Todas as alternativas apresentam dois números separados por dois-pontos. Identificadores e versão delimitam o programa; não há execução demonstrada nem comentário que forneça a saída.',
'BAN-DS-03-0017': 'Quatro opções de saída e uma de não compilação; a opção E tem extensão maior por expressar outro resultado possível, sem tratamento de correção. A distinção depende da linguagem.',
'BAN-DS-03-0018': 'Cinco saídas numéricas no mesmo padrão. O programa não traz comentários com resultado ou nomes que identifiquem a alternativa. Nenhuma opção favorecida por concordância.',
'BAN-DS-03-0019': 'Cinco saídas textuais que diferem em zero e campos vazios. O caractere separador é visível em todas. Nomes dos campos são dados do código, sem indício de gabarito.',
'BAN-DS-03-0020': 'Alternativas descrevem cinco reorganizações de dependências. C é detalhada, assim como as demais. A ocorrência de abstração/interface em C e D impede usar palavra isolada como chave editorial; exige avaliar a posição da abstração.',
'BAN-DS-03-0021': 'E contém uma solução de controle de tempo e as outras descrevem abordagens de teste. Embora algumas condutas sejam fáceis de descartar, todas tratam da dependência temporal; não há defeito gramatical ou anotação que revele a resposta. As condições de repetibilidade são parte legítima do objetivo.',
'BAN-DS-04-0013': 'Cinco conjuntos de linhas no mesmo formato. Quantidade de tuplas varia conforme filtros e agregação; não constitui por si uma pista. Consulta sem comentário corretivo.',
'BAN-DS-04-0014': 'Cinco sequências de IDs com indicação de multiplicidade. As diferenças são o objeto da subconsulta; nenhuma alternativa tem marca de resposta nem relação de dependência com outra.',
'BAN-DS-04-0015': 'Cinco pares de inteiros, todos com sintaxe idêntica. Hipótese sem ciclos permite compreender a consulta; não existe resultado antecipado no texto público.',
'BAN-DS-04-0016': 'Cinco valores numéricos no mesmo padrão. A identificação de NO_DATA_FOUND pertence ao código e ao raciocínio pretendido; não há exemplo de execução ou indicação de qual número é correto.',
'BAN-DS-04-0017': 'As opções são pares de quantidades homogêneos. O comando ON DELETE CASCADE é dado necessário da questão e não anotação editorial. Não há marcação diferenciada de uma opção.',
'BAN-DS-04-0018': 'Todas as opções mostram duas relações. A preservação do vínculo pede análise das dependências e da decomposição; nenhuma usa justificativa corretiva ou rótulo de qualidade.',
'BAN-DS-05-0011': 'As cinco opções enumeram pares nome/valor. O termo apenas aparece em várias, sem exclusividade reveladora. A estrutura do HTML contém dados técnicos a interpretar, sem comentários de resposta.',
'BAN-DS-05-0012': 'Cinco triplas numéricas paralelas. Classes e larguras são insumos do raciocínio; nenhuma regra de breakpoint já resolvida ou marca de opção correta é apresentada.',
'BAN-DS-05-0013': 'As cinco alternativas associam saída e explicação em forma paralela. A repetição de padrao em uma alternativa corresponde a uma possível execução do código, como undefined/Promise nas outras; não identifica a resposta pela redação isolada.',
'BAN-DS-05-0014': 'Cinco fragmentos HTML no mesmo formato. A palavra for no comando explicita o mecanismo a avaliar; alternativas A, B e E contêm for. Não há correspondência exclusiva suficiente para dispensar conhecer a associação com id.',
'BAN-DS-05-0015': 'As cinco opções são pares de namespaces, com nenhum em várias posições. A quantidade de ocorrências de prefixos no XML não recebe tratamento corretivo ou comentário de solução.',
'BAN-DS-06-0009': 'Cinco formas de organizar mutações em um agregado. O requisito após toda alteração é premissa de negócio explícita; exige escolher o ponto de proteção e não funciona como marca editorial. Sem concordância exclusiva.',
'BAN-DS-06-0010': 'As cinco opções descrevem confirmação, memória ou transações. E tem detalhe de unicidade/atomicidade, mas D também explora separação transacional; a distinção faz parte do objetivo. Sem etiqueta ou exemplo resolvido. Observação externa ao perfil: cenário muito semelhante a 12-0006.',
'BAN-DS-06-0011': 'Alternativas usam sequências de camadas no mesmo padrão, salvo C com condição de regra na interface. A política no enunciado é deliberadamente declarada e deve ser aplicada, não é vazamento acidental.',
'BAN-DS-06-0012': 'As cinco condutas tratam de etapas locais e coordenação. A premissa sobre ROLLBACK delimita o cenário; a escolha entre compensação e outras condutas depende de interpretar o mecanismo solicitado. Não há marca de gabarito.',
'BAN-DS-07-0007': 'Cinco tratamentos da divergência entre arquivos e ambiente. A aprovação de três réplicas é dado legítimo da decisão; B não tem precisão editorial exclusiva, pois outras opções descrevem operações concretas. Sem pista gramatical.',
'BAN-DS-07-0008': 'Cinco afirmações sobre cache de instruções, com consequências contrastantes. D não se destaca por formatação ou extensão singular. As hipóteses do contexto são necessárias à avaliação técnica.',
'BAN-DS-07-0009': 'Cinco decisões justificadas por métricas em padrão comparável. O valor de 2% em A é informação de alternativa a conferir; não está resolvido no cenário. Não se pode selecionar por comprimento ou concordância.',
'BAN-DS-08-0005': 'Cinco triplas de tempos no mesmo formato. A regra de fila detalhada é necessária ao cálculo e não privilegia editorialmente uma opção. Sem saída de simulação embutida.',
'BAN-DS-08-0006': 'As cinco opções comparam kernel dos dois ambientes com estrutura semelhante. C não recebe destaque ou precisão isolada. As exclusões de hipervisor delimitam o cenário técnico.',
'BAN-DS-09-0007': 'As cinco alternativas propõem resoluções e destinos em rede. B e D partilham gateway; A e D preservam IP final. Essas distribuições não oferecem correspondência exclusiva de palavras. Sem rótulo corretivo.',
'BAN-DS-09-0008': 'Cinco números em formato idêntico. As condições de recebimento e ausência de SYN/FIN delimitam o cálculo; nenhuma opção está indicada por exemplo ou comentário.',
'BAN-DS-09-0009': 'As cinco afirmações comparam fronteiras, entrega e confirmação. B e C repetem limites preservados, impedindo usar essa expressão como pista exclusiva. O restante depende de conhecer o serviço UDP.',
'BAN-DS-10-0005': 'Todas as opções apresentam dois nomes e consequências. I e II são descrições operacionais a classificar; o uso de retardar/descartar nas alternativas não é correção inserida no enunciado. Sem vantagem de concordância.',
'BAN-DS-10-0006': 'Cinco pares de protocolos com mesmo formato. SMTP e IMAP aparecem em posições diferentes em várias opções. As descrições dos serviços são o objetivo de conhecimento e não rótulos de resposta.',
'BAN-DS-11-0009': 'Cinco medidas de configuração de segurança com construção comparável. B contém WAF, mas a associação a HTTP precisa do conhecimento pretendido; não há sigla definida no comando que funcione como chave exclusiva. As demais medidas são afirmações técnicas a avaliar.',
'BAN-DS-11-0010': 'E é a única negativa e quatro opções concedem acesso, mas a negação decorre da aplicação explícita da política a um dispositivo não conforme. A polaridade é o resultado da decisão pedida, não uma diferença gramatical acidental. Nenhuma marca de correção.',
'BAN-DS-11-0011': 'Cinco comparações entre X e Y com capacidades e posição. D é um pouco mais detalhada, mas outras têm dois predicados e não há indício de resposta por tamanho. As propriedades de instalação são dados de análise.',
'BAN-DS-11-0012': 'Pista favorecendo A antes de conhecer o gabarito: A é a única opção que propõe remover/tratar/limitar as três exposições. B, C, D e E declaram explicitamente manter as configurações problemáticas, usando intervenções de disponibilidade, validade de TLS, retenção ou paginação. Basta opor reduzir do comando a manter das quatro opções, sem discriminar mecanismos de hardening ou categoria OWASP. Achado impeditivo por conjunto de distratores sem ação pertinente ao objetivo.',
'BAN-DS-12-0005': 'As cinco opções são pares de estratégias em inglês. Termos não são definidos no enunciado e aparecem em combinações diversas, sem correspondência literal exclusiva. Exige classificação conceitual.',
'BAN-DS-12-0006': 'Cinco condutas sobre fila e cobrança. B detalha atomicidade, também contraposta a confirmação antecipada ou reprocessamento; não há tratamento editorial que identifique uma opção sem conhecer efeitos da reentrega. Observação externa ao perfil: repete o núcleo do cenário de 06-0010.',
'BAN-DS-13-0003': 'Cinco comandos Git na mesma formatação. O requisito de novo commit é premissa de seleção, sem traduzir o nome do comando. Diferenças de extensão são sintaxe das operações e não destaque editorial.',
'BAN-DS-14-0003': 'Cinco propostas de teste com execução/observação diferentes. A trata da comunicação real em ambiente controlado; outras apresentam tipos de verificação relacionados a testes. Seu comprimento não é isoladamente revelador. Sem marcas de correção.',
'BAN-DS-15-0003': 'Cinco permutações dos três mecanismos em mesmo padrão. A presença dos conceitos descritivos é o objeto da classificação; nenhuma opção contém explicação extra ou formatação singular.',
'BAN-DS-16-0005': 'Cinco paráfrases em português do trecho autoral. A repete local/servidor, mas outras também usam os termos. A relação condicional em inglês constitui a competência pedida; não há tradução prévia embutida no comando.',
'BAN-DS-16-0006': 'Cinco significados verbais de extensão próxima. Remain available reforça semanticamente retains no texto em inglês, contexto legítimo para vocabulário e não comentário corretivo em português. Sem metadado de resposta.'
}
questions=[]
for p in sorted((BASE/'v01').glob('publico-*.json')):
    questions.extend(json.loads(p.read_text(encoding='utf-8-sig')))
assert len(questions)==50 and len(notes)==50
rows=[{'id':q['id'],'versao':q['versao'],'numero':q['numero'],'fontePublica':f"publico-{((q['numero']-1)//10)*10+1:02d}-{min(((q['numero']-1)//10+1)*10,50):02d}.json",'observacao':notes[q['id']],'alternativaFavorecidaPelaForma':'A' if q['id']=='BAN-DS-11-0012' else None,'gabaritoConsultadoNestaFase':False} for q in questions]
output={'simulado':'SIM-003','responsavel':'/root/aud_pistas','perfil':'PISTAS_DE_RESPOSTA','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','data':'2026-11-30','questoes':rows}
path=BASE/'v01'/'primeiras-observacoes-pistas.json'
assert not path.exists()
path.write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Primeira leitura individual das 50 registrada antes de consulta a qualquer gabarito.')
