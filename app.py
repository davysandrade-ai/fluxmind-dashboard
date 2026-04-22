import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")

# =========================
# CSS - DARK MODE + UI
# =========================
st.markdown("""
<style>
/* Remove padding padrão */
.block-container {
    padding-top: 1rem;
    padding-bottom: 1rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Cards */
.card {
    background: rgba(255,255,255,0.05);
    padding: 20px;
    border-radius: 12px;
    text-align: center;
}

/* Texto principal */
.metric {
    font-size: 28px;
    font-weight: bold;
}

/* Label */
.label {
    font-size: 14px;
    opacity: 0.7;
}

/* Log IA */
.log-box {
    background: rgba(255,255,255,0.05);
    padding: 15px;
    border-radius: 10px;
    font-family: monospace;
}

/* Painel ação */
.action-box {
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
}

/* Cores ação */
.green {
    color: #00FF9C;
}

.red {
    color: #FF4B4B;
}

.orange {
    color: #FFA500;
}
</style>
""", unsafe_allow_html=True)


# =========================
# CACHE DE DADOS
# =========================
@st.cache_data
def load_data():
    # Ajuste aqui pro seu source real (Sheets, CSV, etc)
    df_flux = pd.read_csv("fluxmind.csv")
    df_daily = pd.read_csv("dados_diarios.csv")

    df_daily["DATE"] = pd.to_datetime(df_daily["DATE"])

    return df_flux, df_daily


df_flux, df_daily = load_data()

# =========================
# MÉTRICAS
# =========================

roas_7d = df_flux["ROAS_7D"].iloc[-1]

roas_3d = df_daily["ROAS_1D"].tail(3).mean()

roas_today = df_daily["ROAS_1D"].iloc[-1]


col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="card">
        <div class="label">ROAS 7D</div>
        <div class="metric">{roas_7d:.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="card">
        <div class="label">ROAS 3D</div>
        <div class="metric">{roas_3d:.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="card">
        <div class="label">ROAS Diário</div>
        <div class="metric">{roas_today:.2f}</div>
    </div>
    """, unsafe_allow_html=True)


# =========================
# GRÁFICO
# =========================

st.markdown("### Evolução de Performance")

chart_df = df_daily.set_index("DATE")[["PRIMARY_CONVERSIONS", "ROAS_1D"]]

st.line_chart(
    chart_df,
    use_container_width=True
)


# =========================
# LOG IA
# =========================

st.markdown("### Log de Decisão da IA")

motivo = df_flux["GPT_MOTIVO"].iloc[-1]

st.markdown(f"""
<div class="log-box">
{motivo}
</div>
""", unsafe_allow_html=True)


# =========================
# PAINEL DE AÇÃO
# =========================

acao = df_flux["ACAO"].iloc[-1]
budget = df_flux["DAILY_BUDGET_NEW"].iloc[-1]

# Cor dinâmica
if acao == "AUMENTAR":
    cor = "green"
elif acao == "REDUZIR":
    cor = "orange"
else:
    cor = "red"

st.markdown("### Ação Atual")

st.markdown(f"""
<div class="action-box {cor}">
AÇÃO ATUAL: {acao}
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="card">
    <div class="label">Novo Orçamento</div>
    <div class="metric">R$ {budget:,.2f}</div>
</div>
""", unsafe_allow_html=True)
