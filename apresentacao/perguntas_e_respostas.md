# Perguntas e respostas · preparação da arguição

## O que é Pesquisa Operacional?
É o uso de modelos matemáticos e métodos de otimização para apoiar decisões sob restrições. Aqui escolhemos as quantidades dos alimentos para minimizar o custo respeitando exigências e disponibilidade.

## Qual é a função objetivo?
Minimizar C = Σ pᵢxᵢ: preço de cada ingrediente multiplicado pela quantidade diária, somado para todos. No estático, p é R$/kg MN e x é kg MN/animal/dia. Na integração nativa, o contrato usa UM/kg MS e kg MS.

## Quais são as variáveis de decisão?
As quantidades contínuas e não negativas de cada ingrediente por animal/dia. Não otimizamos diretamente a produção de leite nem decidimos automaticamente quais ingredientes adicionar.

## Quais são as restrições?
Matéria seca, proteína bruta, energia NEL, faixa de FDN, P/Ca absorvíveis, estoque e inclusão no LP estático. O dinâmico respeita as funções nativas de cada categoria e os tetos minerais comuns da política controlada. Metas e unidades devem ser compatíveis.

## Por que o modelo estático é linear?
Preços, composição e metas ficam fixos; custo e ofertas são somas de constantes multiplicadas pelas quantidades. A faixa de FDN pode ser escrita como resíduos lineares quando a matéria seca é positiva.

## O que é programação linear sequencial?
É resolver LPs locais sucessivos para aproximar um problema com funções não lineares. Atualizamos coeficientes, limitamos o passo e verificamos a dieta nas funções originais, preservando a melhor candidata viável. Isso não transforma o problema original em um único LP.

## O que é HiGHS?
É um software de otimização com métodos para programação linear, usado aqui através da interface do SciPy. Resolve os LPs do projeto; não é um modelo nutricional nem uma fórmula de exigência.

## O que é SLSQP?
É um método de programação quadrática sequencial para otimização não linear com restrições. É o método original preservado no RuFaS e usado na comparação controlada.

## Qual é a diferença entre os métodos?
HiGHS resolve cada LP; SLSQP trata o problema não linear local. Nossa integração usa LPs sequenciais e avaliação nativa. Os LPs locais não fornecem certificado de ótimo global do problema dinâmico.

## Como o otimizador foi integrado?
HerdManager configura o modo; Pen chama a formulação para os currais adultos ativos. O adaptador devolve a dieta no contrato nativo, com avaliação após arredondamento. FeedManager atende o consumo e dá baixa física no estoque. O modo exclusivo interrompe explicitamente em caso de falha, sem fallback SLSQP.

## Como as exigências mudam diariamente?
O simulador atualiza o estado dos animais e recalcula as exigências por categoria/estado fisiológico no ciclo diário. A formulação é acionada segundo a rotina e o intervalo configurados; não afirmamos reformulação de todos os animais em todo dia. Houve 1.002 formulações ao longo dos 365 dias.

## Por que a economia foi de apenas 0,125%?
Esse é o resultado observado para as mesmas condições e os preços demonstrativos do cenário. Ambos podem encontrar dietas de custo parecido. O estudo não isolou todas as causas da diferença nem demonstra que qualquer cenário terá economia.

## Por que o leite permaneceu igual?
O modelo original usa curvas e equações que não respondem genericamente a toda alteração de dieta. A igualdade observada não prova equivalência fisiológica nem validação biológica completa das duas dietas.

## O que aconteceu nas 43 formulações sem convergência?
Havia candidatas viáveis preservadas: 42 pararam por estagnação e uma pelo orçamento de iterações. Foram registradas como viáveis sem convergência, sem esconder avisos ou chamá-las de ótimos globais.

## Existe garantia de ótimo global?
Para o LP estático viável e limitado, o status ótimo corresponde ao problema linear formulado, dentro das tolerâncias. Para o modelo dinâmico original não linear, não há certificado de ótimo global.

## O que acontece quando a dieta é inviável?
O sistema explica que as restrições não puderam ser atendidas com as entradas selecionadas. O usuário revê dados, estoque, limites e ingredientes explicitamente. O sistema não inventa valores ou adiciona alimentos para esconder a inviabilidade. No exclusivo, uma falha interrompe a execução e fica registrada.

## Qual é a diferença entre matéria seca e natural?
Matéria natural inclui água; matéria seca exclui água. Multiplicamos kg MN pela fração de MS para obter kg MS. Preços e composições precisam ser convertidos para a mesma base.

## Qual é a diferença entre NRC e NASEM?
São referências nutricionais de edições e modelos distintos. O fluxo operacional validado usa NRC 2001, com política de tetos totais NRC 2005 na comparação dinâmica. O diagnóstico de P NASEM 2021 é complementar, avançado e desligado por padrão; não transforma a otimização em um modelo NASEM completo.

## Por que bezerros seguem outra rotina?
Recebem alimentação prescrita própria, fora das chamadas do otimizador adulto. Os indicadores comuns de FDN/gordura e os contratos nativos de MP/DMI têm limitações nesse fluxo. Houve 252 curral-dias não aprovados em cada estratégia; não alteramos o avaliador para eliminá-los.

## O que significam 362 e 998 aprovações adultas?
São curral-dias, não animais distintos. O SLSQP teve 362 aprovados e o exclusivo 998. As reprovações nativas do SLSQP incluem pequenos resíduos numéricos e não demonstram automaticamente deficiências nutricionais relevantes. Esses números não representam aprovação de todo o rebanho.

## O que foi desenvolvido pela dupla e o que é original?
RuFaS fornece simulador, animais, equações nutricionais, categorias, alimentação e estoques, além do caminho original SLSQP. O PO-RuFaS acrescenta formulação LP, adaptadores e programação linear sequencial HiGHS, integração/registro experimental, interface e documentação. O trabalho reutiliza e modifica componentes sob as licenças preservadas; não atribui a autoria do simulador inteiro à dupla.

## Como conferir os resultados e os 969 testes?
Os summaries e diários controlados estão em evidencias/correcao_dinamica; o XML de 969 em evidencias/frontend_final. A base de 954 teve reprodução isolada anterior; os 15 casos adicionais são da revisão de usabilidade. São testes da suíte relevante, não certificação clínica ou toda a suíte upstream.

## O GitHub está inteiramente aprovado?
O conteúdo final está na main, com árvore idêntica à versão b4e7c9f. O PR #11 foi incorporado. Entretanto, a publicação Sphinx falhou na etapa de deploy e o SonarCloud reprovou seu critério de confiabilidade. Não são verificações verdes; o diagnóstico está na auditoria, sem mudança de código nesta etapa.
