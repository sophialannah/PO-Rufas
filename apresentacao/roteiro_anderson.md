# Roteiro individual — Anderson · 02:30–05:00

Meta de ensaio: **150 segundos**, incluindo navegação. Reserve cerca de 45–50 segundos para cliques, leitura e carregamento. Deixe servidor e telas preparados.

## 02:30–03:10 · Slide 3 e frontend · Cenário estático

Aqui selecionamos o animal e carregamos os quatro ingredientes validados, incluindo o fosfato bicálcico. Os preços são demonstrativos.

Vou executar a otimização de um dia. A tela apresenta a dieta, o custo e a avaliação nutricional. Os mínimos de fósforo e cálcio são obrigatórios. O diagnóstico NASEM é complementar e não altera a otimização NRC.

[Carregar cenário, executar e abrir Resultados. Aguardar o processamento real. Mostrar o parecer completo, mesmo se houver aviso.]

## 03:10–03:55 · Frontend · Ano já calculado

Agora abro Simulação anual e carrego as evidências de 365 dias. A tela identifica que são resultados arquivados, sem executar outro ano.

Os cartões comparam os custos e calculam qual estratégia foi mais econômica. Neste cenário, o PO-RuFaS exclusivo teve menor custo. Aqui vemos a diferença percentual e os gráficos diários.

[Carregar o conjunto controlado, mostrar cartões; habilitar detalhes do exclusivo e abrir as séries. Não clicar em iniciar simulação dinâmica.]

## 03:55–04:45 · Slide 4 · Resultados

O custo passou de 2.319,35 para 2.316,45 unidades monetárias: redução próxima de 0,125%. A produção de leite registrada foi igual.

Foram 1.002 formulações HiGHS, sem chamadas SLSQP. Dessas, 959 convergiram e 43 mantiveram soluções viáveis sem convergência.

Tivemos 998 curral-dias adultos aprovados. As reprovações do SLSQP incluem resíduos numéricos e não devem ser tratadas automaticamente como deficiências importantes. Bezerros seguem outra rotina e tiveram 252 registros não aprovados em cada estratégia.

## 04:45–05:00 · Slide 4 · Conclusão

A validação tem 969 testes aprovados. Demonstramos a integração no cenário NRC estudado, com preços demonstrativos. Não afirmamos ótimo global nem vantagem econômica universal. Obrigado. Agora temos cinco minutos para as perguntas.
