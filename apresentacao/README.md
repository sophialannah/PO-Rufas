# Apresentação acadêmica vigente · PO-RuFaS

**Sophia Lannah Beatriz Ferreira de Sousa e Anderson Alberto da Costa Silva — Pesquisa Operacional.**

Versão de 01/12/2026: quatro slides 16:9, **cinco minutos incluindo demonstração**, igualmente divididos em 2min30 por integrante, e **cinco minutos de arguição**.

## Material final

- [PowerPoint final](apresentacao_po_rufas_final.pptx) e [PDF final](apresentacao_po_rufas_final.pdf).
- [Roteiro completo](roteiro_completo.md), [Sophia](roteiro_sophia.md) e [Anderson](roteiro_anderson.md).
- [Demonstração web](guia_demonstracao_web.md), [checklist](checklist_apresentacao.md), [perguntas](perguntas_e_respostas.md) e [arguição](simulacao_arguicao.md).
- [Resultados e fontes](resultados_validados.md), [cartões](cartoes_consulta.md) e [auditoria do GitHub](../docs/auditoria_github_final.md).
- [Prévias do PowerPoint](previas_final_20261201/) e [páginas renderizadas do PDF](previas_pdf_20261201/).
- [Capturas reais alternativas](evidencias/demonstracao_20261201/manifesto.json).

## Estrutura

1. Contextualização: RuFaS, custo mínimo e substituição funcional no cenário NRC.
2. Pesquisa Operacional: objetivo, variáveis, parâmetros, restrições, LP/HiGHS e SLP versus SLSQP.
3. Integração: cenário individual estático, ciclo diário e demonstração de um dia + ano arquivado.
4. Resultados: comparação controlada, convergência, 969 testes e limites científicos.

Os tempos são metas de ensaio, não uma gravação cronometrada. Não executar 365 dias ao vivo. A demonstração executa somente o cenário estático e carrega evidências anuais reais. Manter o parecer completo; não tratar ótimo do LP como certificação nutricional.

## Números oficiais

365 dias; custos 2.319,34875854 e 2.316,45106770 UM; redução 0,1249355%; leite 140.223,666523 kg em ambas as estratégias. Exclusivo: 1.002 HiGHS, zero SLSQP/fallback, 959 convergentes e 43 viáveis sem convergência. Adultos: 362 curral-dias aprovados no SLSQP e 998 no HiGHS; reprovações numéricas não equivalem automaticamente a déficit relevante. Bezerros: 252 registros não aprovados em cada estratégia.

969 testes na suíte relevante; reprodução isolada anterior da base de 954 e 15 casos adicionais na revisão de usabilidade. Preços demonstrativos; não afirmar superioridade universal, ótimo global dinâmico ou aprovação de todo o rebanho.

## Reprodução dos materiais

O gerador desta revisão é `python -m apresentacao.gerar_apresentacao_academica`, com python-pptx e Matplotlib do ambiente. As equações são imagens de MathText embutidas, preservando legibilidade no PowerPoint e PDF. O PDF foi exportado pelo Microsoft PowerPoint e inspecionado após renderização. Em Windows com PowerPoint instalado, o script [exportar_apresentacao_final.ps1](exportar_apresentacao_final.ps1) exporta PDF/prévias e registra a checagem de altura dos textos. A renderização de inspeção do PDF usou ferramenta isolada em output/, sem alterar dependências do projeto.

O deck anterior com o mesmo nome foi preservado em [histórico](evidencias/historico_20261201/). Os arquivos `apresentacao_po_rufas_frontend_final.pptx`, `apresentacao_rufas_5min.pptx/.pdf` e os geradores anteriores são históricos; não os use para recriar a entrega vigente.

Esta revisão ainda é local. Nenhum commit, push ou merge foi feito; o procedimento sugerido consta na auditoria.
