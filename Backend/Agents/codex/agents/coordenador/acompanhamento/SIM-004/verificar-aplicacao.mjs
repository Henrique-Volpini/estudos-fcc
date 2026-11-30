import assert from 'node:assert/strict';
import { readFile, writeFile, readdir } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createAppServer } from '../../../../../../Code/server.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '../../../../../../..');
const target = path.join(root, 'Backend/simulados/simulados pendentes/SIM-004');
const source = JSON.parse(await readFile(path.join(target, 'simulado.json'), 'utf8'));
assert.equal(source.questoes.length, 50);
const server = createAppServer({ dataRoot: path.join(root, 'Backend/simulados') });
await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
try {
  const address = `http://127.0.0.1:${server.address().port}`;
  const listingResponse = await fetch(`${address}/api/simulados`);
  assert.equal(listingResponse.status, 200);
  const listing = await listingResponse.json();
  const listed = listing.pendentes.find(item => item.id === 'SIM-004');
  assert.ok(listed, 'SIM-004 não apareceu em pendentes');
  const detailResponse = await fetch(`${address}/api/simulados/SIM-004`);
  assert.equal(detailResponse.status, 200);
  const detail = await detailResponse.json();
  assert.equal(detail.status, 'pendente');
  assert.equal(detail.resumo.total, 50);
  assert.equal(detail.resumo.respondidas, 0);
  assert.deepEqual(detail.simulado.questoes.map(q => q.numero), Array.from({ length: 50 }, (_, i) => i + 1));
  for (const question of detail.simulado.questoes) {
    for (const hidden of ['gabarito', 'justificativas', 'resolucao', 'fontes']) assert.ok(!(hidden in question));
    const original = source.questoes.find(q => q.id === question.id);
    assert.equal(question.enunciado, original.enunciado);
    assert.deepEqual(question.alternativas, original.alternativas);
  }
  const files = await readdir(target);
  assert.deepEqual(files.sort(), ['controle.txt', 'gabarito-comentado.txt', 'simulado.json', 'simulado.txt'].sort());
  const report = { simulado: 'SIM-004', apiListagem: 200, reconhecidoComoPendente: true, apiDetalhe: 200, questoes: 50, respondidas: 0, textosPublicosPreservados: true, gabaritoOcultoAntesDaResposta: true, arquivos: files };
  await writeFile(path.join(here, 'verificacao-aplicacao.json'), `${JSON.stringify(report, null, 2)}\n`, 'utf8');
  console.log('Aplicação reconhece SIM-004 pendente: 50 questões, 0 respostas e gabarito oculto.');
} finally {
  await new Promise((resolve, reject) => server.close(error => error ? reject(error) : resolve()));
}
