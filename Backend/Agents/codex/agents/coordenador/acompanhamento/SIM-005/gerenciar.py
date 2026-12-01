"""Conferência de registros e montagem do SIM-005; não julga conteúdo nem emite pareceres."""
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import unicodedata

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[6]
LETTERS = 'ABCDE'
PROFILES = {'ESTILO_FCC':('estilo','s5_aud_estilo'), 'PISTAS_DE_RESPOSTA':('pistas','s5_aud_pistas'), 'REDACAO_E_CONFORMIDADE':('redacao','s5_aud_redacao')}

def read(path):
    return Path(path).read_text(encoding='utf-8-sig').replace('\r\n','\n')

def load(path):
    return json.loads(read(path))

def save(path,data):
    Path(path).parent.mkdir(parents=True,exist_ok=True)
    Path(path).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def relative(path):
    return Path(path).relative_to(ROOT).as_posix()

def digest(question,key):
    return hashlib.sha256((read(question)+'\0'+read(key)).encode('utf-8')).hexdigest()

def public_text(text):
    body = re.split(r'^ENUNCIADO\s*$',text,flags=re.M)[1].strip()
    matches=list(re.finditer(r'^([A-E])\)\s*',body,re.M))
    assert len(matches)==5 and ''.join(m[1] for m in matches)==LETTERS, 'Rótulos das alternativas inválidos'
    statement=body[:matches[0].start()].strip()
    alternatives={m[1]:body[m.end():matches[i+1].start() if i<4 else len(body)].strip() for i,m in enumerate(matches)}
    return statement,alternatives

def deliveries(plan):
    assert plan['simulado']=='SIM-005' and plan['meta']==50
    assert sum(t['quantidade'] for t in plan['elaboradores'])==50
    assert len(plan['questoes'])==50 and len({q['id'] for q in plan['questoes']})==50
    data={}
    for task in plan['elaboradores']:
        p=BASE/'entregas'/f"{task['codigo']}.json"
        if not p.exists():
            continue
        d=load(p)
        assert d['responsavel']==task['responsavel'], (p,'Responsável divergente')
        assert len(d['questoes'])==task['quantidade'], (p,'Quantidade divergente')
        assert {q['id'] for q in d['questoes']}==set(task['ids']), (p,'IDs divergentes')
        for q in d['questoes']:
            data[q['id']]=q
    return data

