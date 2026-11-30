"""Materializa os pareceres de /root/aud_redacao após leitura individual das 50 questões."""
import hashlib
import json
from pathlib import Path
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8'))
observations={q['id']:q for q in json.loads((BASE/'v01/primeiras-observacoes-redacao.json').read_text(encoding='utf-8'))}

FINDINGS={
    'BAN-DS-04-0018':{
        'local':'gabarito-comentado.txt, ANÁLISE INDIVIDUAL DAS ALTERNATIVAS, comentário B: “remove o código do equipamento”.',
        'problema':'A designação do atributo é ambígua e contradiz a leitura literal da lista apresentada na alternativa B: Equipamento(idEquipamento, nomeModelo, idSetor) conserva idEquipamento. A continuação sobre nomes repetidos não esclarece a referência da expressão “código do equipamento”.',
        'efeito':'O estudante pode entender que o comentário atribui à alternativa a remoção do identificador idEquipamento, que permanece escrito nela. Isso prejudica a ligação entre a explicação e a opção comentada.',
        'ajuste':'Nomear precisamente o atributo omitido e a relação à qual o comentário se refere; revisar o comentário e sua representação no JSON em nova versão. A decisão técnica e a redação final pertencem ao elaborador.',
        'evidencia':'Cotejo textual do nome idEquipamento conservado em B com a expressão “remove o código do equipamento” do respectivo comentário; não se trata de recertificação da decomposição ou do gabarito.'},
    'BAN-DS-05-0011':{
        'local':'questao.txt, frase final do ENUNCIADO: “é incluído”; alternativas A/C/D com listas de dois ou três pares nome/valor.',
        'problema':'O predicado singular do comando não se combina uniformemente com alternativas que apresentam um par e alternativas que apresentam vários pares. B/E apresentam um par; A/C/D apresentam múltiplos pares.',
        'efeito':'A leitura conjunta do comando e das opções gera discordância de número em parte das alternativas. O estudante deve comparar a construção dos pares, sem precisar reinterpretar o sujeito singular implícito para algumas opções.',
        'ajuste':'Reformular a ligação do comando com as opções de modo que a mesma construção gramatical comporte conjuntos com uma ou mais entradas. Preservar os dados e o objetivo técnico, com nova versão dos arquivos e reavaliação.',
        'evidencia':'Comparação gramatical de “é incluído conta=17 e perfil=interno” com “é incluído conta=17”; a diferença de número está no próprio texto público e independe de resolver a submissão HTML.'}}

def text(path):
    return (ROOT/path).read_text(encoding='utf-8-sig').replace('\r\n','\n')

