;;import dash
from dash import dcc, html
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import re

# Leitura do arquivo 'ecommerce_estatistica.csv'
# Certifique-se de que o arquivo está no mesmo diretório do seu script
try:
    df = pd.read_csv('C:/users/JONAT/Documents/py/ecommerce_estatistica.csv')
except FileNotFoundError:
    print("Erro: O arquivo 'ecommerce_estatistica.csv' não foi encontrado.")
    print("Certifique-se de que o arquivo está na mesma pasta que o script.")
    exit()

# ---- Limpeza e Pré-processamento dos Dados ----
# Usando expressões regulares para extrair apenas os dígitos da coluna 'Qtd_Vendidos'
# Isso remove '+', 'mil', e quaisquer outros caracteres não numéricos
df['Qtd_Vendidos'] = df['Qtd_Vendidos'].astype(str).apply(lambda x: re.sub(r'\D', '', x))
df['Qtd_Vendidos'] = df['Qtd_Vendidos'].replace('', 0).astype(float)


# ---- Criação dos gráficos com Plotly Express ----

# Histograma de Preços
fig_hist = px.histogram(
    df,
    x='Preço',
    nbins=30,
    marginal='rug',
    title='Distribuição de Preços dos Produtos',
    labels={'Preço': 'Preço (R$)'},
    color_discrete_sequence=['#008080']
)

# Gráfico de Dispersão (Preço vs. Nota)
fig_scatter = px.scatter(
    df,
    x='Preço',
    y='Nota',
    title='Relação entre Preço e Nota dos Produtos',
    labels={'Preço': 'Preço (R$)', 'Nota': 'Nota (Avaliação)'},
    color_discrete_sequence=['#4682B4']
)

# Mapa de Calor da Correlação
corr_matrix = df.corr(numeric_only=True)
fig_heatmap = px.imshow(
    corr_matrix,
    text_auto=True,
    title='Mapa de Calor da Matriz de Correlação',
    color_continuous_scale='RdBu_r'
)

# Gráfico de Barras (Média de Vendidos por Gênero)
fig_bar = px.bar(
    df.groupby('Gênero')['Qtd_Vendidos'].mean().reset_index(),
    x='Gênero',
    y='Qtd_Vendidos',
    title='Média de Quantidade de Produtos Vendidos por Gênero',
    labels={'Qtd_Vendidos': 'Média de Itens Vendidos', 'Gênero': 'Gênero'},
    color='Gênero',
    color_discrete_sequence=px.colors.qualitative.Pastel
)

# Gráfico de Pizza (Distribuição por Temporada)
temporada_counts = df['Temporada'].value_counts().reset_index()
temporada_counts.columns = ['Temporada', 'count']
fig_pie = px.pie(
    temporada_counts,
    values='count',
    names='Temporada',
    title='Distribuição de Produtos por Temporada'
)

# Gráfico de Densidade (Notas)
fig_density = go.Figure(data=go.Histogram(
    x=df['Nota'],
    histnorm='density',
    name='Densidade'
))
fig_density.update_layout(
    title_text='Estimativa de Densidade de Probabilidade das Notas',
    xaxis_title_text='Nota',
    yaxis_title_text='Densidade'
)

# Gráfico de Regressão (N_Avaliações vs. Nota)
fig_reg = px.scatter(
    df,
    x='N_Avaliações',
    y='Nota',
    trendline='ols',
    title='Relação de Regressão entre Avaliações e Nota',
    labels={'N_Avaliações': 'Número de Avaliações', 'Nota': 'Nota do Produto'},
    color_discrete_sequence=['#B22222']
)

# Inicializa o aplicativo Dash
app = dash.Dash(__name__)

# Layout da aplicação
app.layout = html.Div(children=[
    html.H1(children='Análise de Dados de E-commerce', style={'textAlign': 'center'}),
    html.H3(children='Painel Interativo para Visualização de Métricas Chave', style={'textAlign': 'center'}),
    html.Hr(),

    html.Div(children=[
        dcc.Graph(id='histograma', figure=fig_hist, style={'width': '50%'}),
        dcc.Graph(id='dispersao', figure=fig_scatter, style={'width': '50%'})
    ], style={'display': 'flex', 'flexDirection': 'row', 'flexWrap': 'wrap', 'justifyContent': 'center'}),

    html.Div(children=[
        dcc.Graph(id='mapa-calor', figure=fig_heatmap, style={'width': '50%'}),
        dcc.Graph(id='barras', figure=fig_bar, style={'width': '50%'})
    ], style={'display': 'flex', 'flexDirection': 'row', 'flexWrap': 'wrap', 'justifyContent': 'center'}),

    html.Div(children=[
        dcc.Graph(id='pizza', figure=fig_pie, style={'width': '50%'}),
        dcc.Graph(id='regressao', figure=fig_reg, style={'width': '50%'})
    ], style={'display': 'flex', 'flexDirection': 'row', 'flexWrap': 'wrap', 'justifyContent': 'center'}),
])

if __name__ == '__main__':
    app.run(debug=True)