def check_question(record,q):
    assert q['id']==record['id']
    assert q['versao'] and re.fullmatch(r'v\d{2,}',q['versao'])
    folder=ROOT/record['pasta']/q['versao']
    question=folder/'questao.txt'
    key=folder/'gabarito-comentado.txt'
    control=ROOT/record['controle']
    qt,kt,ct=read(question),read(key),read(control)
    for text in [qt,kt,ct]:
        assert record['id'] in text, (record['id'],'ID ausente')
    assert re.search(r'^Versão atual completa:\s*'+re.escape(q['versao'])+r'\s*$',ct,re.M), (record['id'],'Versão do controle divergente')
    for text in [qt,kt]:
        assert re.search(r'^Versão:\s*'+re.escape(q['versao'])+r'\s*$',text,re.M), (record['id'],'Versão do TXT divergente')
    statement,alternatives=public_text(qt)
    assert statement==q['enunciado'].strip(), (record['id'],'Enunciado TXT/JSON divergente')
    assert alternatives==q['alternativas'], (record['id'],'Alternativas TXT/JSON divergentes')
    assert re.search(r'^Gabarito proposto:\s*'+q['gabarito']+r'\s*$',kt,re.M), (record['id'],'Gabarito TXT/JSON divergente')
    resolution=re.split(r'^RESOLUÇÃO\s*$',kt,flags=re.M)[1].split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS')[0].strip()
    assert resolution==q['resolucao'].strip(), (record['id'],'Resolução TXT/JSON divergente')
    comments=kt.split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[1].split('FONTES TÉCNICAS CONSULTADAS',1)[0].strip()
    matches=list(re.finditer(r'^([A-E])\)\s*',comments,re.M))
    assert len(matches)==5 and ''.join(m[1] for m in matches)==LETTERS
    actual={m[1]:comments[m.end():matches[i+1].start() if i<4 else len(comments)].strip() for i,m in enumerate(matches)}
    assert actual==q['justificativas'], (record['id'],'Comentários TXT/JSON divergentes')
    for heading in ['FONTES TÉCNICAS CONSULTADAS','REFERÊNCIAS REAIS DE ESTILO FCC','VERIFICAÇÕES REALIZADAS','PENDÊNCIAS']:
        assert heading in kt, (record['id'],'Seção ausente',heading)
    if q['versao']!='v01':
        assert (folder/'resposta-a-revisao.txt').is_file(), (record['id'],'Resposta à revisão ausente')
        assert (folder.parent/'v01'/'questao.txt').is_file() and (folder.parent/'v01'/'gabarito-comentado.txt').is_file(), (record['id'],'Versão original não preservada')
    for source in q.get('fontes',[]):
        assert source['titulo'].strip() and source.get('localizador','').strip()
        if source.get('arquivo'):
            assert source['arquivo'] in source['localizador'], (record['id'],'Fonte local sem caminho no localizador')
            assert (ROOT/source['arquivo']).is_file(), (record['id'],'Arquivo de referência local inexistente',source['arquivo'])
    assert q.get('referenciasEstilo'), (record['id'],'Referência de estilo ausente no JSON')
    return folder,question,key,digest(question,key)

def update_summary(plan):
    lines=['PLANO E ACOMPANHAMENTO - SIM-005','Data de produção: 2026-12-01',f"Estado: {plan['estado']}",'Meta: 50 questões específicas.','Distribuição de treino; não representa incidência oficial da FCC.']
    total=Counter(q['estado'] for q in plan['questoes'])
    lines.append('Situação por questão: '+json.dumps(dict(total),ensure_ascii=False))
    for task in plan['elaboradores']:
        records=[q for q in plan['questoes'] if q['codigo']==task['codigo']]
        counts=Counter(q['estado'] for q in records)
        task['totais']=dict(counts)
        task['indicadores']={'planejadas':task['quantidade'],'elaboradas':sum(bool(q.get('confirmacaoElaborador')) for q in records),'aguardandoAuditoria':counts['AGUARDANDO_AUDITORIA']+counts['AGUARDANDO_REAUDITORIA'],'emRevisao':counts['EM_REVISAO']+counts['AJUSTES_SOLICITADOS'],'bloqueadas':counts['BLOQUEADA'],'aprovadas':counts['APROVADA']}
        lines.append(f"{task['codigo']} | {task['materia']} | {task['responsavel']} | {task['indicadores']}")
    lines.extend(['Dados estruturados complementares: plano.json.','Três perfis de conformidade: ESTILO_FCC, PISTAS_DE_RESPOSTA e REDACAO_E_CONFORMIDADE. Fundamentação técnica sob responsabilidade dos elaboradores.'])
    lines.extend(['', 'TAREFAS, PERFIS E TÓPICOS'])
    for task in plan['elaboradores']:
        lines.append(f"{task['codigo']} | {task['responsavel']} | {task['quantidade']} questões | {task['dificuldade']} | instruções: {task['perfil']}")
        lines.extend(f"  {qid} | {topic}" for qid, topic in zip(task['ids'], task['topicos']))
    lines.extend(['', 'QUESTÕES, CONFIRMAÇÕES E PARECERES VIGENTES'])
    for record in plan['questoes']:
        lines.append(f"{record['numero']:02d} | {record['id']} | {record['materia']} | responsável: {record['responsavel']} | versão completa: {record['versao'] or 'nenhuma'} | estado: {record['estado']}")
        lines.append(f"  Controle: {record['controle']}")
        confirmation = record.get('confirmacaoElaborador')
        lines.append('  Elaboração: ' + (json.dumps(confirmation, ensure_ascii=False) if confirmation else 'aguardando confirmação identificada do responsável'))
        for profile, result in record['auditorias'].items():
            lines.append(f"  {profile} | {result['responsavel']} | {result['resultado']} | parecer: {result.get('parecer') or 'ainda não emitido'} | pendências: {result.get('pendencias', 'avaliação não encerrada')} | retorno: {result.get('retorno', 'aguardando')}")
    lines.extend(['', 'HISTÓRICO'])
    lines.extend(json.dumps(event, ensure_ascii=False) for event in plan['historico'])
    lines.extend(['', 'MONTAGEM E RESOLUÇÃO', 'Montagem: ' + json.dumps(plan.get('montagem', {}), ensure_ascii=False), 'Resolução do estudante: ' + json.dumps(plan.get('resolucaoUsuario', {}), ensure_ascii=False)])
    if plan.get('entrega'):
        lines.extend([f"Entrega: {plan['entrega']}",'Arquivos: simulado.json, simulado.txt, gabarito-comentado.txt e controle.txt.','Situação: SIMULADO_PRONTO - NAO_RESOLVIDO.'])
    else:
        lines.append('Material de trabalho mantido no acompanhamento; entrega ainda não publicada.')
    (BASE/'plano-e-acompanhamento.txt').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    save(BASE/'plano.json',plan)

