"""Decisões de estilo reavaliadas pelo auditor nas 13 v02, sem transferência automática."""
import hashlib,json,re,runpy
from pathlib import Path
BASE=Path(__file__).resolve().parent
AUD=BASE.parent
n=runpy.run_path(str(AUD/'s4-estilo-render.py'))
ROOT=n['ROOT'];OWNER='/root/s4_aud_estilo'
load=n['load'];read=n['read'];save=n['save']
manifest=load(BASE/'manifesto.json')['questoes']
public={q['id']:q for q in load(BASE/'publico-revisadas.json')}
first={r['id']:r for r in load(BASE/'primeiras-observacoes-estilo.json')}
evaluations={
'BAN-DS-01-0013':([32],'Os dois modelos e o instante do evento continuam delimitados; as cinco opções descrevem os dois efeitos na mesma construção. A32 sustenta cenário de mecanismo e escolha entre comportamentos; a aplicação é coerente com essa construção na releitura atual.'),
'BAN-DS-01-0014':([43],'A interação completa descrita em texto segue acompanhada de cinco sequências homogêneas. A43 sustenta material técnico fornecido e representação candidata da interpretação; não há figura editorialmente ausente nem novo desvio de formato.'),
'BAN-DS-01-0015':([33],'ItensI–III e cinco trios preservam a correspondência ordenada. A33 fornece exemplo efetivamente relido de identificação respectiva com pares; a ampliação para três componentes permanece coerente e não impõe cardinalidade fixa.'),
'BAN-DS-01-0016':([33],'As duas descrições e os cinco pares de caracterização continuam claros e paralelos. A33 sustenta o comando de identificação na ordem, sem exigir igualdade de tema ou de número de palavras.'),
'BAN-DS-02-0010':([32],'Cenário institucional, orientação e cinco arranjos de gestão são apresentados em registro formal. A32 sustenta contextualização de uma necessidade técnica com cinco afirmações; a releitura mantém comando e alternativas relacionados ao mesmo objeto.'),
'BAN-DS-02-0011':([33],'Dois conjuntos de atividades e cinco pares de grupos têm associação expressa por respectivamente. A33 sustenta a estrutura de identificação ordenada; o vocabulário de ADM é estável e os elementos de cada alternativa são comparáveis.'),
'BAN-DS-03-0022':([43,57],'Programa Python delimitado e cinco saídas com três componentes continuam legíveis. A43 sustenta fragmento e representação da interpretação, ampliada pela57 para o comando curto de valor; essa comparação não atesta a semântica de Python.'),
'BAN-DS-03-0023':([43],'Programa Java completo e cinco saídas em número:booleano mantêm a construção de fragmento seguido de representação candidata, observada na43. O tamanho do código é funcional ao cenário e não constitui defeito por preferência editorial.'),
'BAN-DS-03-0024':([43],'Código C#, ambiente e condição normal de operação permanecem explicitados; as cinco sequências de saída mantêm o mesmo formato. A43 sustenta apresentação integral de material técnico e opções de interpretação.'),
'BAN-DS-03-0025':([43,57],'O literal com escape e os dois componentes da saída permanecem intactos e legíveis. A43 e a57 sustentam fragmento de entrada e resposta de valores, com cinco pares uniformes, sem recertificação do programa C.'),
'BAN-DS-03-0026':([43],'Função, chamada e valores iniciais do PHP estão em bloco completo; cinco triplas usam o mesmo separador. A43 sustenta material de linguagem e cinco representações de resultado, sem identidade temática imposta.'),
'BAN-DS-03-0027':([32],'Contexto BDD, pedido de formulação do Then e cinco sentenças completas permanecem comparáveis. A32 sustenta cenário técnico com escolha de proposta relacionada ao mecanismo; não se afirma que o exemplo real também seja Gherkin.'),
'BAN-DS-03-0028':([32],'A necessidade profissional e as cinco propostas de validação mantêm registro objetivo e estrutura verbal paralela. A32 sustenta cenário contextualizado e afirmações de comportamento, sem regra inventada de extensão ou dificuldade.'),
}
assert len(manifest)==len(public)==len(first)==len(evaluations)==13
assert {r['id'] for r in manifest}==set(evaluations)
source=ROOT/'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt'
assert source.is_file()
assert hashlib.sha256(source.read_bytes()).hexdigest()=='338c44e86dc5ab851c1601ebf6d53a1a0874924b900564f63e2f781bc5bb563d'
current=load(AUD/'retornos-estilo.json')
oldreturns={r['id']:r for r in current['questoes']}
assert len(oldreturns)==50 and all(r['versao']=='v01' for r in oldreturns.values())
assert (AUD/'historico/rodada-v01/retornos-estilo.json').is_file()
results=[];comparisons=[]
for row in manifest:
 qid=row['id'];folder=ROOT/row['pasta'];previous=folder.parent/'v01'
 q=public[qid];qt=read(folder/'questao.txt');kt=read(folder/'gabarito-comentado.txt');ct=read(ROOT/row['controle'])
 oldq=read(previous/'questao.txt');oldk=read(previous/'gabarito-comentado.txt')
 assert row['versao']==q['versao']=='v02'
 assert f'ID: {qid}' in qt and 'Versão: v02' in qt
 assert re.search(r'^Versão atual completa:\s*v02\s*$',ct,re.M)
 assert qt.split('ENUNCIADO',1)[1].strip()==q['enunciado']+'\n\n'+'\n'.join(f'{k}) {v}' for k,v in q['alternativas'].items())
 assert qt==oldq.replace('Versão: v01','Versão: v02',1)
 assert kt==oldk.replace('Versão: v01','Versão: v02',1).replace('ti-a 14-001.txt','ti-a14-001.txt')
 assert 'ti-a 14-001.txt' not in kt
 assert 'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt' in kt
 sha=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest();assert sha==row['sha256Textos']
 refs,comparison=evaluations[qid]
 reference_lines=[]
 for number in refs:
  ref=n['REFS'][('trt4',number)]
  reference_lines.append(f"- FCC, {ref['orgao']}, {ref['cargo']}, {ref['ano']}, caderno A14, Tipo001, questão {number}, página {ref['pagina']}: {ref['traco']} Texto efetivamente relido em {ref['arquivo']}; PDF {n['URLS']['trt4']}.")
 prevpath=(previous/'parecer-estilo-fcc.txt').relative_to(ROOT).as_posix()
 replypath=(folder/'resposta-a-revisao.txt').relative_to(ROOT).as_posix()
 reply=read(folder/'resposta-a-revisao.txt');assert qid in reply and 'M01' in reply and 'v02' in reply
 report=f'''Simulado: SIM-004
Questão: {qid}
Versão examinada: v02
Responsável: {OWNER}
Perfil: ESTILO_FCC
Data: 2026-11-30
Resultado: APROVADA
Parecer anterior substituído: nenhum nesta versão; parecer da v01 preservado em {prevpath}.
Escopo: conformidade editorial no perfil ESTILO_FCC; sem certificação técnica do gabarito.

ARQUIVOS CONSULTADOS
- {row['controle']} — identificação, versão atual e caminhos.
- {row['questao']} — texto público v02 integral, relido antes das referências.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/auditoria/v02/publico-revisadas.json — primeira releitura desta versão.
- {row['gabarito']} — referências de estilo e conferência da alteração de localizador após a primeira releitura.
- {prevpath} — critérios e decisão anteriores, como histórico e não como aprovação automática da nova versão.
- {replypath} — resposta ao pedidoM01 da coordenação.
- Backend/Agents/codex/agents/coordenador/acompanhamento/SIM-004/pedido-revisao-localizadores.txt.
- Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt — exemplos identificados abaixo, efetivamente relidos.
- Backend/Agents/conteudo/referencias-fcc/fontes.json — identidade e origem da cópia.
- Regras gerais de auditoria, modelo de parecer e perfil ESTILO_FCC em Backend/Agents/codex/agents/.

PRIMEIRA LEITURA SEM GABARITO
{first[qid]['observacao']}
Registro: auditoria/v02/primeiras-observacoes-estilo.json, entrada {qid}, antes dos novos comentários e referências. O auditor já conhecia v01; a ordem de trabalho foi observada para a nova versão sem afirmar eliminação desse conhecimento anterior.

CRITÉRIOS EXAMINADOS NA V02
- Ordem de leitura: atendida; releitura pública registrada antes das novas referências.
- Identidade, origem e acesso ao exemplo FCC: atendidos. O caminho corrigido é um arquivo regular e seu SHA256 confere com o identificado na resposta à revisão. A14, Tipo001, órgão, cargo e páginas foram conferidos no material.
- Comando, cenário e estrutura: atendidos. {comparison}
- Vocabulário: atendido; os termos e identificadores do cenário continuam uniformes na narrativa e nas alternativas, sem introdução editorial desconexa.
- Alternativas: atendidas; cinco opções comparáveis, com notação e classe de resposta coerentes com o comando conforme a releitura individual.
- Formato de código, sequências e enumerações quando aplicável: atendido; blocos e dados necessários continuam identificados e íntegros. Não se impõe formato único nem comprimento fixo.
- Coerência da aplicação e autoria: atendidas; referências sustentam os traços descritos, sem simples reprodução de seus dados, assuntos ou textos.
- Limites e competência específica: reconhecidos; nenhuma destas13 é de inglês. Não se infere frequência da banca, dificuldade estatística nem validade técnica do gabarito a partir da comparação editorial.
- RevisãoM01: respondida e conferida; localizador corrigido e utilizável. A comparação textual confirmou que os componentes públicos e os demais textos permaneceram intactos, o que não dispensou sua releitura e avaliação na nova versão.

ACHADOS
Nenhum achado impeditivo em ESTILO_FCC na v02.

REFERÊNCIAS DE ESTILO
{chr(10).join(reference_lines)}
Limites: cópia secundária de prova identificada no inventário; o hash confirma a cópia local, não um download direto da FCC. Os exemplos demonstram características editoriais, sem comprovar conteúdo técnico ou incidência.

RESPOSTA À REVISÃO
M01 foi atendido: removido o espaço indevido em ti-a 14-001.txt. O caminho atual Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt existe e foi usado na releitura dos exemplos. A observação de localização da v01 está resolvida; a decisão desta versão resulta da reavaliação integral do perfil.

PENDÊNCIAS E ESCLARECIMENTOS
Nenhuma pendência impeditiva no perfil ESTILO_FCC. A fundamentação técnica continua sob responsabilidade do elaborador.

JUSTIFICATIVA DA DECISÃO
APROVADA em ESTILO_FCC após reavaliar todos os critérios pertinentes da v02 e conferir as referências corretas. Não houve transferência automática do parecerv01 nem aprovação em nome de outros perfis; não se certifica o gabarito técnico.
'''
 target=folder/'parecer-estilo-fcc.txt';assert not target.exists();target.write_text(report,encoding='utf-8')
 result={'id':qid,'versao':'v02','resultado':'APROVADA','parecer':target.relative_to(ROOT).as_posix(),'pendencias':'nenhuma no perfil ESTILO_FCC','sha256Textos':sha}
 results.append(result);oldreturns[qid]=result
 comparisons.append({'id':qid,'versao':'v02','referencias':refs,'comparacao':comparison,'localizadorCorrigidoExiste':True,'textoPublicoPreservado':True,'resultado':'APROVADA'})
current['questoes']=[oldreturns[r['id']] for r in current['questoes']]
assert len(current['questoes'])==50
assert sum(r['versao']=='v02' for r in current['questoes'])==13
assert sum(r['versao']=='v01' for r in current['questoes'])==37
save(BASE/'referencias-estilo-verificadas.json',{'simulado':'SIM-004','responsavel':OWNER,'perfil':'ESTILO_FCC','comparacoes':comparisons,'fonteLocal':'Backend/Agents/conteudo/referencias-fcc/trt4-2022-ti-a14-001.txt','sha256FonteLocal':hashlib.sha256(source.read_bytes()).hexdigest()})
save(BASE/'retornos-estilo.json',{'simulado':'SIM-004','responsavel':OWNER,'perfil':'ESTILO_FCC','questoes':results})
save(AUD/'retornos-estilo.json',current)
print('13 v02 APROVADA em ESTILO_FCC; retorno consolidado com37v01+13v02,50IDs.')
