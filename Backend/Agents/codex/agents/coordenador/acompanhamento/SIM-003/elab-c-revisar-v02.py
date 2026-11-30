import copy
import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
AUTHOR='/root/elab_c'
DATE='2026-11-30'
LETTERS='ABCDE'
IDS=['BAN-DS-11-0012','BAN-DS-12-0006']
plan=json.loads((BASE/'plano.json').read_text(encoding='utf-8'))
reserved={q['id']:q for q in plan['questoes'] if q['id'] in IDS}
deliveries={code:json.loads((BASE/'entregas'/f'{code}.json').read_text(encoding='utf-8')) for code in ['11','12']}
originals=copy.deepcopy(deliveries)
versions_before={}
for qid in IDS:
    folder=ROOT/reserved[qid]['pasta']
    for p in (folder/'v01').iterdir():
        if p.is_file(): versions_before[p.relative_to(ROOT).as_posix()]=hashlib.sha256(p.read_bytes()).hexdigest()
    assert not (folder/'v02').exists(),'v02 já existe: não sobrescrever'
    control=folder/'controle.txt'
    text=control.read_text(encoding='utf-8')
    assert 'Versão atual completa: v01' in text
    text=text.replace('Estado: PENDENTE_AUDITORIA','Estado: EM_REVISAO').replace('Versão em elaboração: nenhuma','Versão em elaboração: v02')
    text=text.replace('Pendências: nenhuma de elaboração; aguardam-se as três auditorias independentes.','Pendências: nova v02 em elaboração em resposta aos apontamentos registrados; v01 permanece a última completa.')
    text+=f'- {DATE}, v02 em elaboração por {AUTHOR}; recebido pedido formal de revisão; v01 e pareceres preservados.\n'
    control.write_text(text,encoding='utf-8')

def source(title,url,loc):
    return {'titulo':title,'url':url,'localizador':loc+' Consulta efetiva via web em '+DATE+'.'}