def authors(plan, included=('a','b','c')):
    confirmed={}
    for letter in included:
        filename=BASE/f'retornos-elab-{letter}.json'
        returns=load(filename)
        if isinstance(returns,dict):
            returns=returns['questoes']
        for result in returns:
            result={unicodedata.normalize('NFKD',key).encode('ascii','ignore').decode().lower().replace(' ','').replace('_',''):value for key,value in result.items()}
            qid=result.get('questao',result.get('id'))
            record=next(q for q in plan['questoes'] if q['id']==qid)
            assert result['responsavel']=='/root/s5_elab_'+letter==record['responsavel']
            assert result['simulado']=='SIM-005' and result['papel']=='ELABORADOR'
            assert result['versao']==record['versao'] and result['resultado']=='ELABORACAO_CONCLUIDA'
            assert qid not in confirmed, (qid,'Confirmação duplicada')
            for key in ['controle','enunciado']:
                assert (ROOT/result[key]).exists()
            keypath=result.get('gabaritocomentado',result.get('gabarito'))
            assert keypath and (ROOT/keypath).exists()
            expected=ROOT/record['pasta']/result['versao']
            assert (ROOT/result['controle']).resolve()==(ROOT/record['controle']).resolve()
            assert (ROOT/result['enunciado']).resolve()==(expected/'questao.txt').resolve()
            assert (ROOT/keypath).resolve()==(expected/'gabarito-comentado.txt').resolve()
            confirmed[qid]=True
            record['confirmacaoElaborador']={'responsavel':record['responsavel'],'resultado':'ELABORACAO_CONCLUIDA','versao':result['versao'],'retorno':relative(filename),'origem':'Confirmação expressa na conversa pelo agente responsável, com retorno individual salvo.'}
    expected={q['id'] for q in plan['questoes'] if q['responsavel'].rsplit('_',1)[-1] in included}
    assert set(confirmed)==expected
    for task in plan['elaboradores']:
        if set(task['ids']).issubset(confirmed):
            task['estado']='ELABORACAO_CONCLUIDA'
    versions=Counter(q['versao'] for q in plan['questoes'])
    plan['estado']=('EM_AUDITORIA' if set(versions)=={'v01'} else 'EM_REAUDITORIA') if len(confirmed)==50 else 'EM_ELABORACAO_E_AUDITORIA'
    plan['historico'].append({'data':'2026-12-01','evento':f'Recebidas e conferidas {len(confirmed)} confirmações reais de elaboração para as versões atuais dos responsáveis indicados; textos estáveis e encaminhados à auditoria.','responsaveis':list(included),'versoes':dict(versions)})
    update_summary(plan)
    print(f'{len(confirmed)} confirmações de elaboração conferidas.')


