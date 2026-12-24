# Programa para a criação do app com informações a respeito dos veiculos

# importação das bibliotecas utilizadas
import pandas as pd
import streamlit as st
import plotly_express as px

# lendo o arquivo com os dados
car_data = pd.read_csv(
    "C:/Users/nafds/Projetos/projeto_sprint_5/vehicles_us.csv")


# iniciando a programação do app
st.header("Estatísticas sobre carros")

# criando as caixas de seleção
build_histogram = st.checkbox('Criar um histograma')
build_dispersion = st.checkbox('Criar um gráfico de dispersão')

if build_histogram:  # se a caixa de seleção para histograma for selecionada
    st.write('Criando um histograma para a coluna cor do carro')

    # criar um histograma
    fig = px.histogram(car_data, x="paint_color")

    # exibir um gráfico Plotly interativo
    st.plotly_chart(fig, use_container_width=True)

    # dar uma mensagem explicativa
    st.write('Muitos carros brancos foram vendidos. Sabia que é mais barato?')

elif build_dispersion:  # se a caixa de seleção para dispersão for selecionada
    st.write('Criando um gráfico de dispersão com as colunas de odometro e preços')

    # criar um gráfico de dispersão
    disp = px.scatter(car_data, x="odometer", y="price")

    # Exibir o gráfico
    st.plotly_chart(disp, use_container_width=True)

    # dar uma mensagem explicativa
    st.write('Realmente, quanto mais kms, mais barato....')
