# Roteiro individual — Sophia · 00:00–02:30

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
