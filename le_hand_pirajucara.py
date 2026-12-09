import numpy as np
import rasterio
from pyproj import Transformer
from geopy.geocoders import Nominatim

    geoloc = Nominatim(user_agent="consulta_hand")
    transformer = Transformer.from_crs("EPSG:4674", "EPSG:31983", always_xy=True)

    def endereco_para_hand(endereco, caminho_tif = "HAND_pirajucara")

        local=geoloc.geocode(endereco)
        if local == 0:
            return "endereço não encontrado"

        x_utm, y_utm = transformer.transform(local)

        rasterio.open(caminho_tif)

        

        