def stage(plan):
    data=deliveries(plan)
    manifest=[]
    public=[]
    for record in plan['questoes']:
        q=data.get(record['id'])
        if not q:
            continue
        folder,question,key,sha=check_question(record,q)
        if record['versao'] and record['versao']!=q['versao']:
            record.setdefault('historicoVersoes',[]).append({'versao':record['versao'],'estado':record['estado'],'auditorias':json.loads(json.dumps(record['auditorias'])),'confirmacaoElaborador':record.get('confirmacaoElaborador')})
            record['estado']='AGUARDANDO_REAUDITORIA'
            for audit in record['auditorias'].values():
                audit.update({'resultado':'NAO_INICIADA','parecer':None})
        record['versao']=q['versao']
        if record.get('versaoEmElaboracao')==q['versao']:
            record['versaoEmElaboracao']=None
        if record['estado'] in ['PLANEJADA','EM_ELABORACAO']:
            record['estado']='AGUARDANDO_AUDITORIA'
        manifest.append({'id':q['id'],'numero':record['numero'],'versao':q['versao'],'autor':record['responsavel'],'controle':record['controle'],'pasta':relative(folder),'questao':relative(question),'gabarito':relative(key),'sha256Textos':sha})
        public.append({'id':q['id'],'numero':record['numero'],'versao':q['versao'],'enunciado':q['enunciado'],'alternativas':q['alternativas']})
    destination=BASE/'auditoria'/'v01'
    if (destination/'manifesto.json').exists():
        previous=load(destination/'manifesto.json')
        if previous['questoes']!=manifest:
            archive=BASE/'auditoria'/'historico'/f"manifesto-{datetime.now().strftime('%Y%m%d-%H%M%S-%f')}.json"
            save(archive,previous)
    save(destination/'manifesto.json',{'simulado':'SIM-005','hashMetodo':'SHA256 de questao UTF8-sig normalizada LF + NUL + gabarito UTF8-sig normalizado LF, codificados UTF8','totalDisponivel':len(manifest),'questoes':manifest})
    if len(manifest)==50 and not (BASE/'auditoria/manifesto-inicial-completo.json').exists():
        save(BASE/'auditoria/manifesto-inicial-completo.json',{'simulado':'SIM-005','questoes':manifest})
    for generated in destination.glob('publico-*.json'):
        assert generated.parent==destination
        if not re.fullmatch(r'publico-\d+-\d+\.json',generated.name):
            continue  # Preserva lotes auxiliares produzidos pelos próprios auditores.
        generated.unlink()
    for i in range(0,len(public),10):
        save(destination/f'publico-{i+1:02d}-{i+len(public[i:i+10]):02d}.json',public[i:i+10])
    plan['historico'].append({'data':'2026-12-01','evento':f'Conferência estrutural de {len(manifest)} entregas; textos TXT e JSON comparados; lotes públicos sem gabarito preparados.'})
    update_summary(plan)
    print(json.dumps({'conferidas':len(manifest),'faltantes':50-len(manifest)}))