changes={
'BAN-DS-11-0012':{
'topico':'OWASP Top 10:2021: hardening, credenciais por ambiente e tratamento de erros',
'enunciado':'Uma revisão encontra, em produção, aplicações de exemplo acessíveis, uma conta administrativa necessária que ainda utiliza a credencial padrão e respostas de erro que divulgam a pilha de execução a usuários comuns. A instituição prepara uma configuração de segurança repetível para homologação e produção, conforme as recomendações de prevenção da categoria A05:2021 do OWASP Top 10.\n\nO conjunto de medidas que atende a essas recomendações é',
'alternativas':{
'A':'excluir os exemplos do pacote de produção, adotar credenciais administrativas exclusivas por ambiente e enviar erros genéricos ao cliente, com diagnóstico em logs internos protegidos.',
'B':'excluir os exemplos do pacote de produção, adotar uma credencial administrativa comum aos dois ambientes e enviar erros genéricos ao cliente, com diagnóstico em logs internos protegidos.',
'C':'desativar a listagem dos diretórios de exemplos, adotar credenciais administrativas exclusivas por ambiente e enviar erros genéricos ao cliente, com diagnóstico em logs internos protegidos.',
'D':'excluir os exemplos do pacote de produção, alterar o nome de login da conta administrativa e enviar erros genéricos ao cliente, com diagnóstico em logs internos protegidos.',
'E':'excluir os exemplos do pacote de produção, adotar credenciais administrativas exclusivas por ambiente e enviar os detalhes da pilha de execução aos clientes que já estejam autenticados.'},
'gabarito':'A',
'resolucao':'A05:2021 recomenda uma plataforma mínima, sem exemplos desnecessários, um processo repetível de configuração com credenciais distintas por ambiente e tratamento que evite divulgar detalhes internos ao usuário. A combina essas medidas; o diagnóstico continua disponível em registros internos protegidos. B introduz compartilhamento de credencial entre ambientes. C impede listar diretórios, mas não impede acessar os exemplos por suas URLs. D muda o identificador da conta, sem substituir sua credencial padrão. E condiciona a exposição à autenticação comum, o que não a transforma em um canal de diagnóstico interno autorizado.',
'justificativas':{
'A':'Atende: remove os exemplos dispensáveis, substitui a credencial padrão por credenciais exclusivas de cada ambiente e separa o erro público do diagnóstico interno.',
'B':'Não atende: a credencial comum entre homologação e produção contraria a recomendação de credenciais distintas por ambiente, embora as outras duas medidas sejam adequadas.',
'C':'Não atende: desativar listagem não desinstala nem bloqueia uma aplicação de exemplo cuja URL seja conhecida. As outras duas medidas são compatíveis com o objetivo.',
'D':'Não atende: renomear o login não altera o segredo padrão ainda utilizado pela conta; a credencial conhecida continua sendo o problema, mesmo com outro identificador.',
'E':'Não atende: autenticar um usuário comum não o autoriza a receber detalhes internos da implementação. Esses detalhes devem servir ao diagnóstico em um canal interno protegido.'},
'technicalSources':[
source('OWASP — Top 10:2021, A05 Security Misconfiguration','https://top10.owasp.org/2021/A05_2021-Security_Misconfiguration/index.html','Description, itens de recursos desnecessários, contas e credenciais padrão e erros com stack traces; How to Prevent, hardening repetível, plataforma mínima e credenciais diferentes por ambiente. Mantida a edição 2021.'),
source('OWASP — Error Handling Cheat Sheet','https://cheatsheetseries.owasp.org/cheatsheets/Error_Handling_Cheat_Sheet.html','Objective e Proposition: resposta genérica ao usuário e detalhes de erro registrados no servidor para investigação. Fundamenta a separação entre erro público e diagnóstico interno.')],
'difficulty':'média',
'response':'''APONTAMENTO 1
Referência no parecer: ACHADO 01 de parecer-pistas-de-resposta.txt, v01, /root/aud_pistas.
Problema apontado: quatro distratores afirmavam manter as exposições, enquanto só A propunha sua redução; a oposição lexical permitia favorecer A antes de discriminar medidas técnicas.
Resposta do elaborador: concordo. A v01 usava intervenções de outras finalidades e não exigia comparar condutas pertinentes de configuração.
Alteração realizada: reescrevi enunciado e as cinco opções. Todas são agora propostas comparáveis de hardening, com combinações de ações sobre exemplos, conta administrativa e tratamento de erros. Os distratores têm erros técnicos localizados: compartilhar credencial entre ambientes, confundir ocultação de listagem com remoção de aplicações, confundir renomeação do login com troca da credencial e divulgar diagnóstico a usuários comuns autenticados. Não se usa a declaração de manter exposições como chave de descarte. Reescrevi resolução e comentários de A a E e acrescentei fonte de tratamento de erros.
Evidência: OWASP Top 10:2021, A05, Description e How to Prevent, e OWASP Error Handling Cheat Sheet, Objective e Proposition, consultados efetivamente em 2026-11-30; localizadores e URLs no gabarito v02. A letra A permanece por decisão técnica após nova conferência das cinco opções, sem tomar o parecer como certificação da resposta.
Situação do apontamento: respondido para reavaliação; ainda sem aprovação da v02.

APONTAMENTO 2
Referência no parecer: parecer-estilo-fcc.txt e parecer-redacao-e-conformidade.txt, v01, /root/aud_estilo e /root/aud_redacao.
Problema apontado: nenhum impeditivo nesses dois perfis para v01.
Resposta do elaborador: as aprovações são preservadas exclusivamente como histórico da v01. Como o conteúdo mudou, solicito reavaliação integral dos três perfis para v02.
Alteração realizada: identificação, fontes editoriais e estrutura da entrega conferidas novamente na nova versão.
Evidência: arquivos v01 preservados; nova entrega v02 completa.
Situação do apontamento: nova versão encaminhada para reavaliação, sem transferência de aprovação anterior.'''
},
'BAN-DS-12-0006':{
'topico':'Serviços gerenciados de mensageria: dead-letter queue e triagem de falhas persistentes',
'enunciado':'Uma aplicação utiliza uma fila gerenciada e observa mensagens com um esquema de dados que os consumidores não conseguem interpretar. Essas mensagens continuam falhando mesmo quando os consumidores estão saudáveis; as demais são processadas normalmente. Não há dependência de ordem entre as mensagens. O serviço permite configurar um limite de tentativas e uma fila de mensagens mortas (dead-letter queue — DLQ).\n\nA equipe quer limitar o esforço gasto nas falhas persistentes, dar continuidade às demais mensagens e preservar informações para investigar a causa e, quando viável, reprocessar as rejeitadas. A política adequada é',
'alternativas':{
'A':'configurar retenção curta na fila principal e alerta de expiração, usando o vencimento das mensagens como condição para iniciar a investigação do conteúdo rejeitado.',
'B':'configurar limite de tentativas e DLQ com retenção e alerta, analisar as mensagens isoladas e seus logs e autorizar o reprocessamento depois de tratar a causa da rejeição.',
'C':'configurar DLQ e uma rotina de retorno contínuo à fila principal, usando cada retorno como nova oportunidade de os mesmos consumidores interpretarem o esquema recebido.',
'D':'configurar DLQ com retenção e alerta, interpretar a transferência como sucesso da operação de negócio e liberar as mensagens para descarte assim que o alerta for emitido.',
'E':'configurar mais consumidores na fila principal e ampliar as tentativas, usando a distribuição da carga como medida para eliminar as falhas de compatibilidade do esquema.'},
'gabarito':'B',
'resolucao':'A DLQ permite retirar do fluxo normal as mensagens que excedem a política de tentativas e preservá-las para diagnóstico. Retenção adequada e alerta dão à equipe tempo e sinal para analisar conteúdo e logs. A causa deve ser tratada antes de liberar um reprocessamento controlado; mover a mensagem não corrige seu esquema nem comprova sucesso de negócio. Expiração com perda do conteúdo dificulta investigação, retorno contínuo perpetua tentativas e mais consumidores não alteram a compatibilidade do esquema que todos utilizam. A ausência de dependência de ordem evita atribuir à DLQ uma garantia de ordenação não declarada.',
'justificativas':{
'A':'Não atende: expiração remove mensagens antes da análise proposta e pode eliminar o conteúdo necessário à investigação; não substitui o isolamento operacional em DLQ.',
'B':'Atende: limita tentativas no fluxo principal, isola as falhas persistentes, preserva evidências para triagem e condiciona nova liberação ao tratamento da causa.',
'C':'Não atende: a devolução contínua sem correção apenas renova o ciclo de falhas; os mesmos consumidores não passam a compreender o esquema por receberem outra vez o conteúdo.',
'D':'Não atende: encaminhar à DLQ sinaliza insucesso de processamento, e não conclusão da operação de negócio. Emitir um alerta também não substitui a análise do conteúdo preservado.',
'E':'Não atende: ampliar capacidade pode ajudar um gargalo de carga, mas o cenário identifica incompatibilidade de esquema com consumidores saudáveis, que não é corrigida pela distribuição de trabalho.'},
'technicalSources':[
source('AWS — Using dead-letter queues in Amazon SQS','https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html','Introdução e Using policies for dead-letter queues: isolamento de mensagens não processadas, análise de conteúdo/logs e limite de recebimentos; Understanding message retention periods: preservação por retenção. Conceito aplicado a serviço genérico, sem cobrar limites específicos AWS.'),
source('AWS — Configure a dead-letter queue redrive in Amazon SQS','https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-configure-dead-letter-queue-redrive.html','Introdução; Configuring a dead-letter queue redrive, controle de velocidade e observação de que redrive não filtra nem modifica mensagens. Fundamenta a separação entre mover para reprocessamento e corrigir o conteúdo ou a aplicação.')],
'difficulty':'média',
'response':'''APONTAMENTO 1
Referência no parecer: pedido-revisao-cobertura.txt do acompanhamento SIM-003, emitido pela coordenação /root, com observações independentes de /root/aud_estilo, /root/aud_pistas e /root/aud_redacao.
Problema apontado: BAN-DS-12-0006 v01 repetia o objetivo de BAN-DS-06-0010 ao cobrar reentrega após persistência/antes de ACK e idempotência atômica.
Resposta do elaborador: concordo com o ajuste de cobertura. O bloco permite outros recortes em serviços gerenciados de mensageria.
Alteração realizada: substituí o cenário e todas as alternativas, resolução e comentários por um problema de falhas persistentes de interpretação de esquema, limite de tentativas, isolamento em DLQ e triagem antes de redrive. A nova questão não cobra deduplicação, falha entre commit e ACK ou registro atômico. Mantive o ID, a matéria, a vaga e o número 45, conforme o plano; a dificuldade foi reestimada como média.
Evidência: fontes primárias AWS Using dead-letter queues e Configure a dead-letter queue redrive, efetivamente consultadas em 2026-11-30, com seções e URLs no gabarito v02. O recorte é documentado no campo tópico e no controle.
Situação do apontamento: respondido para reavaliação e reconferência de cobertura; v02 ainda depende das três auditorias.

APONTAMENTO 2
Referência no parecer: parecer-estilo-fcc.txt, parecer-pistas-de-resposta.txt e parecer-redacao-e-conformidade.txt de v01, /root/aud_estilo, /root/aud_pistas e /root/aud_redacao.
Problema apontado: nenhum impeditivo formal na v01; os registros de estilo e redação também anotaram a semelhança de objetivo comunicada à coordenação.
Resposta do elaborador: a revisão responde ao ajuste de cobertura acolhido pelo coordenador, sem reinterpretar os pareceres como reprovação técnica. As aprovações v01 permanecem históricas.
Alteração realizada: gerada nova versão completa para avaliação integral; nenhuma aprovação antiga foi transportada para v02.
Evidência: todos os arquivos e pareceres v01 preservados por hash; nova v02 com identidade e correspondência TXT/JSON conferidas.
Situação do apontamento: nova versão encaminhada para reavaliação dos três perfis.'''
}
}

