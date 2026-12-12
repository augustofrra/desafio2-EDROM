# EDROM — Desafios 1 e 2

Entrega dos artefatos concluídos dos desafios 1 e 2 do processo seletivo EDROM Behaviour.

## Escopo

Este repositório contém apenas soluções implementadas e avaliadas: desafios 1 e 2. Os desafios 3, 4 e 5 não são apresentados como concluídos.

## Estrutura da entrega

- `modelos/`: interpretadores dos desafios 1 e 2.
- `graficos/`: gráficos exigidos no enunciado e material de apoio à reprodução da análise.
- `apresentacao/`: decisões, resultados observados e limitações.

## Resultados resumidos

- Desafio 1: bola vista corretamente em 96,0% dos quadros; lado correto em 97,3%; perto correto em 99,5%; erro médio de distância de 0,15 m.
- Desafio 2: 96,9% de acerto por leitura; 6 de 6 quedas detectadas; 1 classificação de lado incorreta; atraso médio de -0,02 s; zero alarmes falsos.

Os resultados completos e as limitações estão em [apresentacao/resultados.md](apresentacao/resultados.md).

## Reprodutibilidade

Os CSVs e o script `conferir.py` pertencem ao kit fornecido pela EDROM e não foram duplicados nesta entrega. Para repetir a avaliação, mantenha as pastas `dados/` e o arquivo `conferir.py` do kit na raiz de trabalho, junto com a pasta `modelos/` deste repositório.

Com as dependências do kit instaladas, execute:

```bash
python conferir.py 1
python conferir.py 2
```

O script `graficos/desafio2_grafico.py` documenta a análise do Desafio 2 e usa o CSV original do kit.