def audits(plan):
    data=deliveries(plan)
    allreturns={}
    for profile,(slug,owner) in PROFILES.items():
        p=BASE/'auditoria'/f'retornos-{slug}.json'
        if not p.exists():
            continue
        d=load(p)
        assert d['simulado']=='SIM-005' and d['responsavel']=='/root/'+owner and d['perfil']==profile
        assert len({r['id'] for r in d['questoes']})==len(d['questoes']), (profile,'Retorno duplicado; esclareça a decisão vigente')
        allreturns[profile]={r['id']:r for r in d['questoes']}
    for record in plan['questoes']:
        q=data.get(record['id'])
        if not q:
            continue
        folder,question,key,sha=check_question(record,q)
        if record['versao']!=q['versao']:
            record.setdefault('historicoVersoes',[]).append({'versao':record['versao'],'estado':record['estado'],'auditorias':json.loads(json.dumps(record['auditorias'])),'confirmacaoElaborador':record.get('confirmacaoElaborador')})
            record['versao']=q['versao']
            record['estado']='AGUARDANDO_REAUDITORIA'
            for audit in record['auditorias'].values():
                audit.update({'resultado':'NAO_INICIADA','parecer':None})
        decisions=[]
        if record.get('confirmacaoElaborador',{}).get('versao')!=q['versao']:
            record['estado']='AGUARDANDO_AUDITORIA' if q['versao']=='v01' else 'AGUARDANDO_REAUDITORIA'
            continue
        for profile,returns in allreturns.items():
            r=returns.get(q['id'])
            if not r or r['versao']!=q['versao']:
                record['auditorias'][profile].update({'resultado':'NAO_INICIADA','parecer':None})
                continue
            assert record['auditorias'][profile]['responsavel']=='/root/'+PROFILES[profile][1]
            assert record['auditorias'][profile]['responsavel']!=record['responsavel']
            assert r['sha256Textos']==sha,(q['id'],profile,'Textos modificados após avaliação')
            p=ROOT/r['parecer']
            text=read(p)
            assert q['id'] in text and q['versao'] in text and record['auditorias'][profile]['responsavel'] in text
            assert re.search(r'^Resultado:\s*'+r['resultado']+r'\s*$',text,re.M), (q['id'],profile,'Resultado divergente')
            assert r['resultado'] in ['APROVADA','REVISAR','BLOQUEADA']
            assert p.parent==folder,(q['id'],profile,'Parecer fora da versão atual')
            record['auditorias'][profile].update({'resultado':r['resultado'],'parecer':r['parecer'],'retorno':relative(BASE/'auditoria'/f"retornos-{PROFILES[profile][0]}.json"),'pendencias':r.get('pendencias','não informado'),'sha256Textos':sha})
            decisions.append(r['resultado'])
        if len(decisions)==3 and all(d=='APROVADA' for d in decisions):
            record['estado']='APROVADA'
            if record.get('ajusteCoordenacao') and q['versao']!=record['ajusteCoordenacao']['versaoOrigem']:
                record['ajusteCoordenacao']['estado']='CONCLUIDO_COM_REAUDITORIA'
        elif 'BLOQUEADA' in decisions:
            record['estado']='BLOQUEADA'
        elif 'REVISAR' in decisions:
            record['estado']='AJUSTES_SOLICITADOS'
        else:
            record['estado']='AGUARDANDO_AUDITORIA' if q['versao']=='v01' else 'AGUARDANDO_REAUDITORIA'
        if len(decisions)<3:
            for profile in set(PROFILES)-set(allreturns):
                record['auditorias'][profile].update({'resultado':'NAO_INICIADA','parecer':None})
        if record.get('ajusteCoordenacao') and q['versao']==record['ajusteCoordenacao']['versaoOrigem']:
            record['estado']='EM_REVISAO' if record.get('versaoEmElaboracao') else 'AJUSTES_SOLICITADOS'
    update_summary(plan)
    print(json.dumps(dict(Counter(q['estado'] for q in plan['questoes'])),ensure_ascii=True))

