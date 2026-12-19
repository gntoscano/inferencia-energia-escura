"""Baixa os arquivos do Pantheon+ usados no projeto para data/raw/.

Uso:  python baixar_dados.py
"""

from pathlib import Path
from urllib.request import urlretrieve

BASE = ("https://raw.githubusercontent.com/PantheonPlusSH0ES/DataRelease/main/"
        "Pantheon%2B_Data/4_DISTANCES_AND_COVAR/")
ARQUIVOS = {
    "Pantheon+SH0ES.dat": "Pantheon%2BSH0ES.dat",
    "Pantheon+SH0ES_STAT+SYS.cov": "Pantheon%2BSH0ES_STAT%2BSYS.cov",
}

destino = Path(__file__).parent / "data" / "raw"
destino.mkdir(parents=True, exist_ok=True)
for nome, url in ARQUIVOS.items():
    caminho = destino / nome
    if caminho.exists():
        print(f"já existe: {caminho}")
        continue
    print(f"baixando {nome} ...")
    urlretrieve(BASE + url, caminho)
print("pronto.")
