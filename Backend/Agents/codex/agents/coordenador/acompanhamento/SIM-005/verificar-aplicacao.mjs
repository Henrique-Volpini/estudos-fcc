import assert from 'node:assert/strict';
import { promises as fs } from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const BASE=path.dirname(fileURLToPath(import.meta.url));
const ROOT=path.resolve(BASE, '../../../../../../..');
const directory=path.join(ROOT, 'Backend/simulados/simulados pendentes/SIM-005');
const filenames=['controle.txt', 'gabarito-comentado.txt', 'simulado.json', 'simulado.txt'];
const initial=new Map(await Promise.all(filenames.map(async name=>[name, await fs.readFile(path.join(directory,name))])));
const expected=JSON.parse(initial.get('simulado.json').toString('utf8'));
const { createAppServer }=await import(pathToFileURL(path.join(ROOT, 'Backend/Code/server.mjs')));
const server=createAppServer();
await new Promise((resolve,reject)=>{ server.once('error',reject); server.listen(0,'127.0.0.1',resolve); });
try {
 const base=`http://127.0.0.1:${server.address().port}`;
 const listing=await fetch(base+'/api/simulados');
 assert.equal(listing.status,200);
 const catalog=await listing.json();
 assert.equal(catalog.avisos.length,0);
 const entry=catalog.pendentes.find(item=>item.id==='SIM-005');
 assert.ok(entry);
 assert.equal(entry.totalQuestoes,50);
 assert.equal(entry.respondidas,0);
 const response=await fetch(base+'/api/simulados/SIM-005');
 assert.equal(response.status,200);
 const detail=await response.json();
 assert.equal(detail.status,'pendente');
 assert.equal(detail.simulado.questoes.length,50);
 assert.equal(detail.resumo.respondidas,0);
 assert.equal(detail.progresso.iniciadoEm,null);
 assert.deepEqual(detail.progresso.respostas,{});
 for (const question of detail.simulado.questoes) {
  const approved=expected.questoes.find(item=>item.id===question.id);
  for (const field of ['id','numero','materia','topico','versao','enunciado','alternativas']) assert.deepEqual(question[field],approved[field]);
  for (const field of ['gabarito','resolucao','justificativas','fontes']) assert.equal(Object.hasOwn(question,field),false);
 }
 assert.deepEqual((await fs.readdir(directory)).sort(),filenames);
 for (const [name,content] of initial) assert.deepEqual(await fs.readFile(path.join(directory,name)),content);
 const report={simulado:'SIM-005', apiListagem:listing.status, reconhecidoComoPendente:true, apiDetalhe:response.status, questoes:50, respondidas:0, textosPublicosPreservados:true, gabaritoOcultoAntesDaResposta:true, arquivos:filenames};
 await fs.writeFile(path.join(BASE,'verificacao-aplicacao.json'),JSON.stringify(report,null,2)+'\n','utf8');
 console.log('SIM-005 reconhecido na aplicação: 50 questões pendentes, 0 respostas, gabarito oculto e quatro arquivos preservados.');
} finally {
 await new Promise((resolve,reject)=>server.close(error=>error?reject(error):resolve()));
}