def registerauditors(plan):
    assert all(q.get('confirmacaoElaborador',{}).get('versao')==q['versao'] for q in plan['questoes'])
    actual=['/root/s5_aud_estilo','/root/s5_aud_pistas','/root/s5_aud_redacao']
    for record in plan['questoes']:
        assert len(set(audit['responsavel'] for audit in record['auditorias'].values()))==3
        for audit in record['auditorias'].values():
            assert audit['responsavel'] in actual and audit['responsavel']!=record['responsavel']
            if audit['resultado']=='NAO_INICIADA':
                audit['resultado']='EM_AVALIACAO'
    plan['estado']='EM_AUDITORIA'
    plan['historico'].append({'data':'2026-12-01','evento':'Três agentes de auditoria reais receberam as tarefas: estilo iniciou com 19 itens, pistas com 34 e redação com os 50; lotes posteriores encaminhados aos dois primeiros. Todos avaliam as 50 versões v01 completas.','responsaveis':actual,'orientacoes':relative(BASE/'orientacoes-aos-auditores.txt')})
    update_summary(plan)
    print('Três responsáveis reais registrados; 150 avaliações em andamento.')

def assemble(plan):
    audits(plan)
    assert len(plan['questoes'])==50 and all(q['estado']=='APROVADA' for q in plan['questoes']), 'Faltam aprovações na versão atual'
    data=deliveries(plan)
    keys=['id','materia','topico','versao','enunciado','alternativas','gabarito','justificativas','resolucao','fontes']
    questions=[]
    for record in plan['questoes']:
        q=data[record['id']]
        check_question(record,q)
        questions.append({'numero':record['numero'],**{k:q[k] for k in keys}})
    assert sorted(q['numero'] for q in questions)==list(range(1,51))
    assert len({q['id'] for q in questions})==50
    for task in plan['elaboradores']:
        assert sum(q['id'] in task['ids'] for q in questions)==task['quantidade']
    prior=load(BASE/'questoes-anteriores.json')
    assert not ({q['id'] for q in questions}&{q['id'] for q in prior})
    assert not ({q['enunciado'].strip() for q in questions}&{q['enunciado'].strip() for q in prior})
    dest=BASE/'montagem'
    dest.mkdir(exist_ok=True)
    criado_em=plan['data']+'T'+datetime.now(timezone(timedelta(hours=-3))).strftime('%H:%M:%S')+'-03:00'
    d={'schemaVersao':1,'id':'SIM-005','titulo':plan['titulo'],'descricao':'50 questões autorais de conhecimentos específicos, com gabarito comentado. Distribuição de treino e rodízio de tópicos em relação aos simulados anteriores.','criadoEm':criado_em,'questoes':questions}
    save(dest/'simulado.json',d)
    lines=[plan['titulo'],'Conhecimentos específicos — 50 questões','Instruções: selecione uma única alternativa, de A a E, em cada questão. O gabarito comentado está em arquivo separado.','']
    explanations=[plan['titulo']+' — Gabarito comentado','']
    control=['ID: SIM-005','Quantidade: 50','Situação: PRONTO_NAO_RESOLVIDO','Distribuição: quotas de treino registradas no plano; não representa incidência oficial da FCC.','Conformidade: 50 versões com três pareceres favoráveis; fundamentação técnica de responsabilidade dos elaboradores.','Entrega: Backend/simulados/simulados pendentes/SIM-005/','Arquivos: simulado.json, simulado.txt, gabarito-comentado.txt, controle.txt.','']
    for task in plan['elaboradores']:
        control.append(f"{task['codigo']} | {task['materia']} | {task['quantidade']}")
    control.extend(['','MAPEAMENTO E APROVAÇÕES'])
    for q,record in zip(questions,plan['questoes']):
        lines.extend([f"QUESTÃO {q['numero']:02d}",q['enunciado'],'',*[f"{k}) {q['alternativas'][k]}" for k in LETTERS],''])
        keytext=read(ROOT/record['pasta']/q['versao']/'gabarito-comentado.txt')
        explanations.extend([f"QUESTÃO {q['numero']:02d}",keytext.strip(),''])
        control.append(f"{q['numero']:02d} | {q['id']} | {q['versao']} | controle: {record['controle']}")
        for profile,audit in record['auditorias'].items():
            control.append(f"  {profile} | {audit['responsavel']} | APROVADA | {audit['parecer']} | retorno: {audit['retorno']}")
    for filename,content in [('simulado.txt',lines),('gabarito-comentado.txt',explanations),('controle.txt',control)]:
        (dest/filename).write_text('\n'.join(content)+'\n',encoding='utf-8')
    subprocess.run(['node','Backend/Code/validar-simulado.mjs',str(dest/'simulado.json')],cwd=ROOT,check=True)
    save(BASE/'conferencia-de-montagem.json',{'simulado':'SIM-005','total':50,'numeracao':'1 a 50 sem lacunas','idsDistintos':50,'auditoriasFavoraveis':150,'textosComparadosComTxt':True,'igualdadeTextualComAnteriores':False,'arquivos':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in dest.iterdir() if p.is_file()}})
    plan['estado']='MONTAGEM_VALIDADA'
    plan['montagem']={'estado':'VALIDADA', 'pasta':relative(dest), 'quantidade':50, 'relatorio':relative(BASE/'conferencia-de-montagem.json')}
    plan['historico'].append({'data':'2026-12-01','evento':'Montagem de 50 questões aprovada no validador; cotejo exato de enunciados, opções, gabaritos, resoluções e comentários com os TXT; fontes preservadas.'})
    update_summary(plan)

