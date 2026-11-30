import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ret=BASE/'retornos-pistas.json'
data=json.loads(ret.read_text(encoding='utf-8-sig'))
item=next(q for q in data['questoes'] if q['id']=='BAN-DS-05-0011')
original=Path(item['parecer'])
target=original.with_name('parecer-pistas-de-resposta-r02.txt')
assert original.exists() and not target.exists()
previous=BASE/'retornos-pistas-r01.json'
assert not previous.exists()
previous.write_text(ret.read_text(encoding='utf-8-sig'),encoding='utf-8')
lines=[
    'Simulado: SIM-003',
    'Questão: BAN-DS-05-0011',
    'Versão examinada: v01',
    'Responsável: /root/aud_pistas',
    'Perfil: PISTAS_DE_RESPOSTA',
    'Data: 2026-11-30',
    'Resultado: REVISAR',
    f'Parecer anterior substituído: {original.as_posix()}',
    'Escopo: avaliação de conformidade em PISTAS_DE_RESPOSTA; sem certificação técnica do gabarito.',
    '',
    'ARQUIVOS CONSULTADOS',
    f"- {original.parent.as_posix()}/questao.txt, v01: nova conferência do comando e das cinco alternativas.",
    f"- {original.parent.parent.as_posix()}/controle.txt: identificação e versão v01.",
    f"- {original.parent.as_posix()}/gabarito-comentado.txt: apenas letra do gabarito proposto, já consultada na segunda fase original.",
    f'- {original.as_posix()}: parecer preservado, agora substituído por este complemento.',
    f'- {BASE.as_posix()}/v01/primeiras-observacoes-pistas.json: observação inicial preservada.',
    '',
    'PRIMEIRA LEITURA SEM GABARITO',
    'A observação original, registrada antes da consulta à letra, não havia identificado vantagem textual. Ela permanece preservada no arquivo de primeiras observações e no parecer anterior. O achado deste complemento foi percebido após a segunda fase, em reexame independente provocado por mensagem do auditor /root/aud_redacao sobre o singular do comando. Não se apresenta essa observação posterior como leitura cega.',
    '',
    'CRITÉRIOS EXAMINADOS',
    '- Explicação, comentário ou exemplo resolvido: atendido; não há resultado antecipado.',
    '- Correspondência exclusiva de palavras ou siglas: atendido; nenhuma chave lexical independente identificada.',
    '- Concordância gramatical: não atendido; o comando singular é incluído restringe o encaixe das opções com múltiplos pares. Ver ACHADO 01.',
    '- Tratamento editorial singular: não atendido quanto ao encaixe de cardinalidade; B/E têm um par e A/C/D têm mais de um. Não se trata de tamanho ou precisão técnica.',
    '- Relação e eliminação dos distratores: não atendido no ponto gramatical; três opções podem ser descartadas pela forma do comando em vez de pelo conhecimento de submissão de formulários.',
    '- Marcas, rótulos, comentários ou metadados expostos: atendido; não há marca de correção.',
    '- Comando negativo/EXCEÇÃO: não aplicável; o comando é positivo.',
    '',
    'ACHADO 01',
    'Localização e trecho: final do enunciado, “é incluído”; A enumera conta=17 e perfil=interno; C enumera conta=17 e text=observacao; D enumera três pares. B e E apresentam apenas um par.',
    'Problema: o comando flexiona a inclusão no singular, mas três alternativas são sujeitos compostos que exigiriam flexão plural. Não há no texto uma expressão como o conjunto que torne todos os conteúdos singulares.',
    'Efeito: a leitura por concordância permite eliminar A, C e D e restringir a decisão a B/E sem saber quais controles HTML participam da submissão. A consulta da letra E, feita antes deste complemento, mostra que a resposta proposta está no subconjunto favorecido, sem certificar sua correção técnica.',
    'Ajuste solicitado: reformular o comando com uma construção que aceite igualmente um ou vários pares nome/valor. O elaborador deve preservar ou rever o restante conforme sua responsabilidade e entregar nova versão com resposta ao achado. O auditor não reescreve a questão nem escolhe seu gabarito.',
    'Evidência: oposição observável entre o singular da locução verbal e os três sujeitos compostos das alternativas. A dúvida foi comunicada pelo auditor de redação e confirmada por reexame do texto público.',
    '',
    'REFERÊNCIAS DE ESTILO',
    'Não aplicável ao perfil PISTAS_DE_RESPOSTA.',
    '',
    'PENDÊNCIAS E ESCLARECIMENTOS',
    'ACHADO 01: neutralizar a concordância do comando quanto à quantidade de pares e submeter nova versão à auditoria.',
    '',
    'JUSTIFICATIVA DA DECISÃO',
    'REVISAR: o achado complementar de concordância favorece um subconjunto de alternativas por construção textual. Este parecer substitui a aprovação anterior do mesmo perfil na v01. Não certifica conteúdo nem altera os resultados de outros perfis.',
    '',
    f"SHA256 dos textos examinados: {item['sha256Textos']}",
]
target.write_text('\n'.join(lines)+'\n',encoding='utf-8')
item.update({'resultado':'REVISAR','parecer':target.as_posix(),'pendencias':'ACHADO 01: reformular o comando com construção neutra quanto à quantidade de pares; a decisão deste r02 substitui o parecer anterior.'})
ret.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Decisão vigente: 48 APROVADA, 2 REVISAR; r02 de 05-0011 substitui o parecer original preservado.')
