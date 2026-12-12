# Resultados e apresentação — EDROM Behaviour

Este documento resume as escolhas, os resultados observados e as limitações dos desafios 1 e 2. Os números foram obtidos executando o verificador fornecido no kit e os scripts de análise sobre os CSVs originais.

## Desafio 1 — Interpretador da bola

### Abordagem

- Usa a caixa detectada pela câmera para calcular o centro horizontal e classificar a bola como esquerda, centro ou direita.
- Usa a altura da caixa para estimar se a bola está perto.
- Estima a distância no chão por uma expressão empírica em função da altura da caixa.
- Mantém temporariamente a última informação de visibilidade quando a detecção falha.

### Resultado do verificador

| Métrica | Resultado |
|---|---:|
| Bola vista corretamente | 96,0% dos quadros |
| Lado correto, quando visível | 97,3% |
| Perto correto, quando visível | 99,5% |
| Erro médio da distância | 0,15 m |
| Cobertura da estimativa de distância | 95% dos quadros visíveis |

O gráfico `graficos/desafio1_erro_distancia.svg` resume o erro absoluto médio por faixa de distância. A análise considerou 729 registros com distância estimada e real disponíveis; o erro médio nesses registros foi 0,147 m e o máximo foi 0,953 m.

### Limitações

A estimativa depende da qualidade da caixa detectada. Erros na altura da caixa afetam a distância estimada, e a expressão empírica pode apresentar erros maiores em distâncias mais longas. A manutenção temporária da última detecção também pode conservar uma informação antiga por alguns quadros.

## Desafio 2 — Interpretador de queda

### Abordagem

A solução usa uma regra simples baseada no eixo `ax`:

- `ax` negativo indica queda para frente;
- `ax` positivo indica queda para trás;
- o valor absoluto de `ax` precisa atingir 7,0 m/s² por 5 leituras consecutivas para confirmar uma queda;
- o retorno ao estado em pé exige 5 leituras consecutivas com `|ax|` até 3,0 m/s².

A confirmação por várias leituras reduz mudanças causadas por uma leitura isolada. A faixa intermediária mantém o estado atual, evitando alternância imediata perto do limiar de recuperação.

### Resultado do verificador

| Métrica | Resultado |
|---|---:|
| Acerto por leitura | 96,9% |
| Quedas detectadas | 6 de 6 |
| Lado errado | 1 |
| Atraso médio | -0,02 s |
| Pior atraso | +0,02 s |
| Alarmes falsos | 0 |

Atraso negativo significa que a detecção aconteceu durante o tombo, antes do início do rótulo de robô caído.

### Gráfico e escolha do parâmetro

O experimento varia o número de leituras consecutivas (`AMOSTRAS`) de 2 a 15, mantendo os demais limiares fixos. Neste conjunto, todos os valores testados produziram zero alarmes falsos. Por isso, os pontos do gráfico aparecem alinhados em zero no eixo horizontal.

Com `AMOSTRAS = 5`, as seis quedas foram detectadas, com atraso médio de -0,02 s. Esse foi o parâmetro mantido na implementação.

### Limitações e confiabilidade

O conjunto contém apenas seis quedas. Assim, a curva é pouco representativa para generalizar o comportamento do detector: uma única queda diferente pode alterar bastante a média. Além disso, uma das seis quedas foi classificada com o lado errado. A regra usa principalmente `ax`, portanto movimentos ou impactos que produzam aceleração semelhante podem confundir a direção.

## Como apresentar

1. Explicar a entrada e a saída exigidas em cada desafio.
2. Mostrar a regra adotada e os parâmetros.
3. Executar `python conferir.py 1` e `python conferir.py 2` no kit.
4. Apresentar os gráficos e apontar as limitações descritas acima.
5. Deixar claro que os resultados são referentes aos dados fornecidos, não uma garantia de desempenho em qualquer movimento do robô real.
