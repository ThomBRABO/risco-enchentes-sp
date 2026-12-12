import numpy as np


def calibrar_gumbel(tr1, w1, tr2, w2):
    """Calcula mu e beta a partir de dois Tempos de Retorno (anos) e lâminas (m)."""
    y1 = -np.log(-np.log(1.0 - 1.0 / tr1))
    y2 = -np.log(-np.log(1.0 - 1.0 / tr2))
    beta = (w2 - w1) / (y2 - y1)
    mu = w1 - beta * y1
    return float(mu), float(beta)


def calcular_risco_inundacao(hand_m, mu, beta, sigma_mde=1.0, n_sim=10000):
    """
    Calcula a probabilidade anual e em 10 anos considerando a incerteza vertical
    do MDE ANADEM (sigma_mde) via simulação de Monte Carlo.
    """
    rng = np.random.default_rng(seed=42)

    # Sorteia n_sim perturbações gaussianas em torno do HAND lido no raster
    h_simulado = np.maximum(hand_m + rng.normal(0.0, sigma_mde, size=n_sim), 0.0)

    # Aplica a CDF complementar de Gumbel em cada realização e tira a média
    probs_sim = 1.0 - np.exp(-np.exp(-(h_simulado - mu) / beta))
    prob_anual = float(np.mean(probs_sim))
    prob_10anos = 1.0 - (1.0 - prob_anual) ** 10

    return {
        "mu_calibrado": round(mu, 3),
        "beta_calibrado": round(beta, 3),
        "prob_anual_pct": round(prob_anual * 100, 2),
        "prob_10anos_pct": round(prob_10anos * 100, 2),
        "tr_critico_anos": round(1.0 / max(prob_anual, 1e-5), 2),
    }
