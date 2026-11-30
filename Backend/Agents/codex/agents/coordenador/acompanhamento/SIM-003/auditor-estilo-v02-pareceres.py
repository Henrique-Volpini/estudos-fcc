import hashlib
import json
import re
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[6]
COMP={
'BAN-DS-04-0018':'TRT4/2022, questão 32, página 8, introduz um objetivo funcional e compara cinco proposições sobre uma organização técnica. A v02 relacional mantém dependências explícitas, comando de decomposição e cinco esquemas alternativos; a mudança no comentário não altera essa construção pública, que foi examinada novamente. A notação de relação é coerente com o objetivo e não reproduz texto ou dados da referência.',
'BAN-DS-05-0011':'TRT4/2022, questão 43, página 10, apresenta um fragmento de marcação e pede uma representação entre cinco. O formulário e as cinco listas nome/valor da v02 conservam essa relação entre fragmento e representação. O novo comando autônomo solicita o conteúdo completo da lista e se relaciona igualmente com respostas de uma ou mais entradas; a avaliação de estilo não depende de certificar quais controles são submetidos.',
'BAN-DS-11-0012':'TRT4/2022, questão 32, página 8, combina contexto técnico com cinco descrições concorrentes do mecanismo. A v02 usa esse formato para conjuntos de três providências de configuração, agora comparáveis em escopo, extensão e vocabulário. O cenário, a credencial necessária e o público das mensagens de erro dão função ao comando; não se reproduz a configuração Spring Cloud do exemplo.',
'BAN-DS-12-0006':'TRT4/2022, questão 32, página 8, respalda o percurso de objetivo funcional, mecanismo delimitado e cinco alternativas técnicas. A nova v02 usa falhas persistentes de interpretação de esquema e compara políticas de tentativa, isolamento e investigação. As cinco opções são sequências de providências relacionadas ao mesmo cenário, e a condição de ausência de dependência de ordem delimita sua leitura. O novo formato não necessita do cenário anterior de repetição de cobrança para ser compreendido.',
}
REV={
'BAN-DS-04-0018':'A resposta identifica o apontamento de redação sobre a designação do atributo no comentário B. O texto público foi relido integralmente e a nova referência foi novamente cotejada; não se certifica a correção técnica da explicação nem se emite decisão pelo perfil de redação.',
'BAN-DS-05-0011':'A resposta cita o parecer de redação e a complementação vigente de pistas, ambos sobre a ligação gramatical singular. A nova formulação de pedido completo foi examinada com todas as alternativas; o resultado deste parecer é nova decisão de estilo, sem aprovar os demais perfis.',
'BAN-DS-11-0012':'A resposta identifica a oposição lexical apontada em pistas e descreve a reescrita do enunciado e de A a E. O novo conjunto foi relido integralmente como proposta editorial; não se valida tecnicamente nenhuma das práticas de hardening.',
'BAN-DS-12-0006':'A resposta identifica o pedido de cobertura da coordenação e a substituição do cenário, das alternativas e dos comentários. Foi feita análise integral do novo item sobre DLQ, sem tratar a aprovação de v01 como evidência suficiente. O objetivo público mudou de efeito duplicado para política de falha persistente; a decisão final sobre cobertura do simulado cabe à coordenação.',
}

def read(p):return p.read_text(encoding='utf-8-sig').replace('\r\n','\n')
def load(p):return json.loads(read(p))
def save(p,d):p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

