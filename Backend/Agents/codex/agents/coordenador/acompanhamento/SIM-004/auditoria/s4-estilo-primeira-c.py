import json
from pathlib import Path
import shutil
BASE=Path(__file__).resolve().parent
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
public=[q for q in load(BASE/'parcial-bc/publico.json') if int(q['id'].split('-')[2])>=7]
obs={
'BAN-DS-07-0010':'Cenário de pipeline com artefatos nomeados e política explícita; comando pede ação de publicação. As cinco opções são procedimentos de promoção ou identificação, com linguagem técnica comparável.',
'BAN-DS-07-0011':'Grafo de dependências de jobs descrito verbalmente, condição de alteração limitada e cinco valores de needs. Apresentação de configuração técnica com comando direto; não há fragmento truncado na primeira leitura.',
'BAN-DS-07-0012':'Recursos do nó e do Pod explicitados com unidades, excluídas outras condições de agendamento. Cinco decisões com justificativas, todas referidas ao mesmo cenário; extensão das premissas tem função delimitadora.',
'BAN-DS-08-0007':'Duas linhas Bash numeradas I/II, estado inicial e escrita do programa definidos. Cinco alternativas com destinos de saída comparáveis; identificadores em código estão separados da narrativa.',
'BAN-DS-08-0008':'Tabela curta de tradução, tamanho de página e unidade de endereço definidos; pedido de um valor decimal com cinco alternativas numéricas. Construção objetiva de dados e comando.',
'BAN-DS-09-0010':'Datagrama, MTU e política de fragmentação descritos antes de comando de quatro componentes. Cinco alternativas na mesma ordem dos campos, com unidade de comprimento contextualizada.',
'BAN-DS-09-0011':'Situação de rede sem fio e mecanismo nomeado, com pedido de descrição de distribuição. Cinco afirmações longas mas paralelas por modo de atribuição/alternância, sem formato editorial singular.',
'BAN-DS-09-0012':'Pilha de labels e tabela fornecidas; comando solicita configuração resultante e interface. Alternativas preservam notação da pilha e estrutura de par, evitando alternância de convenção de representação.',
'BAN-DS-10-0007':'Ensaio de laboratório com números e precisão definidos; pergunta por taxa e percentual, com cinco pares comparáveis. O recorte explicita que se trata de metodologia inspirada na RFC.',
'BAN-DS-10-0008':'Requisitos de proteção do gerenciamento são descritos e seguidos por escolha de configuração. Cinco propostas com nível e condições de uso, no mesmo registro técnico; não se julga a segurança nesta fase editorial.',
'BAN-DS-11-0013':'Cenário de importação de imagens e políticas de destino delimitados, pedindo conjunto de controles. As alternativas propõem políticas concretas em vez de slogans; construção comparável de ações.',
'BAN-DS-11-0014':'Fluxo OAuth/PKCE com estado do servidor e conhecimento do atacante identificados; comando pede procedimento de verificação. Cinco operações com campos/protocolo mantêm paralelismo.',
'BAN-DS-11-0015':'Projeto de mecanismo híbrido e objetivo de confidencialidade explicitados; comando solicita sequência compatível. Cinco descrições seguem a mesma estrutura de cifragem/proteção de chave.',
'BAN-DS-11-0016':'Cenário de investigação, recursos e permissão de isolamento descritos. Comando solicita associação de duas atividades com recursos, e todas as alternativas fazem essa associação em uma frase.',
'BAN-DS-12-0007':'Objetivos e horários apresentados em cenário fechado, pedindo comparação entre medidas e objetivos. Cinco alternativas apresentam duas durações e uma conclusão; não há alteração do formato entre opções.',
'BAN-DS-12-0008':'Três descrições numeradas de interfaces e pedido de correspondência na ordem. Cinco trios de termos técnicos, formato de associação diretamente compreensível.',
'BAN-DS-13-0004':'Configuração de Deployment e instante de rollout delimitados, comando pede comportamento do controlador. Cinco ações propostas em registro paralelo; as exclusões têm função de circunscrever o cenário.',
'BAN-DS-14-0004':'Regra de exercício de fronteiras é expressamente fornecida, seguida de pedido de conjunto mínimo. Alternativas são conjuntos do mesmo tamanho; a simplicidade por regra declarada não constitui defeito editorial isolado.',
'BAN-DS-15-0004':'Quatro achados independentes enumerados I–IV, comando de associação e cinco sequências de dimensões. Estrutura típica de correspondência ordenada, com componentes de resposta comparáveis.',
}
assert set(obs)=={q['id'] for q in public} and len(public)==19
target=BASE/'v01/primeiras-observacoes-estilo.json'
old=load(target);assert len(old)==15
backup=BASE/'v01/primeiras-observacoes-estilo-lote-b.json';assert not backup.exists();shutil.copy2(target,backup)
rows=old+[{'id':q['id'],'numero':q['numero'],'versao':q['versao'],'responsavel':'/root/s4_aud_estilo','fase':'PRIMEIRA_LEITURA_SEM_GABARITO','observacao':obs[q['id']]} for q in public]
target.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('19 primeiras leituras C adicionadas antes de suas referencias; 15 registros B preservados.')
