import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
import pandas as pd
import csv
from datetime import datetime

app = Flask(__name__)
app.secret_key = '3f679279e174643509bb4fdc39d6f8ea64a5f468fc3da14ff63420ba7df1c933'

# Caminhos dos arquivos
CAMINHO_CSV_APRENDIZES = 'dados/aprendizes.csv'
CAMINHO_CSV_REGISTROS = 'dados/registros.csv'

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip().lower()

        try:
            df_aprendizes = pd.read_csv(CAMINHO_CSV_APRENDIZES, sep=';', encoding='utf-8')
            df_aprendizes.columns = df_aprendizes.columns.str.strip().str.lower()

            coluna_email = next((col for col in df_aprendizes.columns if 'email' in col), None)
            if not coluna_email:
                flash('Coluna de e-mail não encontrada no CSV.', 'error')
                return redirect(url_for('login'))

            aprendiz = df_aprendizes[df_aprendizes[coluna_email].str.strip().str.lower() == email]

            if aprendiz.empty:
                flash('E-mail não encontrado.', 'error')
                return redirect(url_for('login'))

            linha = aprendiz.iloc[0]
            matricula = str(linha.get('matricula', '')).strip()

            session['dados_aprendiz'] = {
                'nome': linha.get('nome', ''),
                'email': linha.get(coluna_email, ''),
                'nascimento': linha.get('nascimento', ''),
                'empresa': linha.get('empresa', ''),
                'matricula': matricula
            }

            return redirect(url_for('registro'))

        except Exception as e:
            flash(f'Erro ao processar login: {str(e)}', 'error')
            return redirect(url_for('login'))

    return render_template('login.html')


@app.route('/registro')
def registro():
    dados_aprendiz = session.get('dados_aprendiz')

    if not dados_aprendiz:
        flash('Sessão expirada. Faça login novamente.', 'warning')
        return redirect(url_for('login'))

    registros = []

    try:
        df_registros = pd.read_csv(CAMINHO_CSV_REGISTROS, sep=',', encoding='utf-8')
        df_registros.columns = df_registros.columns.str.strip().str.lower()
        df_registros['matricula'] = df_registros['matricula'].astype(str).str.strip()

        df_registros['data_hora'] = pd.to_datetime(df_registros['data_hora'], errors='coerce')
        df_registros['data'] = df_registros['data_hora'].dt.strftime('%d/%m/%Y')
        df_registros['hora'] = df_registros['data_hora'].dt.strftime('%H:%M:%S')

        registros_filtrados = df_registros[df_registros['matricula'] == dados_aprendiz['matricula']]
        #registros = registros_filtrados[['data', 'hora']].to_dict(orient='records')
        registros = registros_filtrados[['data', 'hora']].copy()
        registros['empresa'] = dados_aprendiz['empresa']
        registros = registros.to_dict(orient='records')

    except Exception as e:
        flash(f'Erro ao carregar registros: {str(e)}', 'error')

    data_atual = datetime.now().strftime('%d/%m/%Y')
    hora_atual = datetime.now().strftime('%H:%M:%S')

    return render_template(
        'registro.html',
        dados_aprendiz=dados_aprendiz,
        registros=registros,
        data_atual=data_atual,
        hora_atual=hora_atual
    )


@app.route('/registrar_ponto', methods=['POST'])
def registrar_ponto():
    dados_aprendiz = session.get('dados_aprendiz')
    if not dados_aprendiz or not dados_aprendiz.get('email'):
        flash('Sessão expirada ou dados incompletos. Faça login novamente.', 'error')
        return redirect(url_for('login'))

    registro = {
        'matricula': dados_aprendiz['matricula'],
        'nome': dados_aprendiz['nome'],
        'email': dados_aprendiz['email'],
        'empresa': dados_aprendiz['empresa'],
        'data_hora': datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    }

    cabecalho = ['matricula', 'nome', 'email', 'empresa', 'data_hora']

    if not os.path.exists(CAMINHO_CSV_REGISTROS):
        with open(CAMINHO_CSV_REGISTROS, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=cabecalho)
            writer.writeheader()

    with open(CAMINHO_CSV_REGISTROS, 'a', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=cabecalho)
        writer.writerow(registro)

    nova_batida = {
        'data': datetime.now().strftime('%d/%m/%Y'),
        'hora': datetime.now().strftime('%H:%M:%S')
    }

    if 'historico_batidas' not in session['dados_aprendiz']:
        session['dados_aprendiz']['historico_batidas'] = []

    session['dados_aprendiz']['historico_batidas'].append(nova_batida)

    flash('Batida registrada com sucesso!', 'success')
    return redirect(url_for('registro'))


@app.route('/logout', methods=['POST'])
def logout():
    session.clear()
    flash('Você saiu com sucesso.', 'success')
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
