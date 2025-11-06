import pandas as pd

CAMINHO_CSV_REGISTROS = 'dados/registros.csv'  # ajuste se necessário

def consultar_batidas_por_matricula(matricula_input):
    try:
        df = pd.read_csv(CAMINHO_CSV_REGISTROS, sep=',', encoding='utf-8')
        df.columns = df.columns.str.strip().str.lower()

        # Normaliza a coluna de matrícula
        df['matricula'] = df['matricula'].astype(str).str.strip()

        # Normaliza a entrada do usuário
        matricula_input = str(matricula_input).strip()

        # Filtra os registros
        registros = df[df['matricula'] == matricula_input]

        if registros.empty:
            print(f"⚠️ Nenhum registro encontrado para matrícula: {matricula_input}")
        else:
            print(f"\n✅ Registros encontrados para matrícula {matricula_input}:")
            print(registros[['matricula', 'data_hora']].to_string(index=False))

    except Exception as e:
        print(f"\n❌ Erro ao ler o CSV: {str(e)}")

if __name__ == '__main__':
    matricula = input("Digite a matrícula para consulta: ").strip()
    consultar_batidas_por_matricula(matricula)
