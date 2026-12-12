# EDROM — Desafios 1 e 2

Entrega dos artefatos concluídos dos desafios 1 e 2 do processo seletivo EDROM Behaviour.

## Escopo
Este repositório contém as soluções dos desafios 1 e 2. Os desafios 3, 4 e 5 não são apresentados como concluídos.

## Estrutura
- `modelos/`: interpretadores dos desafios 1 e 2.
- `graficos/`: gráficos e arquivos de apoio à análise.
- `apresentacao/`: resultados, decisões e limitações.
- `requirements.txt`: bibliotecas Python necessárias.

## Como preparar o ambiente

É necessário ter Python 3 instalado. Clone o repositório e entre na pasta:

```powershell
git clone https://github.com/augustofrra/desafio2-EDROM.git
cd desafio2-EDROM
```

(Opcional, mas recomendado) crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

## Como executar o Desafio 2

O avaliador oficial `conferir.py` e o arquivo de dados `dados/queda.csv` fazem parte do kit de avaliação fornecido pela EDROM e não estão incluídos neste repositório. Para reproduzir a avaliação:

1. Copie o arquivo oficial `conferir.py` para a raiz desta pasta.
2. Copie a pasta oficial `dados/` para a raiz, garantindo que exista o arquivo `dados/queda.csv`.
3. Confira se o modelo está em `modelos/desafio2_queda.py`.
4. Com o ambiente virtual ativado e as dependências instaladas, execute:

```powershell
python conferir.py 2
```

O avaliador deverá carregar `modelos/desafio2_queda.py`, processar os episódios do arquivo `dados/queda.csv` e exibir as métricas de classificação das quedas.

## Como executar o Desafio 1

Para repetir a avaliação do Desafio 1, o kit oficial também precisa conter `dados/bola.csv`. Com o mesmo `conferir.py` na raiz, execute:

```powershell
python conferir.py 1
```

## Gerar o gráfico do Desafio 2

O script de análise está em `graficos/desafio2_grafico.py`. Ele utiliza os dados originais do kit. Execute a partir da raiz do repositório, depois de disponibilizar o CSV exigido pelo próprio script:

```powershell
python graficos/desafio2_grafico.py
```

## Resultados e limitações

Os resultados registrados e as limitações da solução estão em [apresentacao/resultados.md](apresentacao/resultados.md).

Resultados resumidos registrados na entrega:
- Desafio 1: bola vista corretamente em 96,0% dos quadros; lado correto em 97,3%; perto correto em 99,5%; erro médio de distância de 0,15 m.
- Desafio 2: 96,9% de acerto por leitura; 6 de 6 quedas detectadas; 1 classificação de lado incorreta; atraso médio de -0,02 s; zero alarmes falsos.

> **Importante:** os resultados acima são os registrados na análise da entrega. Para reproduzi-los, utilize os arquivos originais do kit EDROM e o avaliador oficial correspondente.
