"""Pareceres de reauditoria após nova leitura individual das quatro versões v02."""
import hashlib
import json
from pathlib import Path
import re

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest=json.loads((BASE/'v02/manifesto.json').read_text(encoding='utf-8'))
public={q['id']:q for q in json.loads((BASE/'v02/publico-revisadas.json').read_text(encoding='utf-8'))}
observations={q['id']:q for q in json.loads((BASE/'v02/primeiras-observacoes-redacao.json').read_text(encoding='utf-8'))}
responses={
    'BAN-DS-04-0018':'O comentário B agora diz “a relação Equipamento omite codModelo” e nomeia nomeModelo em seguida. O atributo omitido e a relação de origem ficaram explícitos, eliminando a referência ambígua ao código do equipamento. Enunciado e opções foram reavaliados integralmente, embora não tenham mudado.',
    'BAN-DS-05-0011':'O novo comando solicita o conteúdo completo da lista de pares. A construção se aplica igualmente às cinco listas, independentemente da quantidade de entradas, e resolve a discordância apontada por redação e pelo parecer complementar de pistas. O formulário, as opções e os comentários foram novamente lidos.',
    'BAN-DS-11-0012':'Enunciado e cinco conjuntos de medidas foram reescritos; todos tratam de configuração, credenciais e erros com forma comparável. A resposta à revisão identifica o achado de pistas e descreve suas alterações. Resolução e comentários atuais se referem às novas opções, sem resquício do conjunto anterior.',
    'BAN-DS-12-0006':'Novo cenário de falhas persistentes de esquema, limite de tentativas, DLQ e investigação. A resposta registra o pedido de cobertura da coordenação e a preservação da versão anterior. Resolução e comentários atuais correspondem ao novo cenário; não há remissão residual à cobrança 782 ou ao registro atômico da v01.'}

def read(path):
    return Path(path).read_text(encoding='utf-8-sig').replace('\r\n','\n')

