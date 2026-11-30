import copy
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
BASE = Path(__file__).resolve().parent
AUTHOR = '/root/elab_b'
TARGETS = {
    'BAN-DS-04-0018': {
        'code':'04',
        'folder':'04-banco-de-dados',
        'reports':[('parecer-redacao-e-conformidade.txt','/root/aud_redacao')],
        'problem':'O comentário B usa a expressão ambígua remove o código do equipamento, embora a opção B conserve idEquipamento e omita codModelo da relação Equipamento.',
        'change':'O comentário B agora identifica codModelo como o atributo omitido da relação Equipamento e explica a perda do vínculo unívoco quando modelos diferentes têm o mesmo nome.',
        'evidence':'A própria alternativa B, as dependências e a hipótese de nomes coincidentes declaradas no enunciado; fonte IBM já consultada na elaboração, seções sobre dependências e terceira forma normal.',
    },
    'BAN-DS-05-0011': {
        'code':'05',
        'folder':'05-desenvolvimento-web-e-mobile',
        'reports':[('parecer-redacao-e-conformidade.txt','/root/aud_redacao'),('parecer-pistas-de-resposta-r02.txt','/root/aud_pistas')],
        'problem':'O predicado singular é incluído favorece as alternativas com um par e não se combina uniformemente com as alternativas que enumeram vários pares.',
        'change':'O comando solicita a alternativa com o conteúdo completo da lista de pares, sem flexionar o verbo de inclusão de acordo com a quantidade de entradas. Formulário, alternativas e resultado técnico preservados.',
        'evidence':'Leitura conjunta do novo comando com as cinco opções, contendo uma ou várias entradas; regras HTML do WHATWG já consultadas para disabled, readonly e ausência de name.',
    },
}

deliveries={code:json.loads((BASE/'entregas'/f'{code}.json').read_text(encoding='utf-8')) for code in ['04','05']}
previous=copy.deepcopy(deliveries)
snapshots={}
for qid,info in TARGETS.items():
    directory=ROOT/'Backend/questoes/questoes pendentes'/info['folder']/qid
    assert not (directory/'v02').exists(), f'Já existe v02: {qid}'
    for p in (directory/'v01').iterdir():
        if p.is_file(): snapshots[p]=hashlib.sha256(p.read_bytes()).hexdigest()
    for report,_ in info['reports']:
        assert (directory/'v01'/report).exists()

returns_path=BASE/'retornos-elab-b.json'
backup_path=BASE/'retornos-elab-b-v01.json'
assert not backup_path.exists()
shutil.copy2(returns_path,backup_path)
returns=json.loads(returns_path.read_text(encoding='utf-8'))

