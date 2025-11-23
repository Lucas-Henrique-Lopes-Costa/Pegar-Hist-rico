import pandas as pd
import requests
from bs4 import BeautifulSoup

ARQUIVO_ENTRADA = "dados.csv"
ARQUIVO_SAIDA = "html.csv"


def extrair_texto_site(url):
    try:
        if not url.startswith("http"):
            url = "https://" + url

        headers = {"User-Agent": "Mozilla/5.0"}

        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Remove tags que não são relevantes para texto útil
        for tag in soup(
            ["script", "style", "header", "footer", "nav", "aside", "noscript"]
        ):
            tag.decompose()

        texto = soup.get_text(separator=" ", strip=True)

        # Limite para não explodir o tamanho do CSV
        return texto[:20000] if texto else "SEM TEXTO"

    except Exception as e:
        return "Inativo"


print("📥 Lendo planilha...")
df = pd.read_csv(ARQUIVO_ENTRADA)

if "Link" not in df.columns:
    raise Exception("❌ Não encontrei a coluna 'Link' na planilha!")

print("🌐 Extraindo conteúdo dos sites...")

conteudos = []

for i, link in enumerate(df["Link"]):
    if pd.isna(link):
        conteudos.append("LINK VAZIO")
        continue

    print(f"🔎 ({i+1}/{len(df)}) Processando: {link}")

    texto = extrair_texto_site(str(link).strip())
    conteudos.append(texto)

# Adiciona a nova coluna HTML
df["HTML"] = conteudos

print("💾 Salvando novo arquivo...")

df.to_csv(ARQUIVO_SAIDA, index=False, encoding="utf-8-sig")

print("\n✅ FINALIZADO COM SUCESSO!")
print(f"📁 Arquivo gerado: {ARQUIVO_SAIDA}")
