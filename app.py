import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime

st.set_page_config(
    page_title="Daily Free LLM Landscape",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────
# Data loading
# ──────────────────────────────────────────────
@st.cache_data(ttl=3600)
def load_data():
    parquet_path = Path("data/daily_llm_landscape.parquet")
    if not parquet_path.exists():
        return pd.DataFrame()
    df = pd.read_parquet(parquet_path)
    # Normalize date column
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

df = load_data()

if df.empty:
    st.warning("⚠️ Nenhum dado encontrado. Execute o cron job ou coloque `daily_llm_landscape.parquet` em `data/`.")
    st.stop()

# ──────────────────────────────────────────────
# Sidebar filters
# ──────────────────────────────────────────────
st.sidebar.header("🔍 Filtros")

# Date range
dates = sorted(df["date"].unique())
default_start = dates[0] if dates else None
default_end = dates[-1] if dates else None
date_range = st.sidebar.date_input(
    "Período",
    value=(default_start, default_end),
    min_value=dates[0] if dates else None,
    max_value=dates[-1] if dates else None,
)

# Category filter
categories = ["Todas"] + sorted(df["category"].dropna().unique().tolist())
cat_sel = st.sidebar.selectbox("Categoria", categories)

# Provider filter
providers = ["Todos"] + sorted(df["provider"].dropna().unique().tolist())
prov_sel = st.sidebar.selectbox("Provedor", providers)

# Context window filter (numeric)
if "context_window" in df.columns:
    ctx_min, ctx_max = int(df["context_window"].min()), int(df["context_window"].max())
    ctx_range = st.sidebar.slider("Context Window (tokens)", ctx_min, ctx_max, (ctx_min, ctx_max))
else:
    ctx_range = None

# Free tier only?
free_only = st.sidebar.checkbox("Apenas free tier confirmado", value=True)

# ──────────────────────────────────────────────
# Apply filters
# ──────────────────────────────────────────────
mask = pd.Series(True, index=df.index)

if len(date_range) == 2:
    mask &= (df["date"] >= date_range[0]) & (df["date"] <= date_range[1])

if cat_sel != "Todas":
    mask &= df["category"] == cat_sel

if prov_sel != "Todos":
    mask &= df["provider"] == prov_sel

if ctx_range and "context_window" in df.columns:
    mask &= df["context_window"].between(ctx_range[0], ctx_range[1])

if free_only and "free_tier" in df.columns:
    mask &= df["free_tier"] == True

filtered = df[mask].copy()

# ──────────────────────────────────────────────
# Header / KPIs
# ──────────────────────────────────────────────
st.title("🤖 Daily Free LLM Landscape Dashboard")
st.caption(f"Atualizado: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Registros: {len(filtered):,} / {len(df):,}")

col1, col2, col3, col4 = st.columns(4)
col1.metric("Modelos únicos", filtered["model"].nunique() if "model" in filtered else 0)
col2.metric("Provedores", filtered["provider"].nunique() if "provider" in filtered else 0)
col3.metric("Categorias", filtered["category"].nunique() if "category" in filtered else 0)
col4.metric("Dias cobertos", filtered["date"].nunique() if "date" in filtered else 0)

# ──────────────────────────────────────────────
# Tabs
# ──────────────────────────────────────────────
tab_recommendations, tab_table, tab_charts, tab_trends, tab_export = st.tabs([
    "🎯 Recomendações", "📋 Tabela", "📊 Gráficos", "📈 Tendências", "⬇️ Exportar"
])

# ──────────────────────────────────────────────
# Tab 0: Recomendações de Configuração
# ──────────────────────────────────────────────
with tab_recommendations:
    st.subheader("🎯 Recomendações de Configuração (do relatório diário)")

    st.markdown("---")

    # Modelos para ADICIONAR
    st.markdown("### ✅ Modelos para ADICIONAR nos workflows")
    add_models = [
        ("particle-ai/particle-1:free", "coding agent especializado (novo Oct 28), base DeepSeek V4.1 Flash"),
        ("recursive/flint-v1.0:free", "coding agent leve 40B MoE (novo Oct 21)"),
        ("inclusionai/ling-3.2-flash:free", "reasoning híbrido 1M context, thinking mode toggleável (novo Nov 13)"),
        ("baidu/ernie-5.5-flash-preview:free", "top intelligence free (31.0), 1M context (novo Nov 10)"),
    ]
    for model, desc in add_models:
        st.markdown(f"**1.** `{model}` — {desc}")

    st.markdown("---")

    # Modelos para REMOVER
    st.markdown("### ❌ Modelos para REMOVER/DEPRECAR")
    remove_models = [
        ("inclusionai/ling-3.2-flash:free", "REMOVIDO do OpenRouter (tornou-se paid $0.30/$0.90 por 1M tokens em 2026-12-01)"),
        ("dots-studio/dots-3-note-preview:free", "removido (expiração 31 Dec 2026)"),
        ("thinkingmachines/inkling:free / inkling-small:free", "tornaram-se paid"),
        ("cohere/north-mini-code:free", "removido do OpenRouter"),
    ]
    for model, desc in remove_models:
        st.markdown(f"• `{model}` — {desc}")

    st.markdown("---")

    # Fallbacks Recomendados
    st.markdown("### 🔄 Fallbacks Recomendados (cadeia de prioridade)")
    fallbacks = {
        "Código": "Nemotron 3.5 Super VL → Particle-1 → Flint → gpt-oss-120b (Groq) → Qwen3.8-27B (Groq) → Gemma 4 31B",
        "Raciocínio": "Nemotron 3 Ultra → Nemotron 3.5 Super VL → ERNIE 5.5 Flash → gpt-oss-120b → Ling 3.2 Flash",
        "Decisões": "Decider v1.3 → Decider Flash → Nemotron 3.5 Super VL → Nemotron 3 Ultra",
        "Contexto Longo": "ERNIE 5.5 Flash → Nemotron 3.5 Super VL → Nemotron 3 Ultra → Particle-1 → Ling 3.2 Flash",
    }
    for cat, chain in fallbacks.items():
        st.markdown(f"**{cat}:** {chain}")

    st.markdown("---")

    # Alertas
    st.markdown("### ⚠️ Alertas")
    alerts = [
        ("OpenRouter", "ling-3.2-flash:free removido (paid agora) — atualizar configs que usavam", "warning"),
        ("OpenRouter", "Limite 50 req/dia (ou 1K após $10 créditos) — não serve para produção", "warning"),
        ("Groq", "qwen3.8-27b marcado como \"preview\" — pode ser aposentado sem aviso", "warning"),
        ("Fireworks", "Apenas $1 crédito inicial — não é tier free recorrente", "warning"),
        ("Together AI", "Sem free tier — requer $15 mínimo", "warning"),
        ("Novo líder", "baidu/ernie-5.5-flash-preview:free Intelligence Index 31.0 supera Nemotron 3.5 Super VL (14.0)", "success"),
    ]
    for source, msg, level in alerts:
        if level == "warning":
            st.warning(f"**{source}:** {msg}")
        elif level == "success":
            st.success(f"**{source}:** {msg}")

# ──────────────────────────────────────────────
# Tab 1: Tabela interativa
# ──────────────────────────────────────────────
with tab_table:
    st.subheader("Modelos filtrados")
    display_cols = [
        c for c in [
            "date", "category", "model", "provider", "context_window",
            "benchmark", "reasoning_type", "free_limits", "best_for",
            "free_tier", "source_url"
        ] if c in filtered.columns
    ]
    st.dataframe(
        filtered[display_cols].sort_values(["date", "category", "model"], ascending=[False, True, True]),
        use_container_width=True,
        hide_index=True,
        column_config={
            "source_url": st.column_config.LinkColumn("Fonte"),
            "context_window": st.column_config.NumberColumn("Context Window", format="%,d"),
        }
    )

# ──────────────────────────────────────────────
# Tab 2: Gráficos
# ──────────────────────────────────────────────
with tab_charts:
    col_a, col_b = st.columns(2)

    # Models per category
    with col_a:
        if "category" in filtered.columns:
            cat_counts = filtered["category"].value_counts().reset_index()
            cat_counts.columns = ["Categoria", "Modelos"]
            fig = px.bar(cat_counts, x="Categoria", y="Modelos", title="Modelos por Categoria", color="Categoria")
            st.plotly_chart(fig, use_container_width=True)

    # Models per provider
    with col_b:
        if "provider" in filtered.columns:
            prov_counts = filtered["provider"].value_counts().reset_index()
            prov_counts.columns = ["Provedor", "Modelos"]
            fig = px.pie(prov_counts, names="Provedor", values="Modelos", title="Distribuição por Provedor")
            st.plotly_chart(fig, use_container_width=True)

    # Context window distribution
    if "context_window" in filtered.columns:
        st.subheader("Distribuição de Context Window")
        fig = px.histogram(filtered, x="context_window", nbins=20, color="category",
                           title="Context Window (tokens) por Categoria")
        st.plotly_chart(fig, use_container_width=True)

    # Benchmark scatter (if benchmark column exists and is numeric)
    if "benchmark" in filtered.columns:
        try:
            filtered["bench_num"] = pd.to_numeric(filtered["benchmark"].astype(str).str.extract(r"(\d+\.?\d*)")[0])
            if filtered["bench_num"].notna().any():
                st.subheader("Benchmark vs Context Window")
                fig = px.scatter(filtered.dropna(subset=["bench_num"]),
                                 x="context_window", y="bench_num", color="category",
                                 hover_data=["model", "provider"],
                                 title="Benchmark (extraído) vs Context Window")
                st.plotly_chart(fig, use_container_width=True)
        except Exception:
            pass

# ──────────────────────────────────────────────
# Tab 3: Tendências temporais
# ──────────────────────────────────────────────
with tab_trends:
    if "date" in filtered.columns and len(filtered["date"].unique()) > 1:
        st.subheader("Evolução diária")

        # Models count per day
        daily = filtered.groupby("date").agg(
            modelos=("model", "nunique"),
            provedores=("provider", "nunique"),
            categorias=("category", "nunique"),
        ).reset_index()

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=daily["date"], y=daily["modelos"], name="Modelos", mode="lines+markers"))
        fig.add_trace(go.Scatter(x=daily["date"], y=daily["provedores"], name="Provedores", mode="lines+markers", yaxis="y2"))
        fig.update_layout(
            title="Modelos e Provedores por Dia",
            yaxis=dict(title="Modelos"),
            yaxis2=dict(title="Provedores", overlaying="y", side="right"),
            hovermode="x unified"
        )
        st.plotly_chart(fig, use_container_width=True)

        # Category trends
        cat_daily = filtered.groupby(["date", "category"]).size().reset_index(name="count")
        fig = px.area(cat_daily, x="date", y="count", color="category",
                      title="Modelos por Categoria ao Longo do Tempo")
        st.plotly_chart(fig, use_container_width=True)

        # Top models by frequency (appear in most days)
        model_freq = filtered.groupby("model")["date"].nunique().reset_index(name="dias_presentes")
        model_freq = model_freq.sort_values("dias_presentes", ascending=False).head(15)
        fig = px.bar(model_freq, x="model", y="dias_presentes", title="Top 15 Modelos Mais Frequentes (dias presentes)")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Precisa de pelo menos 2 dias de dados para mostrar tendências.")

# ──────────────────────────────────────────────
# Tab 4: Export
# ──────────────────────────────────────────────
with tab_export:
    st.subheader("Download dos dados filtrados")
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Baixar CSV",
        csv,
        f"llm_landscape_{datetime.now().strftime('%Y%m%d')}.csv",
        "text/csv",
        use_container_width=True
    )

    parquet_bytes = filtered.to_parquet(index=False)
    st.download_button(
        "⬇️ Baixar Parquet",
        parquet_bytes,
        f"llm_landscape_{datetime.now().strftime('%Y%m%d')}.parquet",
        "application/octet-stream",
        use_container_width=True
    )

    st.divider()
    st.caption("Dados fonte: `data/daily_llm_landscape.parquet` (append-only diário do cron job)")

# ──────────────────────────────────────────────
# Footer
# ──────────────────────────────────────────────
st.markdown("---")
st.caption("🔄 Atualiza automaticamente quando o cron job comita novo Parquet | "
           "[Streamlit Cloud](https://streamlit.io/cloud) | "
           "Dados: HuggingFace, OpenRouter, Groq, Together AI, Fireworks AI, freellmapi, LMSYS, Artificial Analysis")