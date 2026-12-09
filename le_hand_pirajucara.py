import numpy as np
import rasterio
from pyproj import Transformer
from geopy.geocoders import Nominatim

geoloc = Nominatim(user_agent="consulta_hand")
transformer = Transformer.from_crs("EPSG:4674", "EPSG:31983", always_xy=True)

def endereco_para_hand(endereco, caminho_tif = "HAND_pirajucara.tif"):
	local = geoloc.geocode(endereco)

	if local is None:
		return "endereço não encontrado"

	x_utm, y_utm = transformer.transform(local.longitude, local.latitude)

	with rasterio.open(caminho_tif) as mapa:
		i, j = mapa.index(x_utm, y_utm)
		matriz = mapa.read(1)
		valor_hand = matriz[i, j]

	return {
        "endereco_encontrado": local.address,
        "lat": local.latitude,
        "lon": local.longitude,
        "x_utm": round(x_utm, 2),
        "y_utm": round(y_utm, 2),
        "hand_m": round(float(valor_hand), 2)
	}

resultado = endereco_para_hand(input("digite o endereço: "))
print(resultado)

