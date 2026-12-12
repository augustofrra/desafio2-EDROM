"""Gera a análise do Desafio 2 a partir dos dados originais do kit."""
from pathlib import Path
import sys
import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "modelos"))
import desafio2_queda as modelo

df_original = pd.read_csv(RAIZ / "dados" / "queda.csv")


def avaliar(amostras):
    modelo.AMOSTRAS = amostras
    df = df_original.copy()
    saidas = []

    for _, episodio in df.groupby("episodio"):
        detector = modelo.InterpretadorQueda()
        for r in episodio.itertuples():
            saidas.append(detector.processar(
                r.t, r.ax, r.ay, r.az, r.gx, r.gy, r.gz
            ))

    df["saida"] = saidas
    atrasos = []
    alarmes = 0
    quedas = 0

    for _, episodio in df.groupby("episodio"):
        real = episodio["rotulo_real"].tolist()
        saida = episodio["saida"].tolist()
        tempos = episodio["t"].tolist()
        inicios = [
            i for i in range(1, len(episodio))
            if real[i] != "em_pe" and real[i - 1] == "em_pe"
        ]

        for inicio in inicios:
            quedas += 1
            deteccao = next(
                (k for k in range(len(episodio))
                 if tempos[k] >= tempos[inicio] - 1.0
                 and saida[k] != "em_pe"),
                None
            )
            if deteccao is not None and tempos[deteccao] <= tempos[inicio] + 2.0:
                atrasos.append(tempos[deteccao] - tempos[inicio])

        for k in range(1, len(episodio)):
            if (saida[k] != "em_pe" and saida[k - 1] == "em_pe"
                    and real[k] == "em_pe"):
                perto_de_inicio = any(
                    0 <= tempos[inicio] - tempos[k] <= 1.0
                    for inicio in inicios
                )
                if not perto_de_inicio:
                    alarmes += 1

    return {
        "amostras": amostras,
        "quedas_detectadas": len(atrasos),
        "quedas_total": quedas,
        "atraso_medio_s": sum(atrasos) / len(atrasos) if atrasos else None,
        "alarmes_falsos": alarmes,
    }


resultados = pd.DataFrame(avaliar(n) for n in range(2, 16))
resultados.to_csv(RAIZ / "graficos" / "desafio2_experimentos.csv", index=False)

plt.figure(figsize=(8, 5))
plt.plot(resultados["alarmes_falsos"], resultados["atraso_medio_s"], marker="o")
for linha in resultados.itertuples():
    plt.annotate(str(linha.amostras),
                 (linha.alarmes_falsos, linha.atraso_medio_s),
                 xytext=(5, 5), textcoords="offset points")
plt.xlabel("Alarmes falsos")
plt.ylabel("Atraso médio para detectar (s)")
plt.title("Desafio 2 — atraso de detecção × alarmes falsos")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(RAIZ / "graficos" / "desafio2_atraso_vs_alarmes.png", dpi=200)
plt.savefig(RAIZ / "graficos" / "desafio2_atraso_vs_alarmes.svg")
print(resultados.to_string(index=False))