if __name__=='__main__':
    initial=load(BASE/'auditoria/v02/primeiras-observacoes-estilo.json')
    obs={q['id']:q['observacao'] for q in initial['questoes']}
    manifest=load(BASE/'auditoria/v02/manifesto.json')
    current=load(BASE/'auditoria/retornos-estilo.json')
    assert current['responsavel']=='/root/aud_estilo' and len(current['questoes'])==50
    records={q['id']:q for q in current['questoes']}
    sources=load(ROOT/'Backend/Agents/conteudo/referencias-fcc/fontes.json')
    source=next(s for s in sources['fontes'] if s['id']=='trt4-2022-ti-a14-001')
    referencefile='Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
    referencebody=read(ROOT/referencefile)
    verified=[]
    for row in manifest['questoes']:
        qid=row['id'];folder=ROOT/row['pasta'];prior=folder.parent/'v01/parecer-estilo-fcc.txt'
        assert qid in COMP and row['versao']=='v02'
        sha=hashlib.sha256((read(ROOT/row['questao'])+'\0'+read(ROOT/row['gabarito'])).encode('utf-8')).hexdigest()
        assert sha==row['sha256Textos']
        ct=read(ROOT/row['controle'])
        assert qid in ct and re.search(r'^Versão atual completa:\s*v02\s*$',ct,re.M)
        assert prior.is_file() and 'APROVADA' in read(prior)
        assert (folder/'resposta-a-revisao.txt').is_file()
        refnum=43 if qid=='BAN-DS-05-0011' else 32
        page=10 if refnum==43 else 8
        assert re.search(r'(?m)^'+str(refnum)+r'\.\s*$',referencebody)
        filename=folder/'parecer-estilo-fcc.txt'
        assert not filename.exists(), 'Não sobrescrever parecer da mesma versão'
        trait='fragmento de marcação seguido de seleção de representação entre cinco opções' if refnum==43 else 'introdução de objetivo funcional e mecanismo técnico seguida de cinco proposições concorrentes'
        content=f'''Simulado: SIM-003
Questão: {qid}
Versão examinada: v02
Responsável: /root/aud_estilo
Perfil: ESTILO_FCC
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum nesta versão; o parecer v01 permanece como histórico da versão anterior.
Escopo: avaliação de conformidade em ESTILO_FCC; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {row['controle']}
- {row['questao']} — v02, primeira leitura pública integral.
- {row['gabarito']} — v02, seção de referências de estilo, após a primeira leitura.
- {(folder/'resposta-a-revisao.txt').relative_to(ROOT).as_posix()}
- {prior.relative_to(ROOT).as_posix()}
- Pareceres v01 de pistas e redação referidos na resposta à revisão, incluindo complementação r02 de pistas em 05-0011 quando pertinente.
- {referencefile}, questão {refnum}, página {page}.
- Backend/Agents/conteudo/referencias-fcc/fontes.json
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-003/auditoria/v02/primeiras-observacoes-estilo.json

PRIMEIRA LEITURA SEM GABARITO
{obs[qid]}
O registro individual dessa fase foi salvo antes do acesso às novas referências, aos comentários e à resposta do elaborador. Não houve resolução técnica.

CRITÉRIOS EXAMINADOS
- Independência e ordem de leitura: atendidas, conforme registro prévio da primeira fase da v02.
- Identidade e origem do exemplo: atendidas dentro do limite de cópia secundária identificada; o exemplo da questão {refnum} foi efetivamente relido, sem usar apenas a lista de referências do autor.
- Comando e apresentação do cenário: atendidos; {COMP[qid]}
- Vocabulário, estrutura e organização das alternativas: atendidos; {obs[qid]}
- Formatos particulares: {'o HTML fornecido e a representação dos pares nome/valor mantêm legibilidade de fragmento técnico e alternativas de resultado.' if refnum==43 else 'as notações de relação, os conjuntos de medidas ou as sequências de política são apresentados de forma uniforme entre as cinco opções, segundo o objeto deste item.'}
- Aplicação autoral e coerência do objetivo: atendidas no escopo editorial; não se identificou simples reprodução do texto ou dos dados do exemplo. Não se impuseram extensão fixa, dificuldade maior, quota de formatos ou regra universal da FCC.
- Revisão e análise integral: {REV[qid]}

ACHADOS
Nenhum achado impeditivo em ESTILO_FCC na v02 examinada.

REFERÊNCIAS DE ESTILO
- Órgão, cargo e ano: Tribunal Regional do Trabalho da 4ª Região; Analista Judiciário — Área Apoio Especializado — Especialidade Tecnologia da Informação; 2022.
- Caderno, questão e página: A14, Tipo 001; questão {refnum}; página {page}.
- Origem verificável: {referencefile}; PDF correspondente em {source['url']}; origem secundária identificada em fontes.json.
- Traço observado: {trait}.
- Comparação individual: {COMP[qid]}
- Limites: comparação editorial localizada; a amostra não mede incidência atual ou dificuldade, não certifica conteúdo e não transforma um formato em regra universal. O PDF é cópia secundária, não apresentado como download oficial da FCC.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma impeditiva neste perfil. Os demais perfis devem concluir suas próprias avaliações da v02.

JUSTIFICATIVA DA DECISÃO
APROVADA em ESTILO_FCC após nova leitura integral do texto público e comparação efetiva com o exemplo identificado. A construção da v02 é coerente com os traços editoriais examinados e não apresentou defeito impeditivo neste escopo. A decisão é independente da aprovação histórica de v01 e não certifica tecnicamente a resposta.

SHA256 dos textos examinados: {sha}
'''
        filename.write_text(content,encoding='utf-8')
        records[qid]={'id':qid,'versao':'v02','resultado':'APROVADA','parecer':filename.relative_to(ROOT).as_posix(),'pendencias':'nenhuma no escopo ESTILO_FCC','sha256Textos':sha}
        verified.append({'id':qid,'versao':'v02','resultado':'APROVADA','referencia':f'TRT4/2022, A14, Tipo 001, questão {refnum}, página {page}','comparacao':COMP[qid]})
    current['questoes']=[records[q['id']] for q in current['questoes']]
    assert sum(q['versao']=='v02' for q in current['questoes'])==4
    save(BASE/'auditoria/retornos-estilo.json',current)
    save(BASE/'auditoria/v02/referencias-estilo-verificadas.json',{'responsavel':'/root/aud_estilo','questoes':verified})
    print('ESTILO_FCC: quatro v02 APROVADA; retorno50 atualizado, com46 v01 preservadas.')
