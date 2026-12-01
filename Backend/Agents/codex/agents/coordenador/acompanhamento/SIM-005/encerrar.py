from pathlib import Path
import importlib.util

BASE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('gestao',BASE/'gerenciar.py')
manager=importlib.util.module_from_spec(spec)
spec.loader.exec_module(manager)
plan=manager.load(BASE/'plano.json')
final=manager.load(BASE/'conferencia-final.json')
app=manager.load(BASE/'verificacao-aplicacao.json')
assert final['total']==50 and final['pareceresVigentes']==150
assert app['reconhecidoComoPendente'] and app['respondidas']==0 and app['gabaritoOcultoAntesDaResposta']
plan['verificacoes']={
 'estrutura':'APROVADA',
 'conferenciaFinal':manager.relative(BASE/'conferencia-final.json'),
 'aplicacao':manager.relative(BASE/'verificacao-aplicacao.json'),
 'preservacaoAnteriores':manager.relative(BASE/'conferencia-preservacao-anteriores.json'),
}
plan['historico'].append({'data':'2026-12-01','evento':'Entrega concluída: 50 questões (49 v01 e uma v02), 150 pareceres vigentes favoráveis, JSON validado na preparação e na pasta final. API confirmou SIM-005 pendente com 50 questões, zero respostas e gabarito oculto. Os 17 arquivos dos simulados anteriores permanecem intactos. Resolução do estudante não iniciada.'})
manager.update_summary(plan)
print('SIMULADO_PRONTO - NAO_RESOLVIDO. Acompanhamento encerrado com conferências registradas.')