for qid,info in TARGETS.items():
    directory=ROOT/'Backend/questoes/questoes pendentes'/info['folder']/qid
    old=directory/'v01'
    new=directory/'v02'
    control_path=directory/'controle.txt'
    control=control_path.read_text(encoding='utf-8')
    control=control.replace('Estado: PENDENTE_AUDITORIA','Estado: EM_REVISAO').replace('Versão em elaboração: nenhuma','Versão em elaboração: v02')
    control+='- 2026-11-30 | v02 em elaboração | Revisão formal iniciada por '+AUTHOR+' em resposta aos pareceres de v01.\n'
    control_path.write_text(control,encoding='utf-8')
    q=next(q for q in deliveries[info['code']]['questoes'] if q['id']==qid)
    q['versao']='v02'
    pub=(old/'questao.txt').read_text(encoding='utf-8').replace('Versão: v01','Versão: v02',1)
    key=(old/'gabarito-comentado.txt').read_text(encoding='utf-8').replace('Versão: v01','Versão: v02',1)
    if qid=='BAN-DS-04-0018':
        before=q['justificativas']['B']
        after='Não atende: a relação Equipamento omite codModelo e conserva apenas nomeModelo para indicar o modelo. Como modelos distintos podem ter o mesmo nome, não é possível recuperar univocamente o vínculo de cada equipamento com o respectivo código de modelo.'
        assert before in key
        q['justificativas']['B']=after
        key=key.replace(before,after,1)
    else:
        before='Considerando os pares nome/valor construídos para essa submissão segundo as regras HTML, é incluído'
        after='Assinale a alternativa que apresenta o conteúdo completo da lista de pares nome/valor construída nessa submissão segundo as regras HTML.'
        assert before in q['enunciado'] and before in pub
        q['enunciado']=q['enunciado'].replace(before,after,1)
        pub=pub.replace(before,after,1)
    verification='Revisão v02 em 2026-11-30: '+info['change']+' Conferidos novamente solução e comentários A–E; não houve execução de código/SGBD nem necessidade de nova fonte técnica.'
    q['verificacoes'].append(verification)
    assert '\n\nPENDÊNCIAS\n' in key
    key=key.replace('\n\nPENDÊNCIAS\n','\n'+verification+'\n\nPENDÊNCIAS\n',1)
    new.mkdir()
    (new/'questao.txt').write_text(pub,encoding='utf-8')
    (new/'gabarito-comentado.txt').write_text(key,encoding='utf-8')
    report_paths=[(old/r).relative_to(ROOT).as_posix() for r,_ in info['reports']]
    lines=[f'ID: {qid}', 'Versão de origem: v01', 'Nova versão: v02', 'Responsável pela revisão: '+AUTHOR, 'Pareceres recebidos:']
    for (report,auditor),p in zip(info['reports'],report_paths):
        lines.append('- '+p+' | responsável: '+auditor)
    lines+=['', 'APONTAMENTO 1', 'Referência no parecer: ACHADO 01 de '+report_paths[0], 'Problema apontado: '+info['problem'], 'Resposta do elaborador: Concordância com o defeito de redação apontado. A alteração preserva o objetivo e a fundamentação técnica da questão.', 'Alteração realizada: '+info['change'], 'Evidência: '+info['evidence'], 'Situação do apontamento: respondido para reavaliação.']
    if len(report_paths)>1:
        lines+=['', 'APONTAMENTO 2', 'Referência no parecer: ACHADO 01 de '+report_paths[1]+'; parecer r02 vigente, substitui o parecer inicial de pistas da v01.', 'Problema apontado: O mesmo defeito de concordância permite eliminar pela forma as opções com vários pares.', 'Resposta do elaborador: Concordância. O pedido neutro sobre o conteúdo da lista se aplica tanto a uma entrada quanto a várias, sem indicar cardinalidade pelo verbo.', 'Alteração realizada: Reformulado o comando conforme APONTAMENTO 1, sem alterar alternativas ou gabarito.', 'Evidência: As cinco alternativas completam a seleção pedida independentemente de sua quantidade de pares.', 'Situação do apontamento: respondido para reavaliação.']
    lines+=['', 'PENDÊNCIAS RESTANTES', 'Nenhuma de elaboração. v02 completa em PENDENTE_REAUDITORIA; aguarda nova avaliação nos três perfis. Aprovações de v01 não aprovam v02.', 'Conferência técnica do elaborador: cinco alternativas, resolução e comentários novamente examinados; gabarito preservado em '+q['gabarito']+'. Fontes técnicas anteriores efetivamente consultadas continuam pertinentes; a mudança é de redação.']
    (new/'resposta-a-revisao.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    control=control.replace('Estado: EM_REVISAO','Estado: PENDENTE_REAUDITORIA').replace('Versão atual completa: v01','Versão atual completa: v02').replace('Versão em elaboração: v02','Versão em elaboração: nenhuma').replace('/v01/questao.txt','/v02/questao.txt').replace('/v01/gabarito-comentado.txt','/v02/gabarito-comentado.txt')
    control=control.replace('Pendências: nenhuma de elaboração; aguardando os três auditores de conformidade.','Pendências: nenhuma de elaboração; aguardando reauditoria dos três perfis na v02.')
    control+='- 2026-11-30 | v02 completa | '+AUTHOR+' respondeu aos achados; v01 e seus pareceres preservados; nova versão encaminhada para os três auditores.\n'
    control_path.write_text(control,encoding='utf-8')
    r=next(r for r in returns if r['questao']==qid)
    r['versao']='v02'
    r['enunciado']=(new/'questao.txt').relative_to(ROOT).as_posix()
    r['gabaritoComentado']=(new/'gabarito-comentado.txt').relative_to(ROOT).as_posix()
    r['respostaRevisao']=(new/'resposta-a-revisao.txt').relative_to(ROOT).as_posix()
    r['pendencias']='nenhuma de elaboração; aguarda reauditoria dos três perfis na v02'
    for k in 'ABCDE': assert k+') '+q['justificativas'][k] in key
    assert pub.split('ENUNCIADO\n',1)[1]==q['enunciado']+'\n\n'+'\n'.join(k+') '+q['alternativas'][k] for k in 'ABCDE')+'\n'
    assert key.split('RESOLUÇÃO\n',1)[1].split('\n\nANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[0]==q['resolucao']
    assert 'Gabarito proposto: '+q['gabarito'] in key

for code,d in deliveries.items():
    for q in d['questoes']:
        oldq=next(x for x in previous[code]['questoes'] if x['id']==q['id'])
        if q['id'] not in TARGETS: assert q==oldq, q['id']
        else:
            assert q['alternativas']==oldq['alternativas'] and q['gabarito']==oldq['gabarito']
            assert q['resolucao']==oldq['resolucao'] and q['fontes']==oldq['fontes']
    (BASE/'entregas'/f'{code}.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
returns_path.write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for p,digest in snapshots.items(): assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,p
print(json.dumps({'simulado':'SIM-003','responsavel':AUTHOR,'papel':'ELABORADOR','resultado':'ELABORACAO_CONCLUIDA','questoes':[r for r in returns if r['questao'] in TARGETS],'preservacaoV01':'hashes de todos os arquivos v01 preservados','totaisAtuais':{'v01':sum(r['versao']=='v01' for r in returns),'v02':sum(r['versao']=='v02' for r in returns)}},ensure_ascii=True))
