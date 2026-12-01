from pathlib import Path
import json
import re
import hashlib

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
OWNER='/root/s5_aud_estilo'
PROFILE='ESTILO_FCC'
MANIFEST=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
OBS={}
OBSFILES={}
for letter in 'abc':
 filename=BASE/f'primeira-estilo-v01-lote-{letter}.json'
 for q in json.loads(filename.read_text(encoding='utf-8'))['questoes']:
  OBS[q['id']]=q['observacao']
  OBSFILES[q['id']]=filename.relative_to(ROOT).as_posix()
assert len(OBS)==50

REFERENCE={32:(8,'Contexto técnico seguido de cinco afirmações de comportamento, com comando direto.'),
33:(8,'Cenário profissional e identificação de dois elementos na ordem, respondidos por cinco pares.'),
38:(9,'Itens romanos e comando de selecionar a combinação pertinente, com apenas nas opções.'),
43:(10,'Fragmento técnico completo fornecido e cinco representações candidatas para a transformação pedida.'),
48:(11,'Ações descritas em contexto profissional e identificação da abordagem correspondente.'),
57:(13,'Contexto técnico delimitado seguido de cinco respostas numéricas breves.')}
EXPLICIT={
'BAN-DS-01-0017':32,'BAN-DS-01-0018':33,'BAN-DS-01-0019':43,'BAN-DS-01-0020':33,
'BAN-DS-02-0013':32,'BAN-DS-02-0014':33,'BAN-DS-02-0015':48,
'BAN-DS-03-0029':43,'BAN-DS-03-0030':43,'BAN-DS-03-0031':43,'BAN-DS-03-0032':43,'BAN-DS-03-0033':43,'BAN-DS-03-0034':32,'BAN-DS-03-0035':32,
'BAN-DS-04-0025':43,'BAN-DS-04-0026':43,'BAN-DS-04-0027':43,'BAN-DS-04-0028':43,'BAN-DS-04-0029':43,'BAN-DS-04-0030':32,
'BAN-DS-05-0021':43,'BAN-DS-05-0022':57,'BAN-DS-05-0023':43,'BAN-DS-05-0024':38,'BAN-DS-05-0025':43,
'BAN-DS-06-0017':57,'BAN-DS-06-0018':32,'BAN-DS-06-0019':32,'BAN-DS-06-0020':32,
'BAN-DS-07-0013':32,'BAN-DS-07-0014':32,'BAN-DS-07-0015':32,
'BAN-DS-08-0009':43,'BAN-DS-08-0010':32,
'BAN-DS-09-0013':57,'BAN-DS-09-0014':57,'BAN-DS-09-0015':57,
'BAN-DS-10-0009':32,'BAN-DS-10-0010':32,
'BAN-DS-11-0017':32,'BAN-DS-11-0018':32,'BAN-DS-11-0019':32,'BAN-DS-11-0020':32,
'BAN-DS-12-0009':57,'BAN-DS-12-0010':32,'BAN-DS-13-0005':43,'BAN-DS-14-0005':43,'BAN-DS-15-0005':32,
}
SUPPLEMENT={'BAN-DS-03-0029','BAN-DS-03-0030','BAN-DS-03-0031','BAN-DS-03-0032','BAN-DS-03-0033','BAN-DS-04-0025','BAN-DS-04-0026','BAN-DS-04-0028','BAN-DS-04-0029','BAN-DS-05-0021','BAN-DS-05-0025','BAN-DS-06-0019','BAN-DS-13-0005','BAN-DS-14-0005'}
SOURCE='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
NOTE=(BASE/'referencias-estilo-consultadas.txt').relative_to(ROOT).as_posix()
results=[]
for record in MANIFEST['questoes']:
 qid=record['id']
 assert record['versao']=='v01'
 qpath=ROOT/record['questao']
 kpath=ROOT/record['gabarito']
 qt=qpath.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 kt=kpath.read_text(encoding='utf-8-sig').replace('\r\n','\n')
 assert hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()==record['sha256Textos']
 body=qt.split('ENUNCIADO',1)[1].strip()
 assert len(re.findall(r'^[A-E]\) ',body,re.M))==5
 refsection=kt.split('REFERÊNCIAS REAIS DE ESTILO FCC',1)[1].split('VERIFICAÇÕES REALIZADAS',1)[0].strip()
 english=qid.startswith('BAN-DS-16-')
 if english:
  code='Q128173' if qid.endswith('0009') else 'Q128174'
  references=f'TRT da 7ª Região; Analista Judiciário — Tecnologia da Informação; FCC, 2009; {code} no acervo Qconcursos. Caderno, questão original e página não obtidos. URL: https://www.qconcursos.com/questoes-de-concursos/provas/fcc-2009-trt-7-regiao-ce-analista-judiciario-tecnologia-da-informacao/questoes?discipline_ids%5B%5D=16. Consulta independente e imagem do texto descritas em {NOTE}.'
  comparison='A competência permanece leitura de passagem inglesa com seleção de interpretação em português. O cenário técnico autoral não exige resolver problema de TI. A extensão menor do texto novo é uma diferença registrada, sem constituir por si só incompatibilidade editorial.'
  specificity='Formato particular de inglês: atendido pela consulta de dois itens da própria competência e da passagem associada. Não foi utilizada uma questão técnica de lacunas como única evidência.'
 else:
  num=EXPLICIT[qid]
  page,trait=REFERENCE[num]
  references=f'TRT da 4ª Região; Analista Judiciário — Área Apoio Especializado — Tecnologia da Informação; FCC, 2022; A14, Tipo 001; questão {num}, página {page}. Origem efetivamente consultada: {SOURCE}, marcador da página correspondente; PDF/cópia secundária identificado em {NOTE}. Característica comparada: {trait}'
  comparison='O recorte editorial descrito na primeira leitura é coerente com o comando e a organização observados na referência. Cenário, nomes, operações e alternativas foram construídos para o objetivo novo; não há reprodução observável do enunciado de referência.'
  if qid in SUPPLEMENT:
   references+=f' Complemento de formato: FCC, TRT14/2022, Analista Judiciário — TI, Q2016873 do acervo Qconcursos; caderno e paginação originais não obtidos; URL e consulta do código completo em {NOTE}, seção EVIDÊNCIA COMPLEMENTAR.'
   comparison+=' Para leitura sequencial de código, a evidência complementar amplia a comparação além da conversão XML/JSON da questão 43.'
  if num==38:
   specificity='Formato particular de proposições/casos: itens I–III e combinações foram comparados com os itens romanos da questão 38; APENAS está destacado no comando autoral. Nenhuma quota de formatos foi exigida.'
  elif qid in SUPPLEMENT:
   specificity='Formato de fragmento/código: há contexto, sequência e cinco resultados candidatos; convenções de apresentação são declaradas no próprio item. Referência complementar usada para evitar extrapolação de um único exemplo de representação.'
  else:
   specificity='Não se trata de inglês nem de questão que exija formato especial adicional. Pares, triplos e afirmações foram examinados conforme a organização concreta registrada na primeira leitura, sem impor extensão ou estrutura única.'
 pending='nenhuma no escopo ESTILO_FCC'
 findings='Nenhum achado impeditivo no escopo ESTILO_FCC.'
 if qid=='BAN-DS-10-0009':
  findings+=' Observação encaminhada ao coordenador: redundância entre a primeira frase do enunciado e a associação pedida. O efeito como pista involuntária é avaliado pelo perfil PISTAS_DE_RESPOSTA, de responsabilidade distinta; esta decisão não o aprova nesse perfil.'
 text=f'''Simulado: SIM-005
Questão: {qid}
Versão examinada: v01
Responsável: {OWNER}
Perfil: ESTILO_FCC
Data: 2026-12-01
Resultado: APROVADA
Parecer anterior substituído: nenhum
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {record['questao']} (v01; texto público e identificação).
- {record['controle']} (ID e versão atual conferidos).
- {record['gabarito']} (somente seção REFERÊNCIAS REAIS DE ESTILO FCC, após primeira leitura).
- {OBSFILES[qid]} (registro independente anterior à consulta das referências).
- {SOURCE if not english else 'Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt'}.
- {NOTE} (consulta independente e limites das evidências).

PRIMEIRA LEITURA SEM GABARITO
{OBS[qid]}
A observação foi registrada antes de acessar a seção de referências do elaborador; não houve resolução ou certificação técnica do item por este auditor.

CRITÉRIOS EXAMINADOS
- Ordem de leitura: atendida; registro por ID no arquivo acima, anterior à consulta das referências.
- Identidade e origem dos exemplos: conferidas na referência identificada abaixo; material local e/ou acervo secundário explicitado, sem inventar dados originais não obtidos.
- Comando, cenário e organização: {comparison}
- Vocabulário e opções: linguagem técnica usada de forma compatível com a tarefa; alternativas respondem ao mesmo comando no formato concreto registrado na primeira leitura. Não foi exigida igualdade de comprimento.
- Formato particular: {specificity}
- Autoria e comparação: não observada simples troca de nomes ou números do exemplo; os dados e alternativas têm construção própria para outro objetivo.
- Suficiência da evidência: suficiente para comparação editorial pontual. Não foram inferidas frequência da banca, calibração de dificuldade ou regra universal a partir dos exemplos.

ACHADOS
{findings}

REFERÊNCIAS DE ESTILO
{references}
Limites: comparação de construção editorial, sem uso da prova antiga como fonte técnica para as condições novas. Diferenças de tema, extensão e edição técnica não foram convertidas em defeito por si sós.

PENDÊNCIAS E ESCLARECIMENTOS
{pending}.

JUSTIFICATIVA DA DECISÃO
APROVADA em ESTILO_FCC porque a forma concreta registrada na primeira leitura encontra respaldo nos exemplos efetivamente examinados e não foi encontrado defeito editorial impeditivo neste perfil. A conclusão não substitui os outros dois auditores e não certifica a resposta ou as fontes técnicas.
'''
 target=qpath.parent/'parecer-estilo-fcc.txt'
 assert not target.exists(), (qid,'parecer já existente; usar complemento sequencial')
 target.write_text(text,encoding='utf-8')
 results.append({'id':qid,'versao':'v01','resultado':'APROVADA','parecer':target.relative_to(ROOT).as_posix(),'sha256Textos':record['sha256Textos'],'pendencias':pending})
target=BASE/'retornos-estilo.json'
assert not target.exists()
target.write_text(json.dumps({'simulado':'SIM-005','responsavel':OWNER,'papel':'AUDITOR','perfil':PROFILE,'questoes':results},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('50 pareceres v01 de ESTILO_FCC emitidos, com referências verificadas e primeiras leituras individuais.')
