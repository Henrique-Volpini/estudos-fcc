"""Materializa decisões individuais do auditor após as duas fases de leitura."""
import hashlib
import json
import re
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
spec=spec_from_file_location('primeira_fase',BASE/'auditor-estilo.py')
first=module_from_spec(spec);spec.loader.exec_module(first)
OBS=first.OBS
COMP={
1:'A questão 48 de TRT4/2022 apresenta uma prática de testes por suas características e cinco abordagens. O item autoral usa o mesmo percurso de cenário de engenharia para alternativas concorrentes de conduta, sem reproduzir as etapas da integração descritas na prova.',
2:'A questão 32 delimita um mecanismo de configuração e compara cinco afirmações a seu respeito. Aqui o mecanismo é a composição UML e o cenário acrescenta uma sequência de objetos; mantém-se comando único e cinco descrições de consequência.',
3:'Em TRT4/2022, questão 32, a introdução funcional antecede cinco afirmações técnicas. O item low-code conserva essa organização, com contexto de publicação e alternativas que contrastam responsabilidades; nomes, situação e providências são autorais.',
4:'O contraste entre propriedades de um mecanismo na questão 32 serve de referência para cinco registros de um atributo. A mudança para listas de campos é coerente com o objetivo documental; não se exige identidade de assunto nem de extensão.',
5:'A questão 57 fornece um contexto de protocolo e solicita um valor entre cinco números. O item de TCO mantém comando numérico final e unidade comum nas respostas, acrescentando dados financeiros próprios que não reproduzem o exemplo.',
6:'A questão 57 respalda cenário seguido de resultado a selecionar. A tabela e os conjuntos de iniciativas do item autoral são uma adaptação explícita: as cinco respostas são escolhas comparáveis, sem fingir que a referência mede incidência de otimização de portfólio.',
7:'O cenário de TI e as cinco afirmações de TRT4/2022, questão 32, sustentam a forma de comparar condutas. As três necessidades de comunicação dão função ao contexto, e todas as opções respondem ao mesmo planejamento solicitado.',
8:'A questão 43 apresenta um fragmento XML e cinco representações candidatas em JSON. No item Python, código e saídas ocupam as mesmas posições editoriais de material técnico e representações alternativas; a comparação é da organização, sem afirmar equivalência de conteúdo ou execução.',
9:'A disposição de fragmento técnico seguido de cinco representações da questão 43 é aplicada a programa Java e saídas curtas. O bloco contém ponto de entrada, e as alternativas mantêm uma convenção textual única, preservando o comando objetivo.',
10:'O material técnico e as cinco alternativas da questão 43 respaldam a organização do programa C#. A hipótese de não compilação é apresentada como resultado possível do programa, sem quebrar o comando; não há exigência editorial de que todas as opções sejam somente números.',
11:'O programa C e os cinco pares de saída mantêm a relação entre fragmento técnico e resultado candidato observada na questão 43. A referência é de representação XML/JSON, limite que é registrado; o formato autoral não reproduz o fragmento nem seus dados.',
12:'A apresentação da questão 43, com material técnico e cinco representações, é coerente com o bloco PHP e as cinco strings de saída. O vocabulário de versão e instruções delimita a leitura, e a notação das respostas é uniforme.',
13:'A questão 32 usa um contexto de microsserviços para cinco descrições técnicas. O item de dependência usa um problema de módulo com cinco reorganizações, conservando o plano de análise e a ligação direta das opções ao objetivo expresso.',
14:'A questão 49 descreve uma necessidade de teste em código e pede uma abordagem específica. O item autoral também parte de uma necessidade de teste, mas compara estratégias de controle do relógio; não copia a descrição de anotação Mockito.',
15:'O bloco de dados e a consulta cumprem o papel do fragmento técnico da questão 43; as opções são representações tabulares do resultado, no mesmo estilo de seleção de uma entre cinco estruturas candidatas.',
16:'Como na questão 43, há um fragmento técnico explicitado e representações alternativas a selecionar. O item SQL usa IDs e multiplicidades em vez de objetos JSON, mantendo paralelismo e comando de resultado.',
17:'A questão 33 explicita duas entidades e solicita sua correspondência na ordem indicada. A pergunta por quantidade e maior nível usa essa construção de par ordenado, com a consulta fornecida como cenário técnico.',
18:'A questão 57 sustenta o comando numérico final e cinco valores escalares. O item PL/SQL acrescenta um bloco completo em vez de contexto de protocolo; a adaptação preserva clareza de pedido e comparabilidade das respostas.',
19:'Na questão 33, dois componentes são perguntados com ordem expressa. Aqui os dois totais de tabelas são pedidos na mesma construção, após DDL e eventos que identificam o cenário; as cinco respostas são pares homogêneos.',
20:'A questão 32 compara cinco descrições de organização técnica em um cenário único. O item relacional conserva essa seleção entre propostas, usando notação de esquemas em todas as alternativas e fornecendo as dependências antes do comando.',
21:'A questão 43 usa fragmento de marcação e cinco representações candidatas. O formulário autoral e seus pares nome/valor aplicam coerentemente essa organização a outro efeito da marcação; as opções permanecem no mesmo nível de descrição.',
22:'A questão 33 fixa a ordem de componentes e apresenta combinações. O grid autoral estende a correspondência a três larguras e explicita a ordem no comando, com triplas uniformes; essa extensão não constitui defeito editorial.',
23:'O código Node.js é um fragmento técnico seguido de alternativas de comportamento, na organização geral da questão 43. Embora a referência compare representações, o item preserva fonte, condições e respostas comparáveis, sem copiar a transformação XML/JSON.',
24:'A questão 44 apresenta um requisito de interface e cinco instruções candidatas. O item HTML faz a mesma seleção por sintaxe a partir de um requisito de associação explícita, com fragmentos próprios de label e input.',
25:'A questão 33 pede dois componentes na ordem indicada. O item XML conserva o pedido de par ordenado, com documento completo para dar função à identificação dos dois namespaces.',
26:'A questão 32 oferece cenário de mecanismo e cinco afirmações sobre sua organização. O item DDD também restringe uma responsabilidade e compara cinco formas de implementá-la, com contexto próprio e opções no mesmo plano.',
27:'Cenário, objetivo e cinco descrições técnicas seguem a construção da questão 32. A sucessão de falha e reentrega é necessária ao pedido, e todas as opções tratam o processamento no sistema delimitado, sem digressão de formato.',
28:'A questão 50, sobre responsabilidade de camada no MVC, sustenta o vínculo entre arquitetura e papel de camada. O item autoral explicita a sua própria política e representa as cinco propostas por fluxos; como apoio de organização, a questão 43 mostra seleção entre representações técnicas. Não se presume uma regra universal de desenho de camadas.',
29:'A questão 32 compara afirmações em um cenário de microsserviços. A saga autoral usa duas etapas numeradas para preparar o cenário e cinco providências após a falha, mantendo a relação direta entre condição e comando.',
30:'O controle de configuração de TRT4/2022, questão 32, dá referência editorial particularmente próxima: cenário de configuração e cinco tratamentos ou descrições. A divergência de réplicas e o processo de revisão são elementos autorais.',
31:'O fragmento técnico da questão 43 e suas cinco alternativas respaldam a apresentação do Dockerfile. Aqui as opções são descrições de cache, com premissas antes do comando, mantendo legibilidade e uma única dimensão de análise.',
32:'A questão 57 combina contexto técnico, dados e resultado numérico a identificar. O item canário acrescenta decisões justificadas pelos dados, em cinco opções comparáveis; a referência não é usada como alegação de frequência de questões de cálculo.',
33:'O comando de valor da questão 57 é aplicado a três instantes de conclusão. Processos e condições são apresentados em ordem, e a expressão respectivamente fixa a leitura das triplas; não há necessidade de copiar a quantidade de campos do exemplo.',
34:'A questão 32 oferece introdução funcional e cinco afirmações técnicas. A comparação entre dois ambientes de isolamento usa a mesma estrutura, com os mesmos sujeitos em todas as opções e condições próprias do cenário.',
35:'O item ARP mantém o cenário de TI, o comando direto e as cinco descrições de comportamento observados na questão 32. Os dados de rede cumprem papel explícito e não há comentário de resolução no enunciado.',
36:'A questão 57 é exemplo de questão de protocolo cujo comando pede valor numérico e alternativas curtas. O item TCP usa justamente essa construção, com segmentos e hipóteses próprios e cinco números candidatos.',
37:'A organização de cenário mais cinco afirmações da questão 32 é aplicada ao serviço UDP. As alternativas usam a mesma dimensão de propriedades do transporte, sem inserir comandos ou formatos de resposta incompatíveis.',
38:'A questão 58 traz um contexto de QoS e opções com termos técnicos e sua caracterização. O item autoral compara dois comportamentos rotulados e mantém a associação entre rótulos e descrições em todas as alternativas.',
39:'A questão 33 solicita dois elementos em ordem expressa e oferece pares. O item de correio preserva esse comando e a construção das cinco respostas, com serviços e siglas próprios.',
40:'O item WAF parte de limites de um mecanismo e pede controle adicional, seguido de cinco providências. Essa construção corresponde à introdução funcional e alternativas técnicas da questão 32, sem reprodução de seus recursos de configuração.',
41:'O cenário de mecanismo e cinco afirmações da questão 32 é aplicado à decisão de acesso. Todas as opções expressam atuação do mesmo mecanismo sob a condição apresentada, em vocabulário institucional consistente.',
42:'O contraste de capacidades técnicas da questão 32 sustenta cinco afirmações comparativas sobre sensores. A identificação X/Y é suficiente para ligar cada proposição ao contexto, sem acrescentar um formato estranho ao comando.',
43:'Assim como a questão 32 apresenta um objetivo funcional e alternativas técnicas, o item OWASP apresenta exposições e cinco medidas. O pedido continua único, e os termos técnicos são inseridos no contexto da aplicação.',
44:'A questão 33 apresenta dois componentes com ordem de correspondência. As iniciativas I e II e os pares de estratégias usam a mesma forma, com construção direta e sem copiar as anotações de API da referência.',
45:'O serviço e a sequência de falha compõem cenário técnico seguido de cinco providências, formato compatível com a questão 32. A observação de cobertura com a questão 27 foi enviada à coordenação separadamente e não é um defeito certificado do estilo deste item.',
46:'A questão 47 descreve uma necessidade administrativa e pede um comando entre cinco. O item Git conserva esse percurso, acrescentando histórico e condições para delimitar o comando, com todas as opções escritas como comandos.',
47:'A questão 48 apresenta uma necessidade de teste por características antes de cinco abordagens. O item de integração usa contrato e evidência esperada como delimitadores para comparar cinco procedimentos, sem reproduzir os passos da referência.',
48:'A questão 52 pergunta três elementos em ordem e oferece cinco triplas. O item de controle de acesso aplica essa construção a mecanismos I, II e III descritos, com termos em ordem consistente em cada opção.',
49:'No acervo TRT7/2009, Q128173 associa texto em inglês a comando de compreensão e cinco consequências em português. A imagem do texto associado e as alternativas foram consultadas; o texto de dashboard usa conteúdo inteiramente distinto e pede consequência de uma condição explícita.',
50:'No acervo TRT7/2009, Q128171 pergunta o significado contextual de um verbo inglês com cinco opções em português. O texto associado foi inspecionado na imagem do acervo. A questão retains segue o formato lexical contextual, com parágrafo e expressões autorais.',
}
REF_TRAITS={32:'Introdução funcional de um mecanismo de configuração seguida de cinco afirmações técnicas sobre o mesmo objeto.',33:'Dois componentes de documentação de API e comando de correspondência em ordem fixa, com cinco pares.',43:'Fragmento XML seguido de pedido de representação JSON entre cinco estruturas candidatas.',44:'Requisito de interface e escolha entre cinco instruções de sintaxe semelhante.',47:'Necessidade administrativa e seleção de um comando entre cinco linhas.',48:'Características de uma abordagem de teste seguidas de seleção entre cinco abordagens.',49:'Necessidade de testabilidade em código e identificação da ferramenta ou abordagem aplicável.',50:'Contexto arquitetural e escolha da camada associada à responsabilidade descrita.',52:'Três lacunas e comando de correspondência em ordem, com cinco triplas.',57:'Contexto de protocolo, comando para identificação de valor e cinco alternativas numéricas curtas.',58:'Contexto de QoS e cinco descrições que combinam termos técnicos e características.'}

