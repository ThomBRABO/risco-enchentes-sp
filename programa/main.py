from le_hand_pirajucara import endereco_para_hand
from gumbel_montecarlo import calibrar_gumbel, calcular_risco_inundacao

dados_edificacao = endereco_para_hand(input("digite o endereço: "))
	#retorna dict

mu, beta = calibrar_gumbel(tr1=2, w1=1.2, tr2=100, w2=3.6)
	#valores de tr e w precisam ser encontrados; agora são placeholders

risco = calcular_risco_inundacao(dados_edificacao["hand_m"], mu, beta)
	#retorna dict

dados_edificacao.update(risco)

print (dados_edificacao)