returns=[]
details=[]
required=['ID','Matéria','Arquivo do elaborador','Tópico do conteúdo','Objetivo da questão','Tarefa de origem','Responsável pela elaboração','Dificuldade estimada','Estado','Versão atual completa','Versão em elaboração','Enunciado atual','Gabarito atual','Pendências']
for item in manifest['questoes']:
    qid=item['id']
    version=item['versao']
    qt,kt,ct=text(item['questao']),text(item['gabarito']),text(item['controle'])
    assert version=='v01'
    assert hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()==item['sha256Textos']
    for field in required:
        assert re.search(r'^'+re.escape(field)+r':\s*\S.+$',ct,re.M), (qid,field)
    assert re.search(r'^ID:\s*'+qid+r'\s*$',qt,re.M)
    assert re.search(r'^ID:\s*'+qid+r'\s*$',kt,re.M)
    assert re.search(r'^ID:\s*'+qid+r'\s*$',ct,re.M)
    assert re.search(r'^Versão:\s*v01\s*$',qt,re.M)
    assert re.search(r'^Versão:\s*v01\s*$',kt,re.M)
    assert re.search(r'^Versão atual completa:\s*v01\s*$',ct,re.M)
    assert item['questao'] in ct and item['gabarito'] in ct
    assert item['autor'] in ct
    public=qt.split('ENUNCIADO',1)[1]
    assert ''.join(re.findall(r'^([A-E])\)\s*',public,re.M))=='ABCDE'
    letter=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',kt,re.M).group(1)
    assert 'Gabarito proposto' not in public
    resolution=kt.split('RESOLUÇÃO',1)[1].split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[0].strip()
    comments=kt.split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[1].split('FONTES TÉCNICAS CONSULTADAS',1)[0].strip()
    markers=list(re.finditer(r'^([A-E])\)\s*',comments,re.M))
    assert ''.join(m[1] for m in markers)=='ABCDE'
    each={m[1]:comments[m.end():markers[i+1].start() if i<4 else len(comments)].strip() for i,m in enumerate(markers)}
    assert all(each.values()) and resolution
    assert each[letter].startswith('Atende:')
    assert all(each[l].startswith('Não atende:') for l in 'ABCDE' if l!=letter)
    source=kt.split('FONTES TÉCNICAS CONSULTADAS',1)[1].split('REFERÊNCIAS REAIS DE ESTILO FCC',1)[0].strip()
    refs=kt.split('REFERÊNCIAS REAIS DE ESTILO FCC',1)[1].split('VERIFICAÇÕES REALIZADAS',1)[0].strip()
    pending=kt.rsplit('PENDÊNCIAS',1)[-1].strip()
    assert source and refs and pending
    assert '\ufffd' not in qt+kt+ct
    finding=FINDINGS.get(qid)
    result='REVISAR' if finding else 'APROVADA'
    first=observations[qid]['observacao']
    if qid=='BAN-DS-05-0011':
        first+=' A concordância apontada abaixo foi percebida na revisão formal posterior, sem alterar este registro da impressão inicial.'
    criteria=[
        ('Clareza do cenário e do comando','atendido',observations[qid]['observacao']),
        ('Ortografia, pontuação, concordância e consistência de termos','não atendido' if finding else 'atendido',finding['problema'] if finding else 'Leitura individual do texto público e dos comentários sem frase truncada, erro de referência impeditivo ou termo inconsistente.'),
        ('Negação, exceção e comando negativo','atendido','O comando não pede a alternativa INCORRETA ou uma EXCEÇÃO; negações existentes descrevem condições do cenário ou o caso de leitura.'),
        ('Alternativas completas, paralelas e pertinentes ao comando','atendido com ressalva de concordância' if qid=='BAN-DS-05-0011' else 'atendido','Cinco opções A–E na ordem; não há duplicação textual de opções. A avaliação não determina a verdade técnica das alternativas.'),
        ('Ausência de restos de template e metadados de resposta no texto público','atendido','Texto público lido sem resposta, comentários ou fontes; identificadores de variáveis e atributos preservados; não encontrados caracteres de substituição ou instruções internas.'),
        ('Legibilidade de código, consultas, tabelas e idioma','atendido','Quebras de linha, nomes e símbolos foram preservados e interpretáveis na leitura; grafia técnica mantida. Inglês técnico não foi traduzido no texto-base.'),
        ('ID, versão e localização de arquivos','atendido',f'{qid} e {version} coincidem em controle, enunciado, gabarito e pasta. Os dois caminhos atuais do controle existem e correspondem à versão examinada.'),
        ('Cinco alternativas e gabarito separado','atendido',f'Enunciado tem A, B, C, D e E uma vez; arquivo separado indica uma única letra: {letter}.'),
        ('Resolução e comentários A–E','não atendido integralmente' if qid=='BAN-DS-04-0018' else 'atendido',f'Resolução presente e cinco comentários não vazios vinculados às opções. Comentário da opção {letter}: {each[letter]}'+(' Há ambiguidade de referência no comentário B, detalhada no achado.' if qid=='BAN-DS-04-0018' else '')),
        ('Coerência textual da letra declarada','atendido',f'Gabarito {letter}; somente o comentário {letter} está marcado “Atende”, enquanto os demais estão marcados “Não atende”. Isso é coerência editorial, sem certificação da solução.'),
        ('Fontes, localizadores e campos de pendências','atendido','Seções de fontes técnicas, referências reais de estilo FCC, verificações e pendências presentes e preenchidas. Localizadores e URLs/caminhos legíveis; sua validade técnica não foi certificada.'),
        ('Revisão e preservação de versão anterior','não aplicável','Primeira versão v01; não houve pedido anterior de revisão desta versão no meu perfil.')]
    lines=[
        'Simulado: SIM-003',f'Questão: {qid}',f'Versão examinada: {version}','Responsável: /root/aud_redacao','Perfil: REDACAO_E_CONFORMIDADE','Data: 2026-11-30',f'Resultado: {result}','Parecer anterior substituído: nenhum','Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.','',
        'ARQUIVOS CONSULTADOS',f"- {item['questao']} ({version}).",f"- {item['gabarito']} ({version}), componentes formais e comentários.",f"- {item['controle']}.",' - Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/auditoria/v01/manifesto.json.','- Lote público e primeiras-observacoes-redacao.json do acompanhamento SIM-003, para registro da primeira fase.','',
        'PRIMEIRA LEITURA SEM GABARITO',first,'',
        'CRITÉRIOS EXAMINADOS',*[f'- {name}: {status}. {evidence}' for name,status,evidence in criteria],'']
    if finding:
        lines.extend(['ACHADO 01','Localização e trecho: '+finding['local'],'Problema: '+finding['problema'],'Efeito: '+finding['efeito'],'Ajuste solicitado: '+finding['ajuste'],'Evidência: '+finding['evidencia'],''])
    else:
        lines.extend(['ACHADOS','Nenhum achado impeditivo no escopo de redação e conformidade.',''])
    lines.extend(['REFERÊNCIAS DE ESTILO','Não aplicável: este perfil não compara aderência editorial com provas FCC. A existência dos registros de referência foi conferida como componente formal.','',
                  'PENDÊNCIAS E ESCLARECIMENTOS',finding['ajuste'] if finding else 'Nenhuma pendência impeditiva neste perfil. Não foi emitida certificação técnica de conceitos, cálculos, código ou fontes.','',
                  'JUSTIFICATIVA DA DECISÃO',
                  'REVISAR: o achado de linguagem indicado precisa ser respondido pelo elaborador em nova versão antes da aprovação neste perfil.' if finding else 'APROVADA: leitura individual concluída; comando, alternativas, identificação e componentes obrigatórios estão conformes no escopo deste perfil. Esta decisão não aprova outros perfis nem certifica a correção técnica do gabarito.',''])
    if qid=='BAN-DS-12-0006':
        lines.extend(['OBSERVAÇÃO À COORDENAÇÃO','O objetivo de reentrega/idempotência é semelhante ao da questão 27. A cobertura do conjunto foi comunicada ao coordenador, sem constituir reprovação formal desta versão neste perfil.',''])
    target=ROOT/item['pasta']/'parecer-redacao-e-conformidade.txt'
    assert not target.exists(),qid
    target.write_text('\n'.join(lines),encoding='utf-8')
    returns.append({'id':qid,'versao':version,'resultado':result,'parecer':target.relative_to(ROOT).as_posix(),'pendencias':finding['ajuste'] if finding else 'nenhuma','sha256Textos':item['sha256Textos']})
    details.append({'id':qid,'gabaritoDeclarado':letter,'comentarioCorrespondente':each[letter],'criteriosExaminados':len(criteria),'resultado':result})

out={'simulado':'SIM-003','responsavel':'/root/aud_redacao','perfil':'REDACAO_E_CONFORMIDADE','questoes':returns}
assert len(returns)==50
(BASE/'retornos-redacao.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'v01/conferencia-formal-redacao.json').write_text(json.dumps(details,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('50 pareceres emitidos: 48 APROVADA; 2 REVISAR (04-0018 e 05-0011).')