def publish(plan):
    assert plan['estado']=='MONTAGEM_VALIDADA'
    audits(plan)
    assert all(q['estado']=='APROVADA' for q in plan['questoes']), 'Parecer vigente retirou aprovação após montagem'
    dest=ROOT/'Backend/simulados/simulados pendentes/SIM-005'
    assert not dest.exists(),'Destino já existe'
    audit_results=load(BASE/'conferencia-de-montagem.json')
    for filename,sha in audit_results['arquivos'].items():
        assert hashlib.sha256((BASE/'montagem'/filename).read_bytes()).hexdigest()==sha
    preflight=[]
    for record in plan['questoes']:
        source=(ROOT/record['pasta']).resolve()
        target=(ROOT/record['pasta'].replace('/questoes pendentes/','/questoes auditadas/')).resolve()
        assert source.is_relative_to((ROOT/'Backend/questoes/questoes pendentes').resolve())
        assert target.is_relative_to((ROOT/'Backend/questoes/questoes auditadas').resolve())
        assert source.is_dir() and not target.exists()
        preflight.append((record,source,target))
    movement=[]
    for record,source,target in preflight:
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.move(str(source),str(target))
        old=record['pasta']
        new=relative(target)
        movement.append({'id':record['id'],'origem':old,'destino':new,'motivo':'Três confirmações favoráveis legítimas da versão atual; promoção pelo coordenador.'})
        record['pastaOriginal']=old
        record['pasta']=new
        record['controle']=new+'/controle.txt'
        # Preserva registros originais, anotando a localização atual separadamente.
        for audit in record['auditorias'].values():
            audit['parecerOriginal']=audit['parecer']
            audit['parecer']=audit['parecer'].replace(old,new)
    save(BASE/'movimentacoes-questoes.json',movement)
    # Ajusta somente localizadores do controle de montagem; os textos aprovados permanecem intactos.
    cp=BASE/'montagem'/'controle.txt'
    content=read(cp)
    shutil.copy2(cp,BASE/'montagem-controle-antes-da-promocao.txt')
    for m in movement:
        content=content.replace(m['origem'],m['destino'])
    cp.write_text(content,encoding='utf-8')
    dest.mkdir(parents=True)
    for filename in ['simulado.json','simulado.txt','gabarito-comentado.txt','controle.txt']:
        shutil.copy2(BASE/'montagem'/filename,dest/filename)
    plan['estado']='SIMULADO_PRONTO_NAO_RESOLVIDO'
    plan['montagem']['estado']='ENTREGUE'
    plan['entrega']=relative(dest)
    plan['historico'].append({'data':'2026-12-01','evento':'50 questões promovidas para auditadas; quatro arquivos completos publicados em simulados pendentes/SIM-005. Resolução do usuário não iniciada.'})
    update_summary(plan)
    save(BASE/'conferencia-publicacao.json',{'simulado':'SIM-005','estado':'SIMULADO_PRONTO_NAO_RESOLVIDO','arquivos':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in dest.iterdir() if p.is_file()},'quantidade':50,'pareceresFavoraveis':150})
    print('SIMULADO_PRONTO - NAO_RESOLVIDO: '+relative(dest))