out=json.loads((BASE/'retornos-redacao.json').read_text(encoding='utf-8'))
assert len(out['questoes'])==50
assert (BASE/'historico/retornos-redacao-rodada-v01.json').is_file()
old_by_id={q['id']:q.copy() for q in out['questoes']}
new={}
formal=[]
for item in manifest['questoes']:
    qid=item['id']
    assert item['versao']=='v02'
    folder=ROOT/item['pasta']
    qt,kt,ct=read(ROOT/item['questao']),read(ROOT/item['gabarito']),read(ROOT/item['controle'])
    reply=folder/'resposta-a-revisao.txt'
    rt=read(reply)
    old=folder.parent/'v01/parecer-redacao-e-conformidade.txt'
    ot=read(old)
    assert hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()==item['sha256Textos']
    for source in [qt,kt,ct,rt]:
        assert re.search(r'^ID:\s*'+qid+r'\s*$',source,re.M)
    for source in [qt,kt]:
        assert re.search(r'^Versão:\s*v02\s*$',source,re.M)
    assert re.search(r'^Versão atual completa:\s*v02\s*$',ct,re.M)
    assert item['questao'] in ct and item['gabarito'] in ct and item['autor'] in ct
    assert 'Nova versão: v02' in rt and 'Versão de origem: v01' in rt
    assert 'PENDÊNCIAS RESTANTES' in rt
    assert (folder.parent/'v01/questao.txt').is_file() and (folder.parent/'v01/gabarito-comentado.txt').is_file()
    body=qt.split('ENUNCIADO',1)[1].strip()
    matches=list(re.finditer(r'^([A-E])\)\s*',body,re.M))
    assert ''.join(m[1] for m in matches)=='ABCDE'
    actual={m[1]:body[m.end():matches[i+1].start() if i<4 else len(body)].strip() for i,m in enumerate(matches)}
    assert body[:matches[0].start()].strip()==public[qid]['enunciado']
    assert actual==public[qid]['alternativas']
    assert len(set(actual.values()))==5
    letter=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',kt,re.M).group(1)
    assert 'Gabarito proposto' not in body
    resolution=kt.split('RESOLUÇÃO',1)[1].split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[0].strip()
    comments=kt.split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[1].split('FONTES TÉCNICAS CONSULTADAS',1)[0].strip()
    markers=list(re.finditer(r'^([A-E])\)\s*',comments,re.M))
    assert ''.join(m[1] for m in markers)=='ABCDE'
    each={m[1]:comments[m.end():markers[i+1].start() if i<4 else len(comments)].strip() for i,m in enumerate(markers)}
    assert resolution and all(each.values())
    assert each[letter].startswith('Atende:')
    assert all(each[l].startswith('Não atende:') for l in 'ABCDE' if l!=letter)
    assert '\ufffd' not in qt+kt+ct+rt
    for section in ['FONTES TÉCNICAS CONSULTADAS','REFERÊNCIAS REAIS DE ESTILO FCC','VERIFICAÇÕES REALIZADAS','PENDÊNCIAS']:
        assert section in kt
    assert kt.rsplit('PENDÊNCIAS',1)[1].strip()
    criteria=[
        'Ortografia, pontuação e concordância: atendido. Nova leitura integral não identificou frase truncada, referência pronominal indefinida ou discordância impeditiva.',
        'Comando claro: atendido. '+observations[qid]['observacao'],
        'Negações e exceções: atendido. O comando é afirmativo; negativas do cenário delimitam suas condições e não pedem alternativa INCORRETA.',
        'Identificação do cenário, tabelas e trechos fornecidos: atendido. Dados e elementos necessários à compreensão da tarefa identificados; não foi emitido juízo de suficiência técnica além da clareza da apresentação.',
        'Alternativas completas, paralelas e relacionadas ao mesmo comando: atendido. A–E não repetidas; conteúdos individualmente legíveis e comparáveis na nova versão.',
        'Restos de template, instruções internas e caracteres corrompidos: atendido. Não encontrados no texto público nem nos componentes examinados; identificadores e formatação técnica preservados.',
        f'ID e versão: atendido. {qid}/v02 em controle, enunciado, gabarito e pasta; controle aponta para os dois arquivos v02 e registra PENDENTE_REAUDITORIA.',
        f'Cinco alternativas e gabarito separado: atendido. A–E uma vez no texto público; uma letra {letter} indicada no arquivo separado, sem resposta incorporada ao enunciado.',
        'Resolução e cinco comentários: atendido. Resolução não vazia e comentários A–E individualizados, correspondentes às opções atuais e com explicações concretas. '+responses[qid],
        f'Coerência textual da letra: atendido. Somente {letter} está tratada como “Atende”, em concordância com o campo Gabarito proposto; demais comentários começam com “Não atende”. Não foi recertificada a solução.',
        'Fontes, localizadores e pendências: atendido. Fontes técnicas e editoriais, URLs/caminhos, seções localizadoras, verificações e pendências presentes e preenchidas; não foi certificada sua validade técnica.',
        'Revisão e histórico: atendido. resposta-a-revisao.txt identifica origem v01, nova v02, responsáveis, pareceres recebidos, respostas e pendências. Arquivos e parecer do meu perfil em v01 continuam existentes e foram relidos. Aprovações antigas não foram transportadas automaticamente.'
    ]
    extra=[]
    if qid=='BAN-DS-05-0011':
        extra.append(folder.parent/'v01/parecer-pistas-de-resposta-r02.txt')
    if qid=='BAN-DS-11-0012':
        extra.append(folder.parent/'v01/parecer-pistas-de-resposta.txt')
    if qid=='BAN-DS-12-0006':
        extra.append(BASE.parent/'pedido-revisao-cobertura.txt')
    # Somente componentes pertinentes aos achados formais, sem avaliar o escopo de outro auditor.
    for path in extra:
        read(path)
    lines=['Simulado: SIM-003',f'Questão: {qid}','Versão examinada: v02','Responsável: /root/aud_redacao','Perfil: REDACAO_E_CONFORMIDADE','Data: 2026-11-30','Resultado: APROVADA','Parecer anterior substituído: nenhum da v02; parecer v01 preservado como histórico da versão anterior.','Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.','',
           'ARQUIVOS CONSULTADOS',f"- {item['questao']} (v02), após a primeira leitura do correspondente texto público.",f"- {item['gabarito']} (v02), componentes formais, resolução e comentários.",f"- {item['controle']}.",f'- {reply.relative_to(ROOT).as_posix()}.',f'- {old.relative_to(ROOT).as_posix()}.',*[f'- {p.relative_to(ROOT).as_posix()}.' for p in extra],'- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/auditoria/v02/publico-revisadas.json, manifesto.json e primeiras-observacoes-redacao.json.','',
           'PRIMEIRA LEITURA SEM GABARITO',observations[qid]['observacao'],'',
           'CRITÉRIOS EXAMINADOS',*['- '+c for c in criteria],'',
           'RESPOSTA AOS APONTAMENTOS E NOVA AVALIAÇÃO',responses[qid],'Todos os critérios do perfil foram reavaliados na v02, inclusive os componentes sem alteração aparente.','',
           'ACHADOS','Nenhum achado impeditivo no escopo de redação e conformidade da v02.','',
           'REFERÊNCIAS DE ESTILO','Não aplicável: este perfil confere a presença do registro editorial, sem comparar a aderência com provas FCC.','',
           'PENDÊNCIAS E ESCLARECIMENTOS','Nenhuma pendência impeditiva neste perfil. A fundamentação técnica continua de responsabilidade do elaborador.','',
           'JUSTIFICATIVA DA DECISÃO','APROVADA: nova leitura e conferência formal integral concluídas; os apontamentos recebidos foram respondidos e não foram identificados novos defeitos impeditivos neste perfil. A decisão refere-se exclusivamente à v02 e ao perfil REDACAO_E_CONFORMIDADE, sem certificar o gabarito ou aprovar outros perfis.','']
    target=folder/'parecer-redacao-e-conformidade.txt'
    assert not target.exists()
    target.write_text('\n'.join(lines),encoding='utf-8')
    new[qid]={'id':qid,'versao':'v02','resultado':'APROVADA','parecer':target.relative_to(ROOT).as_posix(),'pendencias':'nenhuma','sha256Textos':item['sha256Textos']}
    formal.append({'id':qid,'versao':'v02','resultado':'APROVADA','criteriosExaminados':len(criteria),'respostaAosApontamentos':responses[qid],'gabaritoDeclarado':letter,'sha256Textos':item['sha256Textos']})
out['questoes']=[new.get(q['id'],q) for q in out['questoes']]
assert len(out['questoes'])==50 and sum(q['versao']=='v02' for q in out['questoes'])==4
assert all(q==old_by_id[q['id']] for q in out['questoes'] if q['id'] not in new)
(BASE/'retornos-redacao.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'v02/conferencia-formal-redacao.json').write_text(json.dumps(formal,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Quatro v02 APROVADA; retorno consolidado com 46 v01 preservadas e 4 v02 atuais.')