for qid,change in changes.items():
    code=qid[7:9]; data=deliveries[code]
    q=next(q for q in data['questoes'] if q['id']==qid)
    for key in ['topico','enunciado','alternativas','gabarito','resolucao','justificativas']: q[key]=change[key]
    q['versao']='v02';q['dificuldadeEstimada']=change['difficulty']
    q['fontes']=change['technicalSources']+[s for s in q['fontes'] if s['titulo'].startswith('FCC') or s['titulo'].startswith('Conteúdo programático')]
    q['verificacoes']=[
        'Revisão documental: fontes primárias indicadas efetivamente reabertas ou consultadas em 2026-11-30 nas seções registradas; conferidos os conceitos usados no novo cenário.',
        'Revisão analítica: cinco alternativas e comentários reavaliados, com uma única resposta nas condições declaradas. Não houve execução de serviço de nuvem ou experimento de configuração.',
        'Revisão editorial: leitura dos três pareceres v01 e resposta aos apontamentos; conferida a referência FCC TRT4/2022, A14 Tipo 001, questão 32, página 8. V01 e pareceres preservados; v02 não está aprovada.']
    style=q['referenciasEstilo'][0]
    style['caracteristicaAplicada']='Cenário técnico com objetivo funcional, comando direto e cinco propostas comparáveis sobre o mecanismo apresentado; comparação editorial com a questão 32.'
    for s in q['fontes']:
        if s['titulo'].startswith('FCC'):
            s['localizador']='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt, seção === PAGINA 8 ===, questão 32. Cenário funcional seguido de cinco afirmações técnicas comparáveis; referência exclusivamente editorial conferida na revisão em 2026-11-30.'
    folder=ROOT/reserved[qid]['pasta']; version=folder/'v02';version.mkdir()
    header=f"ID: {qid}\nVersão: v02\nMatéria: {q['materia']}\nTópico: {q['topico']}\n\nENUNCIADO\n{q['enunciado']}\n\n"
    (version/'questao.txt').write_text(header+'\n'.join(k+') '+q['alternativas'][k] for k in LETTERS)+'\n',encoding='utf-8')
    src='\n'.join('- '+s['titulo']+' | '+s.get('url',s.get('arquivo',''))+' | '+s['localizador'] for s in q['fontes'] if not s['titulo'].startswith('FCC'))
    ref=f"- Órgão, cargo e ano: {style['orgao']}; {style['cargo']}; {style['ano']}.\n- Caderno, questão e página: {style['caderno']}; questão {style['questao']}; página {style['pagina']}.\n- Origem verificável: {style['origem']}.\n- Característica observada e aplicação nesta questão autoral: {style['caracteristicaAplicada']}\n- Limites da referência: {style['limites']}"
    answer=f"ID: {qid}\nVersão: v02\nGabarito proposto: {q['gabarito']}\nO que o comando pede: identificar a alternativa que atende corretamente às condições declaradas.\n\nRESOLUÇÃO\n{q['resolucao']}\n\nANÁLISE INDIVIDUAL DAS ALTERNATIVAS\n"+'\n'.join(k+') '+q['justificativas'][k] for k in LETTERS)+f'\n\nFONTES TÉCNICAS CONSULTADAS\n{src}\n\nREFERÊNCIAS REAIS DE ESTILO FCC\n{ref}\n\nVERIFICAÇÕES REALIZADAS\n'+'\n'.join('- '+v for v in q['verificacoes'])+'\n\nPENDÊNCIAS\nNenhuma de elaboração; aguardando reauditoria da v02 nos três perfis.\n'
    (version/'gabarito-comentado.txt').write_text(answer,encoding='utf-8')
    papers='\n'.join('- '+reserved[qid]['pasta']+'/v01/'+p+'; responsável '+a for p,a in [('parecer-estilo-fcc.txt','/root/aud_estilo'),('parecer-pistas-de-resposta.txt','/root/aud_pistas'),('parecer-redacao-e-conformidade.txt','/root/aud_redacao')])
    if code=='12':papers+='\n- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/pedido-revisao-cobertura.txt; responsável /root.'
    reply=f'ID: {qid}\nVersão de origem: v01\nNova versão: v02\nResponsável pela revisão: {AUTHOR}\nPareceres recebidos:\n{papers}\n\n'+change['response']+'\n\nPENDÊNCIAS RESTANTES\nNenhuma de elaboração. Os apontamentos foram respondidos para reavaliação. Aguardando ESTILO_FCC, PISTAS_DE_RESPOSTA e REDACAO_E_CONFORMIDADE da v02; nenhuma aprovação de v01 vale automaticamente para a nova versão.\n'
    (version/'resposta-a-revisao.txt').write_text(reply,encoding='utf-8')
    control=folder/'controle.txt';text=control.read_text(encoding='utf-8')
    old=next(q for q in originals[code]['questoes'] if q['id']==qid)
    text=text.replace('Estado: EM_REVISAO','Estado: PENDENTE_REAUDITORIA').replace('Versão atual completa: v01','Versão atual completa: v02').replace('Versão em elaboração: v02','Versão em elaboração: nenhuma')
    text=text.replace('/v01/questao.txt','/v02/questao.txt').replace('/v01/gabarito-comentado.txt','/v02/gabarito-comentado.txt')
    text=text.replace('Objetivo da questão: '+old['topico'],'Objetivo da questão: '+q['topico'])
    text=text.replace('Dificuldade estimada: '+old['dificuldadeEstimada'],'Dificuldade estimada: '+q['dificuldadeEstimada'])
    text=text.replace('Pendências: nova v02 em elaboração em resposta aos apontamentos registrados; v01 permanece a última completa.','Pendências: nenhuma de elaboração; aguardando as três reauditorias independentes da v02.')
    text+=f'- {DATE}, v02 completa entregue por {AUTHOR}; cenário, alternativas, resolução e fontes revisados; resposta-a-revisao.txt salva; PENDENTE_REAUDITORIA sem transferência das aprovações v01.\n'
    control.write_text(text,encoding='utf-8')

