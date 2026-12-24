# Programa para a criação do app com informações a respeito dos veiculos

#importação das bibliotecas utilizadas
import pandas as pd
import streamlit as st
import plotly_express as px

#lendo o arquivo com os dados
car_data = pd.read_csv("C:/Users/nafds/Projetos/projeto_sprint_5/vehicles_us.csv")


#iniciando a programação do app
st.header("Estatisticas sobre cores de carros")

hist_button = st.button('Criar histograma') # criar um botão

if hist_button: # se o botão for clicado
            # escrever uma mensagem
            st.write('Criando um histograma para o conjunto de dados de anúncios de vendas de carros')
            
            # criar um histograma
            fig = px.histogram(car_data, x="odometer")
        
            # exibir um gráfico Plotly interativo
            st.plotly_chart(fig, use_container_width=True)
        