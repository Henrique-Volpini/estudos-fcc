import hashlib,json,re
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
OWNER='/root/s4_aud_estilo'
REFS={
 ('trt4',32):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt','orgao':'TRT da 4ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo001','pagina':8,'traco':'Contexto técnico de configuração do Spring Cloud seguido de cinco afirmações comparáveis sobre comportamento.'},
 ('trt4',33):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt','orgao':'TRT da 4ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo001','pagina':8,'traco':'Contexto Swagger com elementos A/B e pedido de identificação respectiva, respondido por cinco pares de anotações.'},
 ('trt4',41):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt','orgao':'TRT da 4ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo001','pagina':10,'traco':'Cenário PostgreSQL com comando direto para escolher uma instrução entre cinco comandos.'},
 ('trt4',42):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt','orgao':'TRT da 4ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo001','pagina':10,'traco':'Cinco fragmentos TypeScript como candidatos a uma declaração pedida no comando.'},
 ('trt4',43):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt','orgao':'TRT da 4ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo001','pagina':10,'traco':'Fragmento XML de entrada e pedido de representação JSON entre cinco fragmentos técnicos.'},
 ('trt4',57):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt','orgao':'TRT da 4ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2022,'caderno':'A14, Tipo001','pagina':13,'traco':'Cenário ICMP com comando de determinação de valor e cinco alternativas numéricas curtas.'},
 ('trf4',50):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trf4-2007-informatica-i001.txt','orgao':'TRF da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Informática','ano':2007,'caderno':'Cargo I, Tipo001, MODELO','pagina':8,'traco':'Enumeração de itens I/II/III e cinco alternativas de combinação vinculadas a um comando conceitual sobre SQL.'},
 ('trf4',18):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/trf4-2007-informatica-i001.txt','orgao':'TRF da 4ª Região','cargo':'Analista Judiciário — Área Apoio Especializado — Informática','ano':2007,'caderno':'Cargo I, Tipo001, MODELO','pagina':4,'traco':'Problema quantitativo de máquinas e produção com condições explícitas, comando de um valor e cinco alternativas numéricas.'},
 ('trt7',128172):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt','orgao':'TRT da 7ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2009,'caderno':'tipo e número original não obtidos; identificação por Q128172 no acervo','pagina':'paginação original não obtida','traco':'Texto associado em inglês e comando em português de interpretação contextual de uma expressão, com cinco alternativas em português.'},
 ('trt7',128174):{'arquivo':'Backend/Agents/conteudo/referencias-fcc/ingles-trt7-2009-referencia.txt','orgao':'TRT da 7ª Região','cargo':'Analista Judiciário — Tecnologia da Informação','ano':2009,'caderno':'tipo e número original não obtidos; identificação por Q128174 no acervo','pagina':'paginação original não obtida','traco':'Texto em inglês e comando em português para identificar informação compatível com a passagem, com cinco alternativas em português.'},
}
URLS={'trt4':'https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf','trf4':'https://www.trf4.jus.br/trf4/upload/arquivos/conc_servidores/gabaritos/Prova-I-Tipo-001.pdf','trt7':'https://www.qconcursos.com/questoes-de-concursos/provas/fcc-2009-trt-7-regiao-ce-analista-judiciario-tecnologia-da-informacao/questoes?discipline_ids%5B%5D=16'}
def read(p):return Path(p).read_text(encoding='utf-8-sig').replace('\r\n','\n')
def load(p):return json.loads(read(p))
def save(p,data):
 Path(p).parent.mkdir(parents=True,exist_ok=True)
 Path(p).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def emit(manifest_path,public_path,analyses,backup_name):
 manifest={r['id']:r for r in load(manifest_path)['questoes']}
 public={q['id']:q for q in load(public_path)}
 first={q['id']:q for q in load(BASE/'v01/primeiras-observacoes-estilo.json')}
 current=load(BASE/'retornos-estilo.json')
 save(BASE/'historico'/backup_name,current)
 results={r['id']:r for r in current['questoes']}
 proof=load(BASE/'v01/referencias-estilo-verificadas.json')
 for qid,analysis in analyses.items():
  row=manifest[qid];q=public[qid];obs=first[qid]
  refs,comparison,scenario,alternatives=analysis
  assert row['versao']=='v01' and qid not in results
  qt=read(ROOT/row['questao']);kt=read(ROOT/row['gabarito']);ct=read(ROOT/row['controle'])
  assert f'ID: {qid}' in qt and 'Versão: v01' in qt and re.search(r'^Versão atual completa:\s*v01\s*$',ct,re.M)
  assert qt.split('ENUNCIADO',1)[1].strip()==q['enunciado']+'\n\n'+'\n'.join(f'{k}) {v}' for k,v in q['alternativas'].items())
  sha=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest();assert sha==row['sha256Textos']
  references=[]
  sources=[]
  for key in refs:
   ref=REFS[key];sources.append(ref['arquivo'])
   qlabel=f'identificador Q{key[1]} do acervo, número original não obtido' if key[0]=='trt7' else f'questão {key[1]}'
   references.append(f"- FCC, {ref['orgao']}, {ref['cargo']}, {ref['ano']}, caderno {ref['caderno']}, {qlabel}, página: {ref['pagina']}. {ref['traco']} Fonte efetivamente lida: {ref['arquivo']} e origem verificável {URLS[key[0]]}.")
  english=qid.startswith('BAN-DS-16-')
  idioma='Inglês técnico: atendida comparação com exemplos reais FCC da competência de leitura em inglês; caderno original e paginação não obtidos foram assim identificados, sem preenchimento fictício.' if english else 'Item não pertencente a inglês técnico; comparação específica de idioma não se aplica.'
  extra='- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/auditoria/v01/referencia-ingles-trt7-2009.jpg — texto associado efetivamente inspecionado, além da leitura dos exemplos no acervo web.\n' if english else ''
  note='O localizador textual do autor contém um espaço em ti-a 14-001.txt; a fonte foi localizada pelo URL do PDF e pelo inventário fontes.json, e o caminho efetivo consultado é trt4-2022-ti-a14-001.txt. A divergência tipográfica não impediu conferir o exemplo e sua identidade.' if 'ti-a 14-001.txt' in kt else 'Nenhuma observação adicional de localização.'
  limits='Amostra secundária TRT7/2009 no acervo: número original, tipo de caderno e paginação não obtidos. O texto associado foi conferido visualmente e os comandos e cinco alternativas foram lidos no acervo público. Não se mede frequência atual, tamanho obrigatório do texto nem dificuldade equivalente ao Banestes.' if english else 'TRT4/2022 é cópia secundária registrada; TRF4/2007, quando usada, é cópia disponibilizada pelo órgão e de época anterior. A amostra sustenta os traços editoriais descritos, não incidência, integridade de um download direto da FCC, atualização técnica nem correção da resposta autoral.'
  text=f'''Simulado: SIM-004
Questão: {qid}
Versão examinada: v01
Responsável: {OWNER}
Perfil: ESTILO_FCC
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum
Escopo: avaliação editorial de conformidade em ESTILO_FCC; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {row['controle']} — identificação e versão completa.
- {row['questao']} — texto público v01 cotejado ao lote recebido.
- {public_path.relative_to(ROOT).as_posix()} — primeira leitura sem gabarito.
- {row['gabarito']} — apenas referências reais de estilo, após a primeira leitura.
- {'; '.join(dict.fromkeys(sources))} — exemplos FCC identificados abaixo e efetivamente lidos.
- Backend/Agents/conteudo/referencias-fcc/fontes.json — identificação e origem das cópias.
{extra}- Regras gerais de auditoria, modelo de parecer e perfil ESTILO_FCC em Backend/Agents/codex/agents/.

PRIMEIRA LEITURA SEM GABARITO
{obs['observacao']}
Observação registrada antes da leitura de referências/comentários: auditoria/v01/primeiras-observacoes-estilo.json, ID {qid}.

CRITÉRIOS EXAMINADOS
- Ordem de leitura: atendida; observação individual registrada antes de acessar referências do elaborador.
- Identidade, origem e leitura dos exemplos FCC: atendidas; dados verificáveis e características abaixo, com limites da amostra reconhecidos.
- Comando e estrutura do enunciado: atendidos. {comparison}
- Cenário e vocabulário: atendidos. {scenario}
- Construção das alternativas: atendida. {alternatives}
- Formato de código, dados e itens numerados quando aplicável: atendido, conforme análise individual; não se impõe a reprodução exata do formato de um exemplo.
- Coerência da aplicação e autoria: atendidas; há dados e condições autorais, sem mera troca de nomes ou números de uma referência.
- Limites editoriais: reconhecidos; não se infere frequência ou dificuldade estatística, não se impõe comprimento fixo nem se certifica conteúdo. {idioma}

ACHADOS
Nenhum achado impeditivo no escopo ESTILO_FCC.

REFERÊNCIAS DE ESTILO
{chr(10).join(references)}
Limites: {limits}
Observação de localização: {note}

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma pendência impeditiva em ESTILO_FCC. A fundamentação técnica pertence ao elaborador.

JUSTIFICATIVA DA DECISÃO
APROVADA em ESTILO_FCC porque todos os critérios editoriais pertinentes foram examinados e a comparação individual sustenta a construção da questão sem defeito impeditivo. Não há aprovação em nome dos outros perfis nem certificação técnica do gabarito.
'''
  target=ROOT/row['pasta']/'parecer-estilo-fcc.txt';assert not target.exists();target.write_text(text,encoding='utf-8')
  results[qid]={'id':qid,'versao':'v01','resultado':'APROVADA','parecer':target.relative_to(ROOT).as_posix(),'pendencias':'nenhuma no perfil ESTILO_FCC','sha256Textos':sha}
  proof['comparacoes'][qid]={'referencias':[{'origem':k[0],'questao':k[1]} for k in refs],'comparacao':comparison,'cenarioVocabulário':scenario,'alternativas':alternatives,'resultado':'APROVADA'}
 current['questoes']=sorted(results.values(),key=lambda r:manifest.get(r['id'],{}).get('numero',0))
 save(BASE/'retornos-estilo.json',current);save(BASE/'v01/referencias-estilo-verificadas.json',proof)
 print(f'{len(analyses)} pareceres emitidos; retorno atual com {len(results)} decisões.')