# Somente as duas questões autorizadas mudam nos arquivos de entrega.
for code,data in deliveries.items():
    for q in data['questoes']:
        if q['id'] not in IDS:
            assert q==next(v for v in originals[code]['questoes'] if v['id']==q['id'])
    backup=BASE/'entregas-v01'/f'{code}.json';backup.parent.mkdir(exist_ok=True)
    assert not backup.exists()
    backup.write_bytes((BASE/'entregas'/f'{code}.json').read_bytes())
    (BASE/'entregas'/f'{code}.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

returns_path=BASE/'retornos-elab-c.json';backup=BASE/'retornos-elab-c-v01.json'
assert not backup.exists();backup.write_bytes(returns_path.read_bytes())
returns=json.loads(returns_path.read_text(encoding='utf-8'))
for item in returns:
    if item['questao'] in IDS:
        item['versao']='v02'
        item['enunciado']=item['enunciado'].replace('/v01/','/v02/')
        item['gabaritoComentado']=item['gabaritoComentado'].replace('/v01/','/v02/')
        item['respostaRevisao']=reserved[item['questao']]['pasta']+'/v02/resposta-a-revisao.txt'
        item['pendencias']='nenhuma de elaboração; aguardando as três reauditorias da v02'
        item['resultado']='ELABORACAO_CONCLUIDA'
returns_path.write_text(json.dumps(returns,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for path,digest in versions_before.items():assert hashlib.sha256((ROOT/path).read_bytes()).hexdigest()==digest,path
evidence={'responsavel':AUTHOR,'data':DATE,'resultado':'ELABORACAO_CONCLUIDA','versoesAnterioresPreservadas':versions_before,'questoesRevisadas':[{'id':qid,'versao':'v02','arquivos':[reserved[qid]['pasta']+'/v02/'+n for n in ['questao.txt','gabarito-comentado.txt','resposta-a-revisao.txt']]} for qid in IDS],'outrasQuestoesNosJSON':'objetos conferidos iguais ao original','retornosV01':'retornos-elab-c-v01.json','pendencias':'aguardando três reauditorias v02'}
(BASE/'elab-c-preservacao-revisao-v02.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('ELABORACAO_CONCLUIDA: 2 v02; 17 v01 nos retornos; v01 e pareceres preservados por hash.')
