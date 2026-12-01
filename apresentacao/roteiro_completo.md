# Roteiro completo · cinco minutos + cinco de arguição

**Pesquisa Operacional — Sophia Lannah Beatriz Ferreira de Sousa e Anderson Alberto da Costa Silva.**

| Intervalo | Slide/atividade | Pessoa | Duração |
|---|---|---|---:|
| 00:00–00:45 | 1 · contexto e objetivo | Sophia | 45 s |
| 00:45–02:00 | 2 · modelo, LP e SLP | Sophia | 75 s |
| 02:00–02:30 | 3 · integração e transição | Sophia | 30 s |
| 02:30–03:10 | 3 + frontend · um dia estático | Anderson | 40 s |
| 03:10–03:55 | Frontend · ano arquivado, cartões e gráficos | Anderson | 45 s |
| 03:55–04:45 | 4 · resultados e interpretação | Anderson | 50 s |
| 04:45–05:00 | 4 · conclusão | Anderson | 15 s |
| 05:00–10:00 | Arguição | Ambos | 300 s |

**150 segundos por pessoa, incluindo demonstração; 300 segundos de exposição.** O tempo é uma meta de ensaio, não duração oral medida. Cronometre as falas e navegação; o processamento pode variar. Reserve cerca de 45–50 segundos da parte de Anderson para cliques e espera. Não execute os 365 dias. Prepare capturas reais como alternativa.

## Fala completa · Sophia

Meta de ensaio: **150 segundos**, com pausas para apontar as equações. A duração real depende do ritmo; cronometre antes da apresentação.

## 00:00–00:45 · Slide 1 · Contexto e objetivo

Bom dia. Somos Sophia e Anderson e este é o PO-RuFaS, nosso projeto de Pesquisa Operacional. O RuFaS é um simulador de sistemas de produção leiteira. Nosso problema é escolher as quantidades de alimentos para atender às exigências nutricionais com o menor custo.

Mantivemos o simulador e desenvolvemos a otimização com HiGHS. Temos um cenário estático de um dia e uma integração dinâmica de 365 dias. No cenário NRC validado, o modo exclusivo substituiu as chamadas do otimizador SLSQP original.

## 00:45–02:00 · Slide 2 · Modelo matemático

Na função objetivo, minimizamos a soma do preço de cada ingrediente multiplicado pela quantidade escolhida. Essas quantidades são as variáveis de decisão.

No modelo estático, usamos quilos de matéria natural por animal e por dia. Os coeficientes representam a composição dos alimentos; os limites representam exigências nutricionais, estoque e inclusão. Precisamos respeitar matéria seca, proteína, energia, fibra, fósforo e cálcio absorvíveis.

Como os coeficientes são fixos, o custo e as restrições formam um problema de programação linear, resolvido pelo HiGHS.

No modelo dinâmico, parte dos cálculos nutricionais depende da própria dieta. Usamos programação linear sequencial: construímos aproximações locais, resolvemos LPs e conferimos a candidata nas funções originais. Limitamos o tamanho das mudanças e guardamos a melhor solução viável.

O SLSQP trabalha diretamente com restrições não lineares locais. O ótimo de um LP não garante o ótimo global do modelo dinâmico.

## 02:00–02:30 · Slide 3 · Integração e transição

No ciclo anual, o RuFaS atualiza as exigências, chama a formulação e avalia a dieta. Depois registra alimentação, consumo e baixa de estoque, acumulando o custo e avançando para o próximo dia. O contrato nativo usa matéria seca, com conversão explícita de unidades.

Agora o Anderson vai mostrar o cenário de um dia e carregar os resultados anuais que já calculamos, sem esperar outra simulação de 365 dias.

## Fala completa · Anderson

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


[PowerPoint](apresentacao_po_rufas_final.pptx) · [PDF](apresentacao_po_rufas_final.pdf) · [Demonstração](guia_demonstracao_web.md) · [Perguntas](perguntas_e_respostas.md).
