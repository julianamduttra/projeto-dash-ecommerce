import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

# 1. Inicializar a aplicação Dash
app = dash.Dash(__name__)

# 2. Carregar os dados usando o caminho completo do seu computador
caminho = r'C:\Users\julia\OneDrive\Documentos\Arq. Juliana\Estudos\Analista de Dados - EBAC\MODULO V\ecommerce_estatistica.csv'
df = pd.read_csv(caminho)
df.columns = df.columns.str.strip() # Limpeza de segurança

# 3. Construir os Gráficos Interativos com Plotly Express
# Gráfico 1: Histograma de Preços
fig_hist = px.histogram(df, x='Preço', nbins=20, title='Distribuição de Preços das Vendas',
                        color_discrete_sequence=['royalblue'], labels={'Preço': 'Faixa de Preço (R$)'})

# Gráfico 2: Dispersão (Preço vs Nota)
fig_scatter = px.scatter(df, x='Preço', y='Nota', title='Relação entre Preço e Nota do Produto',
                         color_discrete_sequence=['darkorange'], opacity=0.7)

# Gráfico 3: Mapa de Calor (Correlação)
df_num = df.select_dtypes(include=['float64', 'int64']).drop(columns=['Unnamed: 0'], errors='ignore')
fig_heatmap = px.imshow(df_num.corr(), text_auto='.2f', color_continuous_scale='RdBu',
                        title='Mapa de Calor de Correlações Numéricas')

# Gráfico 4: Gráfico de Barras (Gênero)
df_genero = df['Gênero'].value_counts().reset_index()
df_genero.columns = ['Gênero', 'Quantidade']
fig_bar = px.bar(df_genero, x='Gênero', y='Quantidade', title='Quantidade de Vendas por Gênero',
                 color='Gênero', color_discrete_sequence=px.colors.qualitative.Pastel)

# Gráfico 5: Gráfico de Pizza/Rosca (Temporada)
df_temp = df['Temporada'].value_counts().reset_index()
df_temp.columns = ['Temporada', 'Quantidade']
fig_pie = px.pie(df_temp, values='Quantidade', names='Temporada', title='Proporção de Vendas por Temporada',
                 color_discrete_sequence=px.colors.qualitative.Set3, hole=0.4)

# Gráfico 6: Densidade das Notas
fig_density = px.histogram(df, x='Nota', histnorm='probability density', title='Densidade das Avaliações (Notas)',
                           color_discrete_sequence=['purple'])

# Gráfico 7: Tendência de Regressão Linear
fig_reg = px.scatter(df, x='Preço', y='Nota', trendline='ols', title='Linha de Tendência: Preço vs Nota',
                     trendline_color_override='red', opacity=0.4)


# 4. Desenhar o Layout do Dashboard (Visual da Página Web)
app.layout = html.Div(style={'fontFamily': 'Arial, sans-serif', 'padding': '30px', 'backgroundColor': '#f8fafc'}, children=[
    
    html.H1("Dashboard Interativo - Projeto Analytics E-commerce", 
            style={'textAlign': 'center', 'color': '#1a202c', 'marginBottom': '10px', 'fontWeight': 'bold'}),
    html.P("Visualize e explore os indicadores estatísticos de vendas de forma dinâmica.",
           style={'textAlign': 'center', 'color': '#718096', 'fontSize': '16px', 'marginBottom': '40px'}),
    
    html.Div(style={'display': 'flex', 'justifyContent': 'space-between', 'marginBottom': '25px'}, children=[
        html.Div([dcc.Graph(figure=fig_hist)], style={'width': '49%', 'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 4px 6px -1px rgba(0,0,0,0.1)'}),
        html.Div([dcc.Graph(figure=fig_scatter)], style={'width': '49%', 'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 4px 6px -1px rgba(0,0,0,0.1)'}),
    ]),
    
    html.Div(style={'marginBottom': '25px', 'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 4px 6px -1px rgba(0,0,0,0.1)'}, children=[
        dcc.Graph(figure=fig_heatmap)
    ]),
    
    html.Div(style={'display': 'flex', 'justifyContent': 'space-between', 'marginBottom': '25px'}, children=[
        html.Div([dcc.Graph(figure=fig_bar)], style={'width': '49%', 'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 4px 6px -1px rgba(0,0,0,0.1)'}),
        html.Div([dcc.Graph(figure=fig_pie)], style={'width': '49%', 'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 4px 6px -1px rgba(0,0,0,0.1)'}),
    ]),
    
    html.Div(style={'display': 'flex', 'justifyContent': 'space-between'}, children=[
        html.Div([dcc.Graph(figure=fig_density)], style={'width': '49%', 'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 4px 6px -1px rgba(0,0,0,0.1)'}),
        html.Div([dcc.Graph(figure=fig_reg)], style={'width': '49%', 'backgroundColor': 'white', 'padding': '15px', 'borderRadius': '8px', 'boxShadow': '0 4px 6px -1px rgba(0,0,0,0.1)'}),
    ]),
])

# 5. Executar o servidor local
if __name__ == '__main__':
    app.run(debug=True)