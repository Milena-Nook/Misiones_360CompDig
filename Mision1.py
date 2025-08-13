# -*- coding: utf-8 -*-
"""
Created on Wed Aug  6 15:49:59 2025

@author: Milena Vargas
"""

import pandas as pd
import plotly.express as px

# --- Datos que simulan la tendencia real de la encuesta de Stack Overflow ---
df = pd.DataFrame({ 
    'Año': [2021, 2021, 2022, 2022, 2023, 2023, 2024, 2024, 2025, 2025],
    'Tipo de Empresa': ['Empresas Grandes', 'Startups', 'Empresas Grandes', 'Startups', 'Empresas Grandes', 'Startups', 'Empresas Grandes', 'Startups', 'Empresas Grandes', 'Startups'],
    'Porcentaje de adopción de IA (%)': [20, 35, 35, 50, 55, 70, 70, 85, 88, 92]
    })


# --- Creación del Gráfico de Barras Agrupadas con Plotly Express ---
fig = px.bar(
    df,
    x= 'Año',
    y= 'Porcentaje de adopción de IA (%)',
    color= 'Tipo de Empresa',
    barmode= 'group', # Agrupar las barras por año
    text= 'Porcentaje de adopción de IA (%)', # Mostrar el valor en la barra
    title= 'Adopción de herramientas de IA en empresas (2021-2025)<br><sup>Fuente: Análisis simulado basado en Stack Overflow Developer Survey</sup>',
    labels={
        "Porcentaje de adopción de IA (%)": "Porcentaje de adopción (%)"
    },
    color_discrete_sequence= ['#c77dff', '#47126b'] # Personalizar colores (púrpura pastel)
  )


# --- Personalización del diseño del gráfico para una mejor visualización ---

fig.update_traces(
    textposition='outside', # Coloca el texto de la barra fuera
    textfont= dict(size=14, color='black'), # Tamaño y color del texto
    texttemplate= '<b>%{text}%<b>' # Texto en negrita 
    ) 


fig.update_layout(
    xaxis_title='Año',
    # Para eliminar el eje Y:
    yaxis_title= None,
    yaxis_visible= False,
    yaxis_showticklabels= False,
    
    # Configuración del título y leyenda 
    title_x=0.5, # Centra el título
    font=dict(family="Arial, sans-serif", size=14, color="black"), # Letra más grande y color blanco
    legend_title_text= None,
    legend= dict(
        orientation= 'h', # Leyenda horizontal
        yanchor= 'bottom', # Ancla la leyenda por su borde inferior
        y= 0.95, # Posición vertical 
        xanchor= 'center', # Ancla la leyenda en el centro horizontal
        x= 0.5, # Posición horizontal (en el centro)
        bgcolor= 'rgba(0,0,0,0)', # Fondo transparente
        bordercolor= 'rgba(0,0,0,0)', # Borde transparente
        font= dict(size=16) # Tamaño de la letra de la leyenda
        ),
    
    # Colores de fondo del gráfico y del papel (púrúra intenso)
    plot_bgcolor='#ebe0ff',
    paper_bgcolor='#ebe0ff'
)

fig.show(renderer='browser')




























