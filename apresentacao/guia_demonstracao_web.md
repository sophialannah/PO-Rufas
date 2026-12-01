# Demonstração reproduzível · 85 segundos

Anderson demonstra entre **02:30 e 03:55**, dentro dos seus 150 segundos. Prepare servidor e navegador antes da fala. Não reexecute os 365 dias.

## Preparação

Na raiz, execute `.venv/Scripts/python.exe -X utf8 -m streamlit run frontend/app.py --server.address 127.0.0.1 --browser.gatherUsageStats false`. Use o ambiente instalado conforme o [manual](../docs/po_rufas/12-manual.md). Escolha o animal 98605, parâmetros demonstrativos e período de um dia. Não altere metas para obter aprovação.

## 02:30–03:10 · Estático

1. Abra Ingredientes e clique **Carregar cenário demonstrativo validado (4 ingredientes)**: IDs 1, 44, 167 e 231.
2. Mostre multisseleção e preços demonstrativos. P/Ca são obrigatórios; NASEM avançado permanece desligado.
3. Abra Otimização e clique **Executar otimização**. Aguarde o processamento real.
4. Em Resultados, mostre dieta MN/MS, custo e parecer completo. Referência suplementada: aproximadamente R$35,3416/dia nas entradas publicadas. Não confundir com custo anual em UM nem inferir aprovação nutricional apenas do status ótimo do LP.

## 03:10–03:55 · Ano arquivado

1. Abra Simulação anual → **Resultados anuais já calculados**.
2. Selecione **Comparação controlada validada — NRC, 365 dias** e **Carregar resultados anuais das evidências**.
3. Mostre a origem arquivada e os cartões do exclusivo: RuFaS 2.319,34875854 UM; PO-RuFaS 2.316,45106770 UM; diferença 2,89769084 UM; redução 0,1249355%. O vencedor é calculado dinamicamente.
4. No exclusivo, marque **Carregar séries diárias e detalhes desta execução**, abra **Consultar séries diárias e dia específico** e mostre os gráficos. Aqueça essa leitura no ensaio.
5. Volte ao slide 4 às 03:55. Não clique em **Iniciar simulação dinâmica**.

## Alternativa se houver falha ou demora

Use as [capturas reais anteriores](../evidencias/frontend_final/telas/manifesto.json) e as [desta revisão](evidencias/demonstracao_20261201/manifesto.json). Identifique-as como capturas, sem simular execução ao vivo ou esconder avisos. O PDF final contém o resumo científico se o aplicativo não abrir.
