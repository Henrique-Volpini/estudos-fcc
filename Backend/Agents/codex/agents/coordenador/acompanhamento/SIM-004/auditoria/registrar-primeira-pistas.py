import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
public_path=BASE/'parcial-bc/publico.json'
public=json.loads(public_path.read_text(encoding='utf-8-sig'))
notes={
'BAN-DS-04-0019':'Cinco sequências numéricas de igual estrutura; sinais, partições e acúmulo precisam ser interpretados no SQL. Não há sequência marcada ou comentário público que indique uma opção.',
'BAN-DS-04-0020':'Cinco pares de contagens no mesmo formato, sem singular/plural seletivo. UNION e UNION ALL são dados do problema, não rótulos de correção nas opções.',
'BAN-DS-04-0021':'Cinco triplas de valores, todas ligadas aos passos pedidos. A cronologia e os níveis de isolamento constituem condições do cenário; nenhuma tripla recebe tratamento editorial singular.',
'BAN-DS-04-0022':'Todas as opções são INSERTs com a mesma estrutura e os mesmos rótulos de colunas implícitos. A seleção depende das restrições declaradas; não há diferença gramatical de encaixe.',
'BAN-DS-04-0023':'Todas as opções são valores numéricos com pontuação paralela. A alternativa zero não tem marca ou justificativa especial; os dados de código não contêm indicação editorial de resposta.',
'BAN-DS-04-0024':'As opções combinam dois nomes de operações no mesmo formato. Expandir e retornar são ações a classificar, sem explicação resolvida nem termo técnico de operação já marcado no cenário.',
'BAN-DS-05-0016':'As cinco alternativas relacionam compilação ou execução a uma justificativa técnica. A opção que menciona compartilhamento tem detalhamento comparável às explicações concorrentes; não há concordância ou metadado seletivo.',
'BAN-DS-05-0017':'Todas as opções são sequências de abrir e fechar canais. A opção mais longa é apenas uma sequência concorrente; quantidade de eventos precisa ser avaliada pelo efeito e não indica, sozinha, resposta.',
'BAN-DS-05-0018':'As cinco opções dão três topos e uma coordenada esquerda. A repetição de 130 em quatro opções não revela qual distribuição vertical deve ser escolhida; os números são o objeto da análise.',
'BAN-DS-05-0019':'Cinco pares de IDs com redação uniforme. As regras de cursor são parte necessária do contrato delimitado, sem opção destacada por extensão ou linguagem.',
'BAN-DS-05-0020':'As cinco respostas usam status HTTP e consequência de aplicação no mesmo formato. Precondition Failed e Precondition Required são nomes técnicos concorrentes; a palavra precondições no cenário não diferencia sozinha qual condição ocorreu.',
'BAN-DS-06-0013':'Cinco combinações de igualdade e identidade com estrutura paralela. As definições de domínio fornecidas delimitam o exercício e ainda precisam ser aplicadas aos objetos; não há marca de correção.',
'BAN-DS-06-0014':'As cinco opções são organizações concretas do estado de sessão. Repositório externo é recurso disponível no cenário; sua repetição em uma proposta é funcional à decisão arquitetural, não um destaque editorial isolado.',
'BAN-DS-06-0015':'As opções diferenciam quantidade e compartilhamento de assinaturas, fila única e chamadas diretas. As regras do intermediário são hipóteses explícitas a aplicar; alternativas são propostas comparáveis.',
'BAN-DS-06-0016':'Cinco números isolados, todos com pontuação idêntica. A ordem não crescente dos valores não privilegia um deles; a seleção depende do orçamento e das parcelas de tempo.',
'BAN-DS-07-0010':'As opções propõem mecanismos distintos para a identidade do artefato e todas contêm uma ação seguida de justificativa. D1/D2 são identificadores necessários aos dados de homologação; não funcionam como nomes de variável resolvidos.',
'BAN-DS-07-0011':'Cinco configurações do mesmo campo needs. A presença de nomes de jobs nas opções é necessária para configurar dependências; não há comentário ou formatação que marque a configuração escolhida.',
'BAN-DS-07-0012':'Todas as opções apresentam uma decisão de viabilidade acompanhada de motivo. A única opção afirmativa não fica favorecida por concordância do comando; a escolha depende de distinguir requests, limits e consumo.',
'BAN-DS-08-0007':'Todas as opções comparam destinos de I e II. A notação de descritores integra os comandos a analisar; nenhuma opção tem marca ou construção gramatical exclusiva.',
'BAN-DS-08-0008':'Cinco endereços numéricos sem unidades ou formatação discrepantes. Quadro, página e deslocamento são condições necessárias à tradução, sem cálculo resolvido público.',
'BAN-DS-09-0010':'Todas as opções fornecem quatro campos na ordem pedida, com separadores iguais. Diferenças de grandeza em offsets e comprimentos são distratores de interpretação dos campos, não defeitos de linguagem.',
'BAN-DS-09-0011':'As cinco opções descrevem uma atribuição ou alternância de recursos de rádio. A correspondência entre grupos de subportadoras e unidades de recurso é o conteúdo da identificação; a repetição de PPDU é temática e não há marca ou concordância exclusiva.',
'BAN-DS-09-0012':'Todas as opções apresentam pilha e interface. O uso de topo para fundo é uma convenção explicitada para ler os dados, sem indicar o resultado da operação na tabela.',
'BAN-DS-10-0007':'As alternativas usam pares de taxa e percentual no mesmo formato. Os valores da varredura são dados necessários; não há destaque tipográfico de opção nem cálculo resolvido de perda.',
'BAN-DS-10-0008':'Cinco configurações de nível de segurança com condições complementares. authPriv aparece em uma opção como nome técnico, mas o requisito não repete esse nome e exige conhecimento de autenticação e privacidade.',
'BAN-DS-11-0013':'As cinco opções propõem controles de validação ou aprovação de destino. Não existe oposição textual em que só uma trate o problema e as demais se declarem omissas; diferenças de suficiência exigem a competência de SSRF.',
'BAN-DS-11-0014':'As cinco opções descrevem dados apresentados e modo de comparação no protocolo. Compartilham os mesmos identificadores técnicos, sem concordância ou formatação que eleja uma opção.',
'BAN-DS-11-0015':'As cinco opções são sequências de proteção do arquivo ou de sua chave. Uma sequência tem mais etapas, mas isso se liga ao mecanismo descrito; extensão isolada e termos de criptografia não constituem pista sem avaliar papéis das chaves.',
'BAN-DS-11-0016':'Todas as opções associam atividade de correlação a um recurso e isolamento a outro. As trocas de responsabilidades são os distratores temáticos; nenhuma opção é marcada como recomendada ou recebe destaque visual.',
'BAN-DS-12-0007':'As cinco opções apresentam janela de perda, tempo de restauração e comparação de objetivos. Todas podem ser lidas com o comando sem falha gramatical; as divergências são os valores a interpretar.',
'BAN-DS-12-0008':'As alternativas são cinco permutações de três modelos, com forma igual. As descrições das interfaces identificam o objeto de classificação; palavras temáticas comuns não isolam por redação uma alternativa completa.',
'BAN-DS-13-0004':'Cinco ações de rollout em infinitivo. A disponibilidade do Pod e os limites inteiros são premissas do problema; não há comentário editorial sobre a ação correta nem tratamento singular de uma opção.',
'BAN-DS-14-0004':'Todas as alternativas contêm quatro inteiros em conjuntos com notação idêntica. A regra de fronteira foi explicitada para aplicação e não há conjunto assinalado ou cálculo apresentado como exemplo resolvido.',
'BAN-DS-15-0004':'Cinco permutações de dimensões de qualidade, com a mesma quantidade de termos. Os quatro achados descrevem o que se pede classificar; não contêm os rótulos de dimensão repetidos como resposta.',
}
assert len(public)==len(notes)==34 and {q['id'] for q in public}==set(notes)
target=BASE/'v01/primeiras-observacoes-pistas.json'
assert not target.exists()
target.parent.mkdir(parents=True,exist_ok=True)
data={'simulado':'SIM-004','responsavel':'/root/s4_aud_pistas','perfil':'PISTAS_DE_RESPOSTA','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','data':'2026-11-30','arquivoPublico':public_path.as_posix(),'gabaritosConsultadosNestaFase':False,'questoes':[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'observacao':notes[q['id']],'pistaImpeditivaIdentificada':False,'alternativaFavorecida':None} for q in public]}
target.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Primeiras observacoes das34 registradas antes dos gabaritos.')