def preserved():
    results=[]
    for original in load(BASE/'preservacao-anteriores.json'):
        p=ROOT/original['caminho']
        results.append({'caminho':original['caminho'],'preservado':p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==original['sha256']})
    save(BASE/'conferencia-preservacao-anteriores.json',results)
    assert all(r['preservado'] for r in results), 'Arquivo anterior alterado; verificar atividade do estudante'
    print(f'{len(results)} arquivos de simulados anteriores preservados.')

def finalcheck(plan):
    assert plan['estado']=='SIMULADO_PRONTO_NAO_RESOLVIDO'
    data=deliveries(plan)
    for record in plan['questoes']:
        _,_,_,sha=check_question(record,data[record['id']])
        assert record['estado']=='APROVADA'
        assert record['confirmacaoElaborador']['versao']==record['versao']
        for profile,audit in record['auditorias'].items():
            assert audit['resultado']=='APROVADA' and audit['sha256Textos']==sha
            assert (ROOT/audit['parecer']).is_file()
    baseline=load(BASE/'auditoria/manifesto-inicial-completo.json')
    for slug,owner in PROFILES.values():
        original=load(BASE/'auditoria/historico'/f'retornos-{slug}-v01.json')
        assert original['responsavel']=='/root/'+owner
        assert len(original['questoes'])==50 and all(q['versao']=='v01' for q in original['questoes'])
        assert {q['id']:q['sha256Textos'] for q in original['questoes']}=={q['id']:q['sha256Textos'] for q in baseline['questoes']}
    for original in baseline['questoes']:
        record=next(q for q in plan['questoes'] if q['id']==original['id'])
        oldfolder=ROOT/record['pasta']/original['versao']
        assert digest(oldfolder/'questao.txt',oldfolder/'gabarito-comentado.txt')==original['sha256Textos'], (original['id'],'Texto original de v01 modificado')
    dest=ROOT/plan['entrega']
    report=load(BASE/'conferencia-publicacao.json')
    for filename,sha in report['arquivos'].items():
        assert hashlib.sha256((dest/filename).read_bytes()).hexdigest()==sha
    assert not (dest/'progresso.json').exists() and not (dest/'resultado.json').exists()
    preserved()
    save(BASE/'conferencia-final.json',{'simulado':'SIM-005','estado':'SIMULADO_PRONTO_NAO_RESOLVIDO','total':50,'idsDistintos':50,'versoes':dict(Counter(q['versao'] for q in plan['questoes'])),'pareceresVigentes':150,'confirmacoesLegitimas':True,'textosDosAutoresPreservadosAposPublicacao':True,'retornosAuditoriaV01Arquivados':True,'resolucaoDoEstudanteIniciada':False})
    print('Conferência final concluída: 50 questões, 150 pareceres vigentes e nenhuma resposta do estudante.')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=['authors','stage','audits','registerauditors','assemble','publish','preserved','finalcheck'])
    parser.add_argument('--responsaveis',nargs='+',choices=['a','b','c'],default=['a','b','c'])
    args=parser.parse_args()
    if args.command=='preserved':
        preserved()
    elif args.command=='authors':
        authors(load(BASE/'plano.json'),args.responsaveis)
    else:
        globals()[args.command](load(BASE/'plano.json'))
