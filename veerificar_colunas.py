import pandas as pd

CAMINHO_CSV_REGISTROS = 'dados/registros.csv'  # ajuste se necessário

try:
    df = pd.read_csv(CAMINHO_CSV_REGISTROS, sep=';', encoding='utf-8')
    colunas_originais = df.columns.tolist()
    colunas_normalizadas = df.columns.str.strip().str.lower().tolist()

    print("🧾 Colunas originais:")
    for col in colunas_originais:
        print(f" - '{col}'")

    print("\n🔍 Colunas após normalização:")
    for col in colunas_normalizadas:
        print(f" - '{col}'")

except Exception as e:
    print(f"\n❌ Erro ao ler o CSV: {str(e)}")
