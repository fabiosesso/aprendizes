import pandas as pd

CAMINHO_CSV_REGISTROS = 'dados/registros.csv'  # ajuste se necessário

def diagnosticar_csv():
    try:
        df = pd.read_csv(CAMINHO_CSV_REGISTROS, sep=';', encoding='utf-8')
        print("\n✅ CSV carregado com sucesso.")

        print("\n📌 Colunas encontradas:")
        for col in df.columns:
            print(f"- '{col}'")

        df.columns = df.columns.str.strip().str.lower()

        print("\n🔍 Matrículas únicas encontradas:")
        if 'matricula' in df.columns:
            print(df['matricula'].astype(str).str.strip().unique())
        else:
            print("❌ Coluna 'matricula' não encontrada após normalização.")

        print("\n📄 Primeiros registros:")
        print(df.head())

    except Exception as e:
        print(f"\n❌ Erro ao ler o CSV: {str(e)}")

if __name__ == '__main__':
    diagnosticar_csv()
