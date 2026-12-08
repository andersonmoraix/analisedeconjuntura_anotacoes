#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Oct  3 21:17:42 2026

@author: anderson-morais
"""

# =============================================================================
#%% Bibliotecas
# =============================================================================

# Carregar as bibliotecas
from dash import html, dcc, Dash, Output, Input
import dash_bootstrap_components as dbc
import pandas as pd
import plotly.express as px


# =============================================================================
#%% Dados
# =============================================================================

# Importar dados CSV
dados = pd.read_csv("dados/dados.csv")


# =============================================================================
#%% Desenvolvimento da dashboard
# =============================================================================

# Definição da estrutura da dashboard como página HTML
app = Dash(__name__, external_stylesheets = [dbc.themes.CYBORG])


# Layout HTML da dashboard
app.layout = html.Div([
    
    # 1ª linha da página
    dbc.Row([
        # Título da dashboard
        html.H1("⚽ Macro Copa")
        ]),
    
    # 2ª linha da página
    dbc.Row([
        
        # 1ª coluna: barra lateral
        dbc.Col([
            
            html.P(
                "Análise de Conjuntura comparando variáveis entre países"
                ),
            html.P(
                "Defina os times de países e indicadores, explore o jogo de" 
                ),
            
            html.Label("Selecione os países:"),
            
            dbc.Row([
                
                # Botão país 1
                dbc.Col([
                    dcc.Dropdown(                             #que cria o botao
                        id = "botao_pais1",                   #cada ID deve ter nome único para não ficar duplicado
                        options = dados.pais.unique(),        #Botao de selecionar país
                        multi = False,
                        value = "Brazil"                      #pré seleciona Brasil
                        )
                    ]),
                
                # Botão país 2
                dbc.Col([
                    dcc.Dropdown(
                        id = "botao_pais2",
                        options = dados.pais.unique(),
                        multi = False,
                        value = "Argentina"
                        )
                    ])
                
                ]),
            
            # Botão selecionar variável
            html.Br(),
            html.Label("Selecione uma variável:"),
            dcc.Dropdown(
                id = "botao_variavel",
                options = dados.variavel.unique(),
                multi = False,
                value = "PIB (%, cresc. anual)"
                )
            
            
            ],
            width = 2
            ),
        
        # 2ª coluna: gráfico país 1
        dbc.Col(
            dcc.Graph(id = "grafico_pais1"), 
            width = 5
            ),
        
        # 3ª coluna: gráfico país 2
        dbc.Col(
            dcc.Graph(id = "grafico_pais2"),
            width = 5
            ),
        
        ]) 
   
])

# Define reatividade entre inputs (botões) e outputs (gráficos) as funções call back como citadas na aula
# País 1
@app.callback(
    Output(component_id = "grafico_pais1", component_property = "figure"),  #seleciona a figura gráfica
    Input(component_id = "botao_pais1", component_property = "value"),      #seleciona qual valor queremos
    Input(component_id = "botao_variavel", component_property = "value")
)
def atualiza_grafico_pais1(pais_selecionado, variavel_selecionada):         #a funcao atualiza o pais selecionado
    return px.line(
        data_frame = dados.query(
            "pais == @pais_selecionado and variavel == @variavel_selecionada" #que seleciona o páis redenrizando, dois inputs para ter mais de um valor nas variáveis
            ),
        x = "data",
        y = "valor",
        title = pais_selecionado + " - " + variavel_selecionada    #para separar pelo hífen por "-"
        )


# Define reatividade entre inputs (botões) e outputs (gráficos)
# País 2
@app.callback(
    Output(component_id = "grafico_pais2", component_property = "figure"),
    Input(component_id = "botao_pais2", component_property = "value"),
    Input(component_id = "botao_variavel", component_property = "value")
)
def atualiza_grafico_pais2(pais_selecionado, variavel_selecionada):
    return px.line(
        data_frame = dados.query(
            "pais == @pais_selecionado and variavel == @variavel_selecionada"
            ),
        x = "data",
        y = "valor",
        title = pais_selecionado + " - " + variavel_selecionada
        )


#gera o dashboard localmente
app.run(debug=True, jupyter_mode="external") #aonde é gerado o dashboard


#se pode usar bootstrap para maiores orientações