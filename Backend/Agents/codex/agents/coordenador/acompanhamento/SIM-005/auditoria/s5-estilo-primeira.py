from pathlib import Path
import json

BASE=Path(__file__).resolve().parent
OBS={
'BAN-DS-07-0013':'Cenário institucional com política delimitada e comparação de decisão; comando afirmativo único, opções verbais em publicar/bloquear, com razões completas. Formato de aplicação de requisito, sem proposições numeradas ou código.',
'BAN-DS-07-0014':'Sequência operacional em Docker com premissas de persistência explicitadas; comando pede o destino de um arquivo. As cinco opções completam a oração e apresentam hipóteses comparáveis sobre esse destino.',
'BAN-DS-07-0015':'Situação de observabilidade com cadeia A–B–C e objetivo de correlação; comando pede conduta dos serviços. Opções em infinitivo, comparando mecanismos; vocabulário técnico integrado ao cenário.',
'BAN-DS-08-0009':'Cenário de duas threads, operações delimitadas e objetivo de exclusão mútua. Cinco configurações sintaticamente paralelas combinam valor inicial e posição das operações; extensão funcional para tornar a tarefa identificável.',
'BAN-DS-08-0010':'Configuração de administração de diretório, versão declarada e condições de interferência afastadas. Comando pede ação do administrador; alternativas comparáveis de vinculação e configuração de GPO.',
'BAN-DS-09-0013':'Enunciado curto com dado técnico isolado e comando de equivalência de representação; cinco opções homogêneas em notação IPv6. Não há necessidade editorial de acrescentar cenário institucional.',
'BAN-DS-09-0014':'Cenário sequencial de dois quadros, tabela inicialmente vazia e condições definidas. Comando solicita um par ordenado de resultados; alternativas homogêneas usam portas de saída em duas posições.',
'BAN-DS-09-0015':'Descrição textual de topologia e mudança de custo, seguida de nova convergência. Comando solicita próximos saltos e custo; opções são pares de informação do mesmo tipo. Dados e premissas longos têm função na leitura.',
'BAN-DS-10-0009':'Item de associação entre protocolos e funções, com cinco afirmações completas. A primeira frase já explicita SIP para estabelecer chamadas e RTP para áudio; encaminhar essa redundância observável ao perfil de pistas para avaliar eventual revelação da associação, sem resolver o conteúdo.',
'BAN-DS-10-0010':'Descrição de fluxo HTTP entre clientes e servidores internos, seguida de identificação do papel. Opções são classificações com explicação de função. Não há código nem proposições a demandar formato especial.',
'BAN-DS-11-0017':'Cenário RBAC com pessoas, papéis e alteração de configuração; comando de consequência futura. Alternativas comparam permissões de Ana e Bruno em frases completas, mantendo os agentes identificados.',
'BAN-DS-11-0018':'Cenário de assinatura de arquivo com transformação de bytes, aparências distintas e premissas claras. Comando prevê sucesso/falha da verificação; opções apresentam resultado e justificativa em construção paralela.',
'BAN-DS-11-0019':'Situação institucional com incidente e decisão de continuidade da estratégia. Opções de ação verbal, acompanhadas de motivos. A identificação dos controles integra a contextualização.',
'BAN-DS-11-0020':'Autenticação com valores N1/N2 e verificações descritas; comando pede decisão em relação ao vínculo. Opções verbais de aceitar/rejeitar/substituir/ignorar, com critérios explicitados.',
'BAN-DS-12-0009':'Duas ações rotuladas I/II com números de máquinas e capacidade; comando pede classificação respectivamente. Opções são pares homogêneos de denominações. As ações não são proposições de verdade/falsidade.',
'BAN-DS-12-0010':'Cenário de contrato com responsabilidades explícitas e proposta de mudança; comando solicita decisão à luz do contrato. Alternativas de ação com razões, sem exigir formatar uma norma real.',
'BAN-DS-13-0005':'Estado inicial de repositório com nomes de ramos, dois commits e refspec; comando pede dois destinos após um comando. As alternativas mantêm o mesmo par main/origin-main e uma hipótese de merge.',
'BAN-DS-14-0005':'Pseudocódigo numerado seguido de definições operacionais da medição e um teste. Comando de dois resultados percentuais; cinco pares homogêneos. A definição de medição dá contexto ao raciocínio e não foi avaliada tecnicamente.',
'BAN-DS-15-0005':'Política de governança descrita no próprio caso e alteração ainda não aprovada. Comando de encaminhamento; alternativas são fluxos de responsabilidade e momento de publicação, em frases completas.',
}
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
records={q['id']:q for q in manifest['questoes']}
result={'simulado':'SIM-005','responsavel':'/root/s5_aud_estilo','perfil':'ESTILO_FCC','fase':'primeira leitura somente de enunciados e alternativas, antes das referências do elaborador','data':'2026-12-01','questoes':[{'id':qid,'versao':records[qid]['versao'],'observacao':obs} for qid,obs in OBS.items()]}
target=BASE/'primeira-estilo-v01-lote-c.json'
assert not target.exists()
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('19 observações de primeira leitura registradas antes de consultar referências/gabaritos.')
