import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
OBS={
1:'Cenário de manutenção em XP, condições explícitas de preservação e comando de conduta; cinco ações em infinitivo com desenvolvimento semelhante.',
2:'Modelo UML delimitado por objetos nomeados e sequência de operações; comando de consequência e cinco descrições comparáveis do ciclo de vida.',
3:'Cenário institucional de plataforma visual com integração e publicação; comando de responsabilidade e cinco providências desenvolvidas em frases.',
4:'Divergência concreta na interpretação de atributo; comando documental e cinco registros de dicionário organizados em campos paralelos.',
5:'Tabela de custos narrada com inclusões e horizonte explícitos; comando pede valor; cinco respostas monetárias breves. Não houve recálculo.',
6:'Regra de seleção declarada, tabela de iniciativas e restrições; cinco combinações nominais; exige aplicação da regra, sem discurso introdutório excessivo.',
7:'Três públicos de projeto com necessidades próprias; comando de planejamento e alternativas de providências comunicacionais.',
8:'Versão da linguagem, código curto completo e pedido de valor exibido; alternativas são listas com notação homogênea.',
9:'Programa Java completo, ambiente e execução delimitados; comando de saída e cinco sequências curtas.',
10:'Programa C# completo com interface, classe e ponto de entrada; quatro saídas e uma hipótese de compilação, apresentação adequada ao comando de resultado.',
11:'Programa C completo, repetição e condição legíveis; comando de saída e alternativas no mesmo formato numérico com separador.',
12:'Código PHP com versão declarada e dados locais; pedido de texto exibido; cinco strings preservam o padrão de separadores.',
13:'Problema de acoplamento com objetivo de reorganização; alternativas descrevem mudanças estruturais comparáveis.',
14:'Dependência de relógio e condições de teste descritas; comando de isolamento e cinco ações do mesmo tipo, sem comentários do autor no texto público.',
15:'Tabela de dados, consulta completa e ordenação expressa; comando pede linhas e alternativas usam tuplas em apresentação uniforme.',
16:'Duas tabelas descritas com consulta e ordenação; cinco conjuntos ou sequências de identificadores, incluindo indicação de multiplicidade.',
17:'Hierarquia finita, tabela e consulta recursiva; comando numérico com dois resultados e alternativas de pares.',
18:'Bloco PL/SQL completo e condição inicial de tabela vazia; comando pede valor exibido; cinco resultados escalares.',
19:'DDL, dados e comando de exclusão fornecidos; comando pede dois totais e alternativas de pares. Relações e nomes permanecem consistentes no texto.',
20:'Relação e dependências fornecidas antes do objetivo; cinco decomposições na mesma notação de esquemas relacionais.',
21:'Fragmento HTML e ação do usuário delimitados; alternativas apresentam pares nome/valor no mesmo vocabulário da submissão.',
22:'Versão Bootstrap, premissas de CSS e fragmento do grid; pergunta por três quantidades e alternativas de triplas.',
23:'Código com importação e execução identificadas, cenário de rejeição declarado; cinco descrições de resultado acompanhadas de motivo.',
24:'Requisito de associação explícita declarado; cinco fragmentos HTML compactos e comparáveis, sem mistura com comentários de resolução.',
25:'Documento XML completo com namespaces e comando de correspondência; cinco pares em notação homogênea.',
26:'Regra de agregado e necessidade de preservação claramente delimitadas; cinco organizações de responsabilidade no mesmo plano de abstração.',
27:'Sequência de consumo, confirmação e falha com condições expressas; alternativas são ações de processamento com consequência pretendida.',
28:'Política local de camadas declarada e operação de inclusão; alternativas em setas são homogêneas e respondem ao fluxo pedido.',
29:'Duas etapas numeradas e falha definitiva; comando pede atuação e as alternativas apresentam providências relativas aos serviços.',
30:'Divergência entre configuração declarada e ambiente com regra de revisão; alternativas são tratamentos operacionais comparáveis.',
31:'Dockerfile legível com cenário entre builds cuidadosamente delimitado; alternativas descrevem possibilidade de reutilização de cache.',
32:'Política com métricas e janela descrita, dados de duas versões; cinco decisões acompanhadas de justificativa. Não houve conferência de cálculos.',
33:'Processos, ordem, quantum e custo de troca definidos; comando pede instantes e cinco triplas numéricas.',
34:'Duas formas de isolamento descritas no ambiente Linux; comando de comparação com cinco proposições paralelas sobre kernels.',
35:'Cenário de rede com rotas e ausência de mecanismos alternativos; comando de transmissão e cinco procedimentos sobre MAC e IP.',
36:'Conexão e segmentos apresentados em sequência, sem flags especiais; comando pede campo e cinco valores numéricos.',
37:'Transmissão por datagramas e limites da aplicação descritos; cinco proposições comparáveis sobre o serviço de transporte.',
38:'Duas configurações rotuladas I e II, seguidas de pedido de correspondência; alternativas mantêm ordem de conceitos e descrições.',
39:'Dois serviços requeridos em texto corrido; comando de protocolos e alternativas de pares de siglas.',
40:'Limites do controle existente e requisito adicional explicitados; cinco medidas de implementação em formato paralelo.',
41:'Estado de dispositivo e regra de acesso fornecidos; comando de atuação do mecanismo com cinco decisões fundamentadas.',
42:'Dois sensores rotulados X e Y e capacidades declaradas; cinco comparações de comportamento para os mesmos sujeitos.',
43:'Lista curta de exposições em produção e categoria de referência; comando de ação e cinco medidas comparáveis.',
44:'Duas iniciativas rotuladas I e II com suas características; comando de classificação e cinco pares de termos técnicos.',
45:'Serviço de fila, sequência de falha e restrição transacional explícitos; cinco providências para um resultado de negócio delimitado.',
46:'Histórico de commits e exigências de preservação fornecidos; comando pede comando Git e cinco linhas de comandos em notação uniforme.',
47:'Contrato monetário, problema e ambiente de teste descritos; alternativas são procedimentos de verificação de integração.',
48:'Três mecanismos numerados e pedido de correspondência; cinco triplas de conceitos com ordem comparável.',
49:'Texto técnico autoral em inglês seguido de pergunta de compreensão em português; alternativas são consequências textuais em português.',
50:'Texto técnico autoral em inglês seguido de pergunta lexical contextual; cinco expressões verbais em português, estrutura própria de vocabulário em contexto.',
}

def load(p): return json.loads(p.read_text(encoding='utf-8-sig'))
def save(p,data): p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':
    public=[]
    for p in sorted((BASE/'auditoria/v01').glob('publico-*.json')): public.extend(load(p))
    assert len(public)==50 and len({q['id'] for q in public})==50
    save(BASE/'auditoria/v01/primeiras-observacoes-estilo.json',{'simulado':'SIM-003','responsavel':'/root/aud_estilo','perfil':'ESTILO_FCC','fase':'Primeira leitura pública concluída antes do acesso às referências ou aos comentários do elaborador','questoes':[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'observacao':OBS[q['numero']]} for q in public]})
    print('50 observações da primeira leitura salvas; sem consulta ao gabarito.')
