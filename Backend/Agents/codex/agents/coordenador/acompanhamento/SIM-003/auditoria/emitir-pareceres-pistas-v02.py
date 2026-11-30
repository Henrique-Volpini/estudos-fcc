import hashlib
import json
from pathlib import Path
import re

BASE=Path(__file__).resolve().parent
manifest=json.loads((BASE/'v02/manifesto.json').read_text(encoding='utf-8-sig'))
first=json.loads((BASE/'v02/primeiras-observacoes-pistas.json').read_text(encoding='utf-8-sig'))
observations={q['id']:q['observacao'] for q in first['questoes']}
current=json.loads((BASE/'retornos-pistas.json').read_text(encoding='utf-8-sig'))
before={q['id']:dict(q) for q in current['questoes']}
rows=[]
letters=[]
review={
'BAN-DS-04-0018':'A resposta à revisão identifica a mudança do comentário B, solicitada no escopo de redação. O texto público da v02 foi reexaminado integralmente e continua sem marca que favoreça uma opção. A aprovação deste perfil decorre desta nova leitura e da comparação com a letra, sem transportar automaticamente o parecer v01 nem certificar a fundamentação alterada.',
'BAN-DS-05-0011':'ACHADO 01 do parecer-pistas-de-resposta-r02.txt v01 respondido e resolvido no texto público: o novo comando solicita o conteúdo completo da lista de pares, em vez de usar o predicado singular é incluído. Todas as opções, com um ou vários pares, respondem à mesma construção. O subconjunto B/E não fica mais favorecido pela concordância. Reexaminados os demais critérios, sem novo achado impeditivo.',
'BAN-DS-11-0012':'ACHADO 01 do parecer-pistas-de-resposta.txt v01 respondido e resolvido: o conjunto foi reescrito com propostas de configuração pertinentes e paralelas; os quatro distratores não declaram mais manter as exposições enquanto somente uma opção as reduz. As diferenças entre ações sobre exemplos, credenciais e detalhes de erro precisam ser avaliadas como conteúdo de segurança, sem oposição lexical automática reduzir/manter. Reexaminados todos os critérios, sem pista nova identificada.',
'BAN-DS-12-0006':'A resposta ao pedido de cobertura da coordenação registra o novo cenário de isolamento, tentativas, DLQ e investigação. A nova leitura pública confirma a mudança de construção e a ausência do antigo cenário de commit/ACK, sem emitir aprovação técnica ou formal de cobertura em nome da coordenação. As alternativas apresentam políticas de tratamento distintas, sem marca editorial de resposta, concordância exclusiva ou sigla presente apenas numa opção.'
}
for item in manifest['questoes']:
    qid=item['id']
    assert item['versao']=='v02'
    folder=Path(item['pasta'])
    target=folder/'parecer-pistas-de-resposta.txt'
    assert not target.exists()
    qt=Path(item['questao']).read_text(encoding='utf-8-sig').replace('\r\n','\n')
    kt=Path(item['gabarito']).read_text(encoding='utf-8-sig').replace('\r\n','\n')
    control=Path(item['controle']).read_text(encoding='utf-8-sig')
    assert re.search(r'^Versão atual completa:\s*v02\s*$',control,re.M)
    letter=re.search(r'^Gabarito proposto:\s*([A-E])\s*$',kt,re.M)[1]
    sha=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()
    assert sha==item['sha256Textos']
    oldname='parecer-pistas-de-resposta-r02.txt' if qid=='BAN-DS-05-0011' else 'parecer-pistas-de-resposta.txt'
    old=folder.parent/'v01'/oldname
    response=folder/'resposta-a-revisao.txt'
    assert old.exists() and response.exists()
    text=[
        'Simulado: SIM-003',f'Questão: {qid}','Versão examinada: v02','Responsável: /root/aud_pistas','Perfil: PISTAS_DE_RESPOSTA','Data: 2026-11-30','Resultado: APROVADA',
        f'Parecer anterior substituído: nenhum na v02; parecer da versão de origem preservado em {old.as_posix()}',
        'Escopo: avaliação de conformidade em PISTAS_DE_RESPOSTA; sem certificação técnica do gabarito.','',
        'ARQUIVOS CONSULTADOS',
        f'- {BASE.as_posix()}/v02/publico-revisadas.json: primeira leitura apenas dos enunciados e alternativas, antes dos novos gabaritos.',
        f'- {BASE.as_posix()}/v02/primeiras-observacoes-pistas.json: registro individual desta primeira fase.',
        f"- {item['controle']}: ID e versão atual completa v02.",
        f"- {item['questao']}: texto público e identificação da versão examinada.",
        f"- {item['gabarito']}: somente letra do gabarito proposto consultada na segunda fase; não houve solução técnica pelo auditor.",
        f'- {old.as_posix()}: parecer vigente da origem, lido depois da primeira fase v02.',
        f'- {response.as_posix()}: resposta aos apontamentos, lida depois da primeira fase v02.','',
        'PRIMEIRA LEITURA SEM GABARITO',observations[qid],'',
        'CRITÉRIOS EXAMINADOS',
        '- Explicação, comentário ou exemplo resolvido no texto público: atendido; não foi encontrado resultado antecipado, resolução ou comentário corretivo.',
        '- Correspondência exclusiva de palavras, siglas ou construções: atendido; termos do cenário têm função na avaliação e não indicam uma opção só por coincidência literal.',
        '- Concordância gramatical e encaixe no comando: atendido; todas as alternativas podem responder à mesma construção. No formulário, o novo comando não favorece cardinalidade singular.',
        '- Tratamento editorial singular, precisão ou detalhamento: atendido; opções comparáveis quanto à estrutura. Diferenças de extensão ou campos decorrem do conteúdo e não fornecem vantagem concreta isolada.',
        '- Distratores relacionados ao comando e independência entre opções: atendido no escopo; não foram encontradas alternativas descartáveis por defeito de linguagem, dependência reveladora ou objetivo editorialmente desconexo.',
        '- Marcas de correção, rótulos, comentários, formatação, nomes de variáveis e metadados expostos: atendido; nenhuma opção recebe marca de resposta. Campos internos não foram confundidos com texto do estudante.',
        '- Comandos negativos/EXCEÇÃO: não aplicável; o comando é positivo. Eventuais negações ou restrições do cenário foram lidas como condições do problema, sem vantagem gramatical exclusiva.','',
        'SEGUNDA FASE — COMPARAÇÃO COM O GABARITO PROPOSTO',
        f'Letra declarada pelo elaborador na v02: {letter}. Nenhuma alternativa fora identificada como favorecida pela forma nesta primeira fase v02. A consulta da letra e o reexame não acrescentaram evidência de pista. Não foi certificada a correção técnica da letra.','',
        'REAVALIAÇÃO DOS APONTAMENTOS E DA NOVA VERSÃO',review[qid],'',
        'ACHADOS','Nenhum achado impeditivo em PISTAS_DE_RESPOSTA na v02.','',
        'REFERÊNCIAS DE ESTILO','Não aplicável: a comparação com exemplos FCC pertence ao auditor de ESTILO_FCC.','',
        'PENDÊNCIAS E ESCLARECIMENTOS','nenhuma no perfil PISTAS_DE_RESPOSTA para v02.','',
        'JUSTIFICATIVA DA DECISÃO','APROVADA em PISTAS_DE_RESPOSTA: nova primeira leitura registrada antes do gabarito v02, todos os critérios reexaminados e observações comparadas com a letra proposta. Os apontamentos pertinentes ao perfil foram respondidos e não persistem como defeitos no texto examinado. A decisão não certifica conteúdo nem aprova outros perfis.','',
        f'SHA256 dos textos examinados: {sha}',
    ]
    target.write_text('\n'.join(text)+'\n',encoding='utf-8')
    row={'id':qid,'versao':'v02','resultado':'APROVADA','parecer':target.as_posix(),'pendencias':'nenhuma','sha256Textos':sha}
    rows.append(row)
    letters.append({'id':qid,'versao':'v02','gabarito':letter,'sha256Textos':sha})
    existing=next(q for q in current['questoes'] if q['id']==qid)
    existing.clear();existing.update(row)
for q in current['questoes']:
    if q['id'] not in observations:
        assert q==before[q['id']]
assert len(current['questoes'])==50 and sum(q['versao']=='v02' for q in current['questoes'])==4
(BASE/'v02/letras-consultadas-pistas.json').write_text(json.dumps(letters,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'v02/retornos-pistas.json').write_text(json.dumps({'simulado':'SIM-003','responsavel':'/root/aud_pistas','papel':'AUDITOR','perfil':'PISTAS_DE_RESPOSTA','questoes':rows},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(BASE/'retornos-pistas.json').write_text(json.dumps(current,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Reauditoria PISTAS_DE_RESPOSTA: quatro v02 APROVADA; retorno global com 46 v01 preservadas e 4 v02, todas APROVADA.')
