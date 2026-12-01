# Auditoria final do GitHub e apresentação acadêmica — 01/12/2026

## Estado confirmado antes das alterações

Os comandos solicitados foram executados antes de modificar arquivos: status, branch, remotos, fetch, branches, dez commits recentes e diff origin/main–HEAD. A pasta estava limpa, na branch **main**, com origin apontando exclusivamente para sophialannah/PO-Rufas.

A main local e origin/main apontam para **f77e634374a74bdff3c715a91d9ec3929db72dd4**. O [PR #11](https://github.com/sophialannah/PO-Rufas/pull/11) está **fechado e incorporado**, com esse merge commit; merged_at = 2026-11-28T04:38:11Z (28/11/2026, 01:38:11 em São Paulo). A branch fix/validacao-nutricional-rufas permanece em b4e7c9f.

O commit **b4e7c9f3ddd51a18cceca6902833827ae13390d2** é ancestral da main, portanto não foi necessário inferir incorporação por squash/rebase. Mais forte que a mensagem de commit: as duas árvores completas têm o mesmo identificador Git:

`0eaf256331877c12764b2c41f92507855193f496`

O diff de conteúdo b4e7c9f–origin/main é vazio. Isso comprova presença dos mesmos caminhos e blobs nos **1.627 arquivos rastreados**, não apenas a existência de um commit com título semelhante. Não havia alterações locais não publicadas no início.

[Verificação de árvores e componentes](../apresentacao/evidencias/auditoria_github_20261201/arvores_e_componentes.json) · [API do GitHub](../apresentacao/evidencias/auditoria_github_20261201/github.json).

## Componentes presentes na main remota

| Componente | Evidência principal na árvore remota |
|---|---|
| Simulador original e modificações locais | RUFAS/; avisos e estrutura preservados |
| Otimizador estático | RUFAS/biophysical/animal/ration/linear_diet.py e adaptadores/exemplo |
| Dinâmico e programação linear sequencial | RUFAS/biophysical/animal/ration/dynamic_linear_optimizer.py |
| Ciclo diário, alimentação e estoques | HerdManager, Pen e FeedManager |
| Anual de 365 dias, modos híbrido/exclusivo | experiments/annual.py e evidencias/correcao_dinamica |
| Exclusivo sem fallback | despacho nativo/configuração e diário: 1.002 HiGHS, zero SLSQP |
| Frontend Streamlit | frontend/app.py, annual.py, annual_history.py, usability.py |
| Multisseleção e quatro ingredientes | controles do app; cenário publicado de 1/44/167/231 |
| Histórico anual, comparação e português | annual_history.py, usability.py e annual.py |
| Documentação científica/matemática | docs/po_rufas/, os 14 capítulos, README e VALIDACAO |
| Manual e capturas reais | docs/po_rufas/12-manual.md e evidencias/frontend_final/telas |
| Evidências científicas e experimentais | evidencias/comparacao, correcao_dinamica e publicacao |
| 969 aprovações | evidencias/frontend_final/usability_full_suite.xml: 969 testes, zero falhas/erros |
| Licenças originais recuperadas | COPYING.txt e COPYING.LESSER.txt; manifesto da recuperação |
| Instalação e reprodução | pyproject.toml, constraints-po-rufas.txt, frontend/requirements.txt, testes e dados input/ |

Não foi encontrado componente da versão b4e7c9f ausente da main. Isso confirma o estado publicado, não certifica a autoria upstream exata: a revisão original candidata e suas limitações continuam documentadas. Os hashes das licenças correspondem ao manifesto após normalizar LF/CRLF; os hashes de bytes Git e dos arquivos Windows são registrados separadamente, sem alterar o conteúdo legal.

## Verificações remotas com falha

Não há merge pendente do PR #11 nem conflito de conteúdo entre a versão publicada e main. Há duas verificações concluídas com **falha**, que não devem ser descritas como aprovação de CI:

- [Build and Deploy Sphinx Docs](https://github.com/sophialannah/PO-Rufas/actions/runs/45500757509): falha na etapa **Deploy to GitHub Pages**; anotação informa git exit code 128. Há também aviso de depreciação de Node.js 20 nas actions. O aviso não foi tratado como causa comprovada do erro. Sem os logs completos do comando, não se atribui o erro a uma permissão específica.
- [SonarCloud](https://sonarcloud.io/dashboard?id=sophialannah_PO-Rufas&branch=main): confiabilidade do código novo classificada **C**, quando o gate exige **A**. O detalhe de cada ocorrência precisa de análise própria; não foi alterado código para contornar o gate.

Essas falhas são distintas dos 969 testes locais registrados em XML. Esta tarefa não corrigiu workflows nem problemas apontados pelo analisador. O conteúdo está no GitHub; o deploy de documentação não está confirmado como bem-sucedido.

## Links, equações e diagramas

A varredura dos links relativos em docs/po_rufas encontrou **zero destinos ausentes**, incluindo imagens do manual e gráficos científicos. [Registro](../apresentacao/evidencias/auditoria_github_20261201/links_documentacao.json).

O capítulo de modelagem usa LaTeX com delimitadores de matemática suportados pelo GitHub. O GitHub documenta suporte a [expressões matemáticas](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions) e [diagramas Mermaid](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams) em Markdown. Os gráficos atuais são arquivos PNG com destinos válidos; os capítulos auditados não dependem de blocos Mermaid. O fluxograma dos novos slides é feito de formas e setas nativas do PowerPoint.

Esta é uma conferência de destinos e sintaxe compatível; não se afirma validação visual de toda a documentação em todos os navegadores nem do site Sphinx cujo deploy falhou. PowerPoint e PDF foram efetivamente renderizados e inspecionados separadamente.

## Revisão acadêmica local

O [PowerPoint final](../apresentacao/apresentacao_po_rufas_final.pptx) e o [PDF](../apresentacao/apresentacao_po_rufas_final.pdf) têm quatro slides em 16:9:

1. Contexto, integrantes, RuFaS, problema e objetivo de custo mínimo.
2. Função objetivo, variáveis, parâmetros, restrições, LP/HiGHS e SLP versus SLSQP.
3. Fluxograma de integração, cenário individual de um dia e carregamento do ano arquivado.
4. Comparação anual e limitações, com 969 testes, 959 convergentes e 43 viáveis sem convergência.

A versão anterior do deck foi copiada para apresentacao/evidencias/historico_20261201 antes da substituição. O deck frontend_final anterior também foi preservado. Os materiais antigos são identificados como históricos no índice vigente.

Sophia fala **00:00–02:30** sobre contexto, modelagem e integração. Anderson fala/demonstra **02:30–05:00**: executa o cenário estático e carrega os resultados anuais, mostra gráficos/cartões e conclui. **05:00–10:00** é reservado à arguição. As falas completas e o guia de cliques foram reescritos; tempos são metas de ensaio, não uma gravação oral aferida. A precisão de cinco minutos exige ensaio com cronômetro e navegação preparada.

O Microsoft PowerPoint abriu os quatro slides e exportou o PDF. A checagem final não encontrou candidatos a texto excedente. As quatro páginas do PDF foram renderizadas e inspecionadas: equações legíveis, tabela, fluxograma, nomes e avisos sem cortes ou sobreposição relevante. [Verificação automática](../apresentacao/evidencias/verificacao_final_20261201.json).

A demonstração usa o frontend existente, o cenário de quatro ingredientes e os dados anuais arquivados. Nenhuma simulação anual foi refeita. [Capturas e manifesto](../apresentacao/evidencias/demonstracao_20261201/manifesto.json).

## Ciência e preservação

Os summaries e os 365 registros diários de cada estratégia foram relidos e recontados: custos 2.319,34875854/2.316,45106770 UM e leite 140.223,666523 kg em ambas as estratégias. A redução é 0,1249355%, com preços demonstrativos. A recontagem confirma 362/998 curral-dias adultos aprovados, 252 registros de bezerros não aprovados por estratégia e 959 convergentes no exclusivo. Os 43 restantes são viáveis sem convergência. [Dados reconferidos](../apresentacao/evidencias/auditoria_github_20261201/resultados_reconferidos.json). Aprovações adultas não representam todo o rebanho, e reprovações numéricas do SLSQP não provam déficits relevantes.

Não foram modificados solver, modelo matemático, cálculos nutricionais, frontend, dados experimentais ou evidências anteriores. Os 969 testes não foram executados outra vez nesta tarefa documental; o XML publicado foi conferido diretamente na árvore remota. A otimização estática de um dia foi executada no frontend com os quatro ingredientes: custo R$35,3416/dia, 15/15 restrições do LP e aprovação nativa nos critérios avaliados. As evidências novas são de auditoria, exportação e demonstração.

## Arquivos ainda não publicados e procedimento

Os novos slides, PDF, roteiros, prévias, gerador documental, capturas e este relatório estão somente no workspace. O [inventário desta revisão](../apresentacao/evidencias/revisao_final_20261201.json) lista os arquivos e hashes; não confundir estes materiais novos com os componentes b4e7c9f já publicados.

Nenhum staging, commit, push ou merge foi feito. Após revisão e autorização, o procedimento recomendado é:

1. Criar uma branch documental a partir desta main, preservando as alterações locais: `git switch -c docs/apresentacao-final-academica`.
2. Revisar o inventário e adicionar somente os arquivos documentais listados, sem output/, ambientes, caches ou histórico pessoal.
3. Conferir `git diff --cached --stat`, `git diff --cached --check` e os arquivos preparados.
4. Commit sugerido: `docs: audita publicacao e atualiza apresentacao academica final`.
5. Publicar essa branch e abrir **novo PR documental**, porque o #11 já foi incorporado. Revisar as verificações e aprovar a integração separadamente; sem force push ou merge automático.

Não é necessário incorporar novamente a branch fix/validacao-nutricional-rufas à main: seu conteúdo já está presente.
