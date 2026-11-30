import hashlib
import json
from pathlib import Path

BASE=Path(__file__).resolve().parent
ROOT=BASE.parents[7]
manifest=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
first=json.loads((BASE/'v01/primeiras-observacoes-pistas.json').read_text(encoding='utf-8-sig'))
observations={q['id']:q for q in first['questoes']}
letters={q['id']:q for q in json.loads((BASE/'v01/letras-consultadas-pistas.json').read_text(encoding='utf-8-sig'))}
returns=[]

for item in manifest['questoes']:
    qid=item['id']
    observation=observations[qid]
    letter=letters[qid]['gabarito']
    bad=qid=='BAN-DS-11-0012'
    result='REVISAR' if bad else 'APROVADA'
    folder=Path(item['pasta'])
    target=folder/'parecer-pistas-de-resposta.txt'
    assert not target.exists(),target
    qt=Path(item['questao']).read_text(encoding='utf-8-sig').replace('\r\n','\n')
    kt=Path(item['gabarito']).read_text(encoding='utf-8-sig').replace('\r\n','\n')
    sha=hashlib.sha256((qt+'\0'+kt).encode('utf-8')).hexdigest()
    assert sha==item['sha256Textos']==letters[qid]['sha256Textos']
    source=BASE/'v01'/observation['fontePublica']
    lines=[
        'Simulado: SIM-003',
        f'Questão: {qid}',
        'Versão examinada: v01',
        'Responsável: /root/aud_pistas',
        'Perfil: PISTAS_DE_RESPOSTA',
        'Data: 2026-11-30',
        f'Resultado: {result}',
        'Parecer anterior substituído: nenhum',
        'Escopo: avaliação de conformidade em PISTAS_DE_RESPOSTA; sem certificação técnica do gabarito.',
        '',
        'ARQUIVOS CONSULTADOS',
        f"- {source.as_posix()}: texto público do ID, sem gabarito, na primeira leitura.",
        f"- {item['controle']}: conferência de ID e versão completa após a primeira leitura.",
        f"- {item['questao']}: correspondência do texto público e identificação v01.",
        f"- {item['gabarito']}: somente a letra do campo Gabarito proposto foi exposta ao auditor na segunda fase; resolução e comentários não foram usados para resolver a questão.",
        f'- {BASE.as_posix()}/v01/primeiras-observacoes-pistas.json: registro individual salvo antes da consulta às respostas.',
        f'- {BASE.as_posix()}/v01/letras-consultadas-pistas.json: letras consultadas posteriormente e conferência de integridade.',
        '',
        'PRIMEIRA LEITURA SEM GABARITO',
        observation['observacao'],
        '',
        'CRITÉRIOS EXAMINADOS',
        '- Explicação, comentário ou exemplo resolvido no texto público: atendido; não foi encontrado resultado antecipado ou comentário de correção.',
        '- Correspondência exclusiva de palavras, siglas ou construções: '+('não atendido no conjunto do comando e dos distratores; ver ACHADO 01.' if bad else 'atendido; a relação entre dados do cenário e conceitos das alternativas participa do objetivo avaliado, sem chave editorial exclusiva observada.'),
        '- Concordância e encaixe gramatical: atendido; as cinco alternativas podem responder ao comando sem depender de concordância exclusiva de uma opção.',
        '- Tratamento editorial singular, precisão ou detalhamento: '+('não atendido no conjunto; A recebe a única intervenção voltada a reduzir as exposições, enquanto os quatro distratores explicitam preservá-las. A conclusão não se baseia apenas em comprimento.' if bad else 'atendido; examinadas as diferenças de comprimento e explicação, sem vantagem concreta identificada somente pela forma. A observação individual acima registra as particularidades do item.'),
        '- Relação dos distratores com o comando e independência entre opções: '+('não atendido; os quatro distratores mantêm as exposições e deslocam a ação para objetivos de disponibilidade, validade de certificado, retenção ou paginação. Ver ACHADO 01.' if bad else 'atendido no escopo de pistas; as opções são alternativas independentes para o resultado ou conduta solicitados e não dependem de defeito de linguagem para serem descartadas.'),
        '- Marcas de correção, rótulos, comentários, formatação e metadados expostos: atendido; nenhum identificador público marca uma opção como resposta. Identificação de rastreamento e campos internos não foram tratados como enunciado.',
        '- Negação/EXCEÇÃO e composição das opções: não aplicável como comando negativo; o item não pede a INCORRETA nem uma EXCEÇÃO. Negativas presentes nas alternativas ou condições do cenário foram examinadas sem presumir defeito por sua presença.',
        '',
        'SEGUNDA FASE — COMPARAÇÃO COM O GABARITO PROPOSTO',
        f'Letra declarada pelo elaborador: {letter}.',
        ('A alternativa favorecida na observação anterior era A; coincide com a letra declarada. A constatação é textual e não certifica que A esteja tecnicamente correta.' if bad else 'Nenhuma alternativa havia sido identificada como favorecida pela forma na primeira fase. A consulta à letra não acrescentou evidência de pista textual. Não foi realizada nova solução técnica.'),
        '',
    ]
    if bad:
        lines.extend([
            'ACHADO 01',
            'Localização e trecho: comando “reduzir diretamente essas exposições”; B “mantendo os mesmos exemplos, credenciais e mensagens”; C “mantendo as configurações encontradas”; D “mantendo as mensagens detalhadas”; E “mantendo a conta administrativa e os exemplos”. A é a única opção com remover/tratar/limitar.',
            'Problema: os quatro distratores declaram conservar as exposições que o comando manda reduzir e deslocam a intervenção para outras finalidades. Só A recebe uma ação editorialmente apresentada como tratamento das exposições.',
            'Efeito: é possível favorecer A apenas por opor reduzir a manter, sem distinguir práticas de configuração de segurança ou aplicar o conteúdo da categoria A05:2021. Não se trata apenas de uma opção mais longa ou de repetição isolada de termo.',
            'Ajuste solicitado: revisar o conjunto de distratores para apresentar condutas pertinentes de configuração/hardening e comparáveis à candidata a resposta, retirando as declarações de manutenção das exposições que tornam a eliminação automática. O elaborador deve decidir o texto e conferir novamente todas as alternativas e justificativas em nova versão; este parecer não altera nem escolhe o gabarito.',
            'Evidência: a observação individual registrada antes do acesso à letra já apontava A por essa oposição textual; a consulta posterior mostrou A como resposta proposta.',
            '',
        ])
    else:
        lines.extend(['ACHADOS','Nenhum achado impeditivo no escopo avaliado.',''])
    pending='ACHADO 01: reformular os distratores de 11-0012 em nova versão e submeter novamente ao perfil.' if bad else 'nenhuma no perfil PISTAS_DE_RESPOSTA'
    lines.extend([
        'REFERÊNCIAS DE ESTILO',
        'Não aplicável: este perfil não realizou comparação com provas FCC; essa avaliação cabe ao auditor de ESTILO_FCC.',
        '',
        'PENDÊNCIAS E ESCLARECIMENTOS',
        pending,
        '',
        'JUSTIFICATIVA DA DECISÃO',
        ('REVISAR: o achado textual demonstrado oferece vantagem à alternativa A pelo conjunto de distratores, impedindo concluir a independência da resposta em relação a pistas de construção. A decisão vale somente para PISTAS_DE_RESPOSTA.' if bad else 'APROVADA em PISTAS_DE_RESPOSTA: realizada a primeira leitura individual, examinados os sete critérios do perfil e comparadas as observações com a letra proposta, sem defeito impeditivo de construção identificado. A observação individual registra a evidência específica do item. A decisão não aprova outros perfis nem certifica a correção técnica da resposta.'),
        '',
        f'SHA256 dos textos examinados: {sha}',
    ])
    target.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    returns.append({'id':qid,'versao':'v01','resultado':result,'parecer':target.as_posix(),'pendencias':pending,'sha256Textos':sha})

out={'simulado':'SIM-003','responsavel':'/root/aud_pistas','papel':'AUDITOR','perfil':'PISTAS_DE_RESPOSTA','questoes':returns}
(BASE/'retornos-pistas.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('PISTAS_DE_RESPOSTA: 50 pareceres salvos; 49 APROVADA, 1 REVISAR (BAN-DS-11-0012 v01).')