def read(p):return p.read_text(encoding='utf-8-sig').replace('\r\n','\n')
def load(p):return json.loads(read(p))
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':
    initial=load(BASE/'auditoria/v01/primeiras-observacoes-estilo.json')
    assert len(initial['questoes'])==50
    manifest=load(BASE/'auditoria/v01/manifesto.json')
    data={q['id']:q for p in (BASE/'entregas').glob('*.json') for q in load(p)['questoes']}
    source_path='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
    sources=load(ROOT/'Backend/Agents/conteudo/referencias-fcc/fontes.json')
    source2022=next(s for s in sources['fontes'] if s['id']=='trt4-2022-ti-a14-001')
    assert hashlib.sha256((ROOT/source2022['arquivo']).read_bytes()).hexdigest()==source2022['sha256']
    returns=[]
    references=[]
    for row in manifest['questoes']:
        q=data[row['id']];n=row['numero']
        assert q['versao']==row['versao']=='v01'
        folder=ROOT/row['pasta']
        question=folder/'questao.txt';key=folder/'gabarito-comentado.txt'
        sha=hashlib.sha256((read(question)+'\0'+read(key)).encode('utf-8')).hexdigest()
        assert sha==row['sha256Textos'],(q['id'],'texto mudou')
        ct=read(ROOT/row['controle'])
        assert q['id'] in ct and re.search(r'^Versão atual completa:\s*v01\s*$',ct,re.M)
        ref=q['referenciasEstilo'][0]
        if n<49:
            refpath=source_path
            trait=REF_TRAITS[ref['questao']]
            origin=f"{source2022['url']}; extração local {source_path}; arquivo PDF com SHA256 conferido contra fontes.json. Origem é cópia secundária, sem certificação de integridade oficial da FCC."
            locator=f"TRT da 4ª Região, Analista Judiciário — Área Apoio Especializado — Especialidade Tecnologia da Informação, 2022, A14, Tipo 001, questão {ref['questao']}, página {ref['pagina']}."
            limits='A amostra comprova somente traços editoriais localizados; não mede frequência de formatos, equivalência ao concurso-alvo, dificuldade nem correção técnica. Diferenças de assunto, número de campos ou comprimento não constituem, por si, incompatibilidade.'
        else:
            refpath='Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt'
            trait='Texto em inglês acompanhado de comando e cinco alternativas em português, com objetivo de compreensão da língua.'
            origin=ref['origem']+'; consulta web do próprio auditor em 30/11/2026, itens Q128171 e Q128173 e imagem associada https://s3.amazonaws.com/qcon-assets-production/images/provas/1238/Imagem%20003.jpg; cópia de inspeção em '+(BASE/'auditoria/v01/referencia-ingles-trt7-2009.jpg').relative_to(ROOT).as_posix()
            locator=f"TRT da 7ª Região, Analista Judiciário — Tecnologia da Informação, 2009; identificador do acervo {ref['questao']}; caderno e página do PDF original indisponíveis."
            limits='Identificador do acervo secundário não é numeração original. A consulta permite comparar competência, comando e alternativas, sem inventar caderno, página ou frequência atual. Os textos do simulado são autorais e distintos do texto jornalístico da referência.'
        outcome='APROVADA'
        report=folder/'parecer-estilo-fcc.txt'
        assert not report.exists(), 'Parecer anterior não pode ser sobrescrito'
        extra=''
        if n==28:
            extra='\n- Apoio adicional consultado: TRT4/2022, A14, Tipo 001, questão 43, página 10; seleção entre representações técnicas após fragmento.\n'
        text=f'''Simulado: SIM-003
Questão: {q['id']}
Versão examinada: v01
Responsável: /root/aud_estilo
Perfil: ESTILO_FCC
Data: 2026-11-30
Resultado: {outcome}
Parecer anterior substituído: nenhum
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {row['controle']}
- {row['questao']} — v01, texto público.
- {row['gabarito']} — v01, somente seção de referências de estilo.
- {refpath}
- Backend/Agents/conteudo/referencias-fcc/fontes.json
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/auditoria/v01/primeiras-observacoes-estilo.json

PRIMEIRA LEITURA SEM GABARITO
{OBS[n]}
Essa observação foi registrada antes da consulta às referências do elaborador. Não se resolveu a questão nem se procurou certificar a resposta.

CRITÉRIOS EXAMINADOS
- Sequência de leitura: atendida; primeira fase pública registrada individualmente antes da leitura adicional de estilo.
- Identidade e origem da referência: atendidas dentro dos limites abaixo; exemplo efetivamente consultado, sem presumir que a lista do elaborador substitui sua leitura.
- Tipo de comando e cenário: atendidos; {COMP[n]}
- Vocabulário, organização e alternativas: atendidos no escopo editorial; {OBS[n]}
- Formato particular: {'compreensão de língua inglesa comparada a questões de inglês do acervo TRT7/2009, sem usar isoladamente referência de conhecimento técnico.' if n>=49 else 'o material técnico, as tabelas, as tuplas ou a notação de comandos, quando presentes, foram comparados como organização editorial; não se executou código nem se certificou o conteúdo.'}
- Autoria e aplicação coerente dos traços: atendidas; não se identificou reprodução do texto ou dos dados dos exemplos consultados. Não se impôs formato universal, extensão fixa ou quota de modelos.

ACHADOS
Nenhum achado impeditivo no escopo ESTILO_FCC.

REFERÊNCIAS DE ESTILO
- {locator}
- Origem verificável: {origin}
- Traço observado pelo auditor: {trait}
- Comparação com esta questão: {COMP[n]}
- Limites: {limits}
{extra}
PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma impeditiva neste perfil. A aprovação não substitui os demais auditores nem a responsabilidade técnica do elaborador.

JUSTIFICATIVA DA DECISÃO
APROVADA exclusivamente em ESTILO_FCC: a leitura individual e a comparação com os exemplos identificados sustentam a construção editorial descrita. Não se identificou defeito impeditivo de comando, cenário, estrutura ou aplicação dos traços da amostra. Não há certificação técnica do gabarito, das normas ou dos resultados.
'''
        report.write_text(text,encoding='utf-8')
        returns.append({'id':q['id'],'versao':'v01','resultado':outcome,'parecer':report.relative_to(ROOT).as_posix(),'pendencias':'nenhuma no escopo ESTILO_FCC','sha256Textos':sha})
        references.append({'id':q['id'],'versao':'v01','referencia':locator,'origem':origin,'comparacao':COMP[n]})
    save(BASE/'auditoria/retornos-estilo.json',{'simulado':'SIM-003','responsavel':'/root/aud_estilo','perfil':'ESTILO_FCC','questoes':returns})
    save(BASE/'auditoria/v01/referencias-estilo-verificadas.json',{'responsavel':'/root/aud_estilo','questoes':references})
    print('50 pareceres individuais ESTILO_FCC salvos; 50 APROVADA na versão v01. Sem certificação técnica.')
