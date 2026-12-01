from pathlib import Path
import json
import hashlib
import shutil
BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
QID='BAN-DS-10-0009'
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
record=next(q for q in manifest['questoes'] if q['id']==QID)
assert record['versao']=='v02'
folder=ROOT/record['pasta']
qt=(folder/'questao.txt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
kt=(folder/'gabarito-comentado.txt').read_text(encoding='utf-8-sig').replace('\r\n','\n')
sha=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()
assert sha==record['sha256Textos']
assert (folder/'resposta-a-revisao.txt').is_file()
assert (folder.parent/'v01/parecer-estilo-fcc.txt').is_file()
first=BASE/'primeira-estilo-v02.json'
obs=json.loads(first.read_text(encoding='utf-8'))['questoes'][0]['observacao']
rel=lambda p:p.relative_to(ROOT).as_posix()
text=f'''Simulado: SIM-005
Questão: BAN-DS-10-0009
Versão examinada: v02
Responsável: /root/s5_aud_estilo
Perfil: ESTILO_FCC
Data: 2026-12-01
Resultado: APROVADA
Parecer anterior substituído: nenhum da mesma versão; parecer v01 preservado em {rel(folder.parent/'v01/parecer-estilo-fcc.txt')}.
Escopo: avaliação de conformidade no perfil indicado; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {rel(folder/'questao.txt')} — primeira leitura do corpo público.
- {record['controle']} — identificação e versão atual v02.
- {rel(folder/'gabarito-comentado.txt')} — seção de referências FCC, após primeira leitura.
- {rel(folder/'resposta-a-revisao.txt')} — resposta ao achado de pistas.
- {rel(folder.parent/'v01/parecer-estilo-fcc.txt')} — parecer anterior do perfil, preservado.
- {rel(first)} — observação independente de v02, anterior às referências.
- Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt — questão 32, página 8, novamente consultada.
- {rel(BASE/'referencias-estilo-consultadas.txt')} — identidade, origem e limites da amostra.

PRIMEIRA LEITURA SEM GABARITO
{obs}

CRITÉRIOS EXAMINADOS
- Primeira leitura anterior às referências e à resposta do autor: atendida, com registro independente de v02 no arquivo indicado.
- Identidade e origem da referência: TRT4, Analista Judiciário — TI, 2022, A14 Tipo 001, questão 32, página 8; identidade e cabeçalho confirmados na extração, cópia secundária identificada no registro de consulta.
- Comando e cenário: o novo comando pede uma descrição correta das funções em uma captura. A referência contextualiza um mecanismo e solicita uma afirmação correspondente. Ambos mantêm uma tarefa direta, em linguagem técnica objetiva, sem impor cenário ou comprimento fixos.
- Organização e alternativas: cinco afirmações completas com as mesmas entidades SIP/RTP, apresentadas como funções alternativas. A organização responde a um comando comum e continua compatível com a estrutura assertiva observada na referência.
- Vocabulário: termos de captura, mensagens e mídia cumprem função no cenário. Não há introdução de gíria, instruções de produção ou comentário explicativo de resposta no corpo público.
- Formato particular: não há inglês, proposições numeradas, consulta ou programa a exigir exemplo adicional; a enumeração de protocolos e mensagens é parte do contexto técnico, sem impor transformação de formato.
- Autoria: cenário de telefonia e alternativas não reproduzem o texto do exemplo sobre configuração de microsserviços. A revisão alterou o contexto público mantendo construção própria.
- Revisão: a abertura foi modificada como descrito na resposta ao achado, e a preservação das opções não gerou nova incompatibilidade editorial. Todos os critérios de estilo foram reavaliados na v02, independentemente da aprovação anterior.
- Suficiência e limites: referência verificável suficiente para comparação de construção; não se inferem frequência da FCC ou dificuldade calibrada. A aprovação não certifica a atribuição técnica das funções.

ACHADOS
Nenhum achado impeditivo em ESTILO_FCC na v02. A retirada da associação antecipada na abertura é observável no texto; a decisão formal sobre pistas pertence ao auditor desse perfil.

REFERÊNCIAS DE ESTILO
TRT da 4ª Região; Analista Judiciário — Área Apoio Especializado — Tecnologia da Informação; FCC, 2022; caderno A14, Tipo 001; questão 32; página 8. Origem efetivamente consultada: Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt, marcador da página 8. PDF correspondente: https://arquivos.qconcursos.com/prova/arquivo_prova/88707/fcc-2022-trt-4-regiao-rs-analista-judiciario-especialidade-tecnologia-da-informacao-prova.pdf. Características comparadas: contexto técnico, comando direto e cinco afirmações sobre comportamento. O exemplo não é fonte técnica da solução de VoIP e não estabelece uma regra universal de formato.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma no escopo ESTILO_FCC.

JUSTIFICATIVA DA DECISÃO
APROVADA em ESTILO_FCC após reavaliação completa da v02: a nova abertura mantém contexto e comando reconhecíveis, as opções respondem à mesma tarefa e a construção encontra respaldo no exemplo efetivamente relido. O parecer de v01 permanece restrito àquela versão; este é o retorno vigente de estilo para v02. Não há aprovação em nome dos demais perfis nem certificação técnica do gabarito.
'''
target=folder/'parecer-estilo-fcc.txt'
assert not target.exists()
target.write_text(text,encoding='utf-8')
returns=BASE/'retornos-estilo.json'
data=json.loads(returns.read_text(encoding='utf-8'))
assert len(data['questoes'])==50
archive=BASE/'retornos-estilo-antes-v02.json'
assert not archive.exists()
shutil.copy2(returns,archive)
old=next(q for q in data['questoes'] if q['id']==QID)
assert old['versao']=='v01' and old['resultado']=='APROVADA'
old.update({'versao':'v02','resultado':'APROVADA','parecer':rel(target),'sha256Textos':sha,'pendencias':'nenhuma no escopo ESTILO_FCC'})
returns.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('BAN-DS-10-0009 v02: APROVADA em ESTILO_FCC; outras 49 confirmações preservadas.')
