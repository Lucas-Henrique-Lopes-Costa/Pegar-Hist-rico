import json
import csv
from urllib.parse import urlparse

ARQUIVO_ENTRADA = "historico.json"
ARQUIVO_SAIDA = "dominios_wp_admin.csv"


def extrair_dominios_wp_admin(caminho_json):
    with open(caminho_json, "r", encoding="utf-8") as f:
        data = json.load(f)

    dominios = set()

    for item in data.get("Browser History", []):
        url = item.get("url", "")
        if "/wp-admin" in url:
            dominio = urlparse(url).netloc.replace("www.", "").strip()
            if dominio:
                dominios.add(dominio)

    return sorted(dominios)


if __name__ == "__main__":
    dominios = extrair_dominios_wp_admin(ARQUIVO_ENTRADA)

    with open(ARQUIVO_SAIDA, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["dominio"])  # cabeçalho

        for dominio in dominios:
            writer.writerow([dominio])

    print(f"✅ {len(dominios)} domínios encontrados.")
    print(f"📁 Arquivo CSV gerado: {ARQUIVO_SAIDA}")
