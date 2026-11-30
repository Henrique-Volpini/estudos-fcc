import hashlib
import json
from pathlib import Path
import re
import sys

BASE=Path(__file__).resolve().parent.parent
ROOT=BASE.parents[6]
def read(p):return p.read_text(encoding='utf-8-sig').replace('\r\n','\n')
def field(text,label):
 m=re.search(r'^'+re.escape(label)+r':\s*(.*)$',text,re.M)
 return m.group(1).strip() if m else None
manifest=json.loads(read(BASE/'auditoria/v02/manifesto.json'))['questoes']
public={q['id']:q for p in (BASE/'auditoria/v02').glob('publico-*.json') for q in json.loads(read(p))}
records=[]
for row in manifest:
 c=read(ROOT/row['controle']);qt=read(ROOT/row['questao']);key=read(ROOT/row['gabarito'])
 resolution=key.split('RESOLUÇÃO\n',1)[1].split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[0].strip()
 comments=key.split('ANÁLISE INDIVIDUAL DAS ALTERNATIVAS',1)[1].split('FONTES TÉCNICAS CONSULTADAS',1)[0].strip()
 technical=key.split('FONTES TÉCNICAS CONSULTADAS',1)[1].split('REFERÊNCIAS REAIS DE ESTILO FCC',1)[0].strip()
 editorial=key.split('REFERÊNCIAS REAIS DE ESTILO FCC',1)[1].split('VERIFICAÇÕES REALIZADAS',1)[0].strip()
 matches=list(re.finditer(r'^([A-E])\)\s*',comments,re.M))
 cm={m[1]:comments[m.end():matches[i+1].start() if i+1<len(matches) else len(comments)].strip() for i,m in enumerate(matches)}
 questions=qt.split('ENUNCIADO\n',1)[1].strip()
 qm=list(re.finditer(r'^([A-E])\)\s*',questions,re.M))
 options={m[1]:questions[m.end():qm[i+1].start() if i+1<len(qm) else len(questions)].strip() for i,m in enumerate(qm)}
 selected=field(key,'Gabarito proposto')
 checks={
 'idControle':field(c,'ID')==row['id'],
 'idQuestao':field(qt,'ID')==row['id'],
 'idGabarito':field(key,'ID')==row['id'],
 'versaoControle':field(c,'Versão atual completa')==row['versao'],
 'versaoQuestao':field(qt,'Versão')==row['versao'],
 'versaoGabarito':field(key,'Versão')==row['versao'],
 'rotulosOpcoes':len(qm)==5 and ''.join(m[1] for m in qm)=='ABCDE',
 'rotulosComentarios':len(matches)==5 and ''.join(m[1] for m in matches)=='ABCDE',
 'gabaritoUnico':selected in list('ABCDE'),
 'resolucaoPresente':bool(resolution),
 'comentariosIndividuais':set(cm)==set('ABCDE') and all(cm.values()),
 'fontesTecnicasPresentes':bool(technical),
 'referenciasEstiloPresentes':bool(editorial),
 'verificacoesPresentes':'VERIFICAÇÕES REALIZADAS' in key,
 'pendenciasPresentes':'PENDÊNCIAS' in key and field(c,'Pendências') is not None,
 'publicoPreservado':questions[:qm[0].start()].strip()==public[row['id']]['enunciado'].strip() and options==public[row['id']]['alternativas'],
 'hashManifesto':hashlib.sha256((qt+'\0'+key).encode('utf-8')).hexdigest()==row['sha256Textos'],
 'semSubstituicaoUnicode':'\ufffd' not in c+qt+key,
 }
 required=['Matéria','Arquivo do elaborador','Tópico do conteúdo','Objetivo da questão','Tarefa de origem','Responsável pela elaboração','Dificuldade estimada','Estado','Versão em elaboração','Enunciado atual','Gabarito atual']
 checks['camposControle']=all(field(c,label) for label in required) and 'Histórico:' in c
 checks['caminhosAtuais']=all((ROOT/field(c,label)).exists() for label in ['Enunciado atual','Gabarito atual'])
 records.append({'id':row['id'],'numero':row['numero'],'versao':row['versao'],'checagensFormais':checks,'controle':{label:field(c,label) for label in ['Matéria','Responsável pela elaboração','Dificuldade estimada','Estado','Versão atual completa','Pendências']},'letraProposta':selected,'comandoDescritoNoGabarito':field(key,'O que o comando pede'),'resolucao':resolution,'comentarios':cm,'fontesTecnicas':technical,'referenciasEstilo':editorial})
target=BASE/'auditoria/v02/conferencia-formal-redacao.json'
if not target.exists():
 target.write_text(json.dumps({'simulado':'SIM-004','responsavel':'/root/s4_aud_redacao','perfil':'REDACAO_E_CONFORMIDADE','limite':'Conferência de presença, identificação e texto; sem validação técnica das soluções.','questoes':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
start=int(sys.argv[1]) if len(sys.argv)>1 else 1
end=int(sys.argv[2]) if len(sys.argv)>2 else 10
for r in records:
 if start<=r['numero']<=end:
  print(json.dumps({k:v for k,v in r.items() if k not in ['referenciasEstilo','checagensFormais','controle','fontesTecnicas']},ensure_ascii=False))
print(json.dumps({'total':len(records),'falhasFormais':[{r['id']:[name for name,okay in r['checagensFormais'].items() if not okay]} for r in records if not all(r['checagensFormais'].values())]},ensure_ascii=False))
