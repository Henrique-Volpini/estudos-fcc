from pathlib import Path
import json
BASE=Path(__file__).resolve().parent
OBS={
'BAN-DS-01-0017':'Cenário de Sprint com proposta de interpretação do guia, seguido de comando afirmativo. Cinco afirmações sobre a atividade e responsabilidades, sem termos internos de produção.',
'BAN-DS-01-0018':'Três casos de uso com condições de inclusão/extensão em texto; comando especifica sentido origem-destino. As cinco opções são pares de relações na mesma notação.',
'BAN-DS-01-0019':'Requisito mensurável e distribuição numérica de ensaio; comando pede avaliação de atendimento. Opções combinam conclusão e razão, com mesmos limites de referência.',
'BAN-DS-01-0020':'Duas práticas descritas em sequência e pergunta de denominação respectivamente. Pares de termos em cinco opções curtas, sem necessidade de longa narrativa adicional.',
'BAN-DS-02-0013':'Mudança de contexto de governança e proposta gerencial a avaliar; comando pede orientação sobre desenho. Opções de ação em infinitivo mantêm o mesmo objeto institucional.',
'BAN-DS-02-0014':'Dois documentos e papéis de cliente/provedor delimitados; comando pede classificação em ordem. Cinco respostas em pares com justificativas, todas vinculadas aos documentos.',
'BAN-DS-02-0015':'Melhoria contínua com meta, piloto e comparação de medição. Comando de etapa PDCA; opções apresentam nome da etapa e explicação correspondente.',
'BAN-DS-03-0029':'Programa Python integral com sequência de mudanças; comando de saída. Alternativas homogêneas preservam sintaxe das listas e dos resultados impressos.',
'BAN-DS-03-0030':'Programa Java com classe e ponto de entrada, seguido de comando de texto exibido. Cinco strings de formato comparável, compatível com questão de leitura de código.',
'BAN-DS-03-0031':'Programa C# com imports e ponto de entrada; comando de três linhas, com convenção de separador explicitada. Alternativas homogêneas apresentam triplas de linhas.',
'BAN-DS-03-0032':'Programa C com includes e premissas delimitadoras das operações; comando de saída numérica. Cinco triplos homogêneos, sem exigir representação gráfica de ponteiros.',
'BAN-DS-03-0033':'Programa PHP curto com comparações e impressão; comando de texto exibido. Cinco strings binárias de igual formato; não são rótulos de correção editorial.',
'BAN-DS-03-0034':'Contrato de interface descrito e comando de identificar implementação que viola o contrato. Cinco comportamentos em frases paralelas. A forma é afirmativa de seleção de violação, sem comando genérico de INCORRETA.',
'BAN-DS-03-0035':'Cenário GitFlow com ramos e condição sobre release; comando de fluxo hotfix. Opções paralelas de origem e reintegração, permitindo comparar o mesmo procedimento.',
'BAN-DS-16-0009':'Texto técnico curto em inglês, explicitamente autoral, seguido de pergunta em português sobre finalidade expressa. Cinco interpretações em português; depende da compreensão do trecho, exigindo referência FCC da competência.',
'BAN-DS-16-0010':'Texto técnico em inglês com graus de orientação e comando em português de informação expressa. Cinco interpretações comparáveis de três ações; não há pergunta de conhecimento técnico externo.',
}
m=json.loads((BASE/'v01/manifesto.json').read_text(encoding='utf-8-sig'))
records={q['id']:q for q in m['questoes']}
target=BASE/'primeira-estilo-v01-lote-a.json'
assert not target.exists()
target.write_text(json.dumps({'simulado':'SIM-005','responsavel':'/root/s5_aud_estilo','perfil':'ESTILO_FCC','fase':'primeira leitura dos textos públicos, antes das referências e comentários do elaborador A','data':'2026-12-01','questoes':[{'id':qid,'versao':records[qid]['versao'],'observacao':obs} for qid,obs in OBS.items()]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('16 observações independentes do lote A registradas; total 50 primeiras leituras.')
