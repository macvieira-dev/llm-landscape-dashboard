import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from datetime import datetime

st.set_page_config(
    page_title="LLM Landscape + Olud Pulse Dashboard",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ──────────────────────────────────────────────
# Data loading (multiple Parquet sources)
# ──────────────────────────────────────────────
@st.cache_data(ttl=3600)
def load_daily_llm():
    parquet_path = Path("data/daily_llm_landscape.parquet")
    if not parquet_path.exists():
        return pd.DataFrame()
    df = pd.read_parquet(parquet_path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

@st.cache_data(ttl=3600)
def load_olud_pulse():
    parquet_path = Path("data/olud_pulse_weekly.parquet")
    if not parquet_path.exists():
        return pd.DataFrame()
    df = pd.read_parquet(parquet_path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

@st.cache_data(ttl=3600)
def load_olud_latest():
    parquet_path = Path("data/olud_latest_daily.parquet")
    if not parquet_path.exists():
        return pd.DataFrame()
    df = pd.read_parquet(parquet_path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

@st.cache_data(ttl=3600)
def load_olud_emerging():
    parquet_path = Path("data/olud_emerging_daily.parquet")
    if not parquet_path.exists():
        return pd.DataFrame()
    df = pd.read_parquet(parquet_path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

@st.cache_data(ttl=3600)
def load_olud_pricing():
    parquet_path = Path("data/olud_pricing_history.parquet")
    if not parquet_path.exists():
        return pd.DataFrame()
    df = pd.read_parquet(parquet_path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

@st.cache_data(ttl=3600)
def load_olud_alternatives():
    parquet_path = Path("data/olud_alternatives.parquet")
    if not parquet_path.exists():
        return pd.DataFrame()
    df = pd.read_parquet(parquet_path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
    return df

# Load all datasets
df_daily = load_daily_llm()
df_pulse = load_olud_pulse()
df_latest = load_olud_latest()
df_emerging = load_olud_emerging()
df_pricing = load_olud_pricing()
df_alternatives = load_olud_alternatives()

# Combine for unified view (optional)
all_dfs = [df for df in [df_daily, df_pulse, df_latest, df_emerging, df_pricing, df_alternatives] if not df.empty]
if all_dfs:
    df = pd.concat(all_dfs, ignore_index=True, sort=False)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"]).dt.date
else:
    df = pd.DataFrame()

if df.empty:
    st.warning("⚠️ Nenhum dado encontrado. Execute os cron jobs ou coloque arquivos Parquet em `data/`.")
    st.info("Arquivos esperados: `daily_llm_landscape.parquet`, `olud_pulse_weekly.parquet`, `olud_latest_daily.parquet`, `olud_emerging_daily.parquet`, `olud_pricing_history.parquet`, `olud_alternatives.parquet`")
    st.stop()

# ──────────────────────────────────────────────
# Sidebar filters
# ──────────────────────────────────────────────
st.sidebar.header("🔍 Filtros Globais")

# Dataset selector
dataset_options = ["Todos (combinado)"]
if not df_daily.empty: dataset_options.append("Daily LLM Landscape")
if not df_pulse.empty: dataset_options.append("Olud Pulse Weekly")
if not df_latest.empty: dataset_options.append("Olud Latest Daily")
if not df_emerging.empty: dataset_options.append("Olud Emerging")
if not df_pricing.empty: dataset_options.append("Olud Pricing History")
if not df_alternatives.empty: dataset_options.append("Olud Alternatives")
dataset_sel = st.sidebar.selectbox("Dataset", dataset_options)

# Filter to selected dataset
if dataset_sel == "Daily LLM Landscape":
    work_df = df_daily.copy()
elif dataset_sel == "Olud Pulse Weekly":
    work_df = df_pulse.copy()
elif dataset_sel == "Olud Latest Daily":
    work_df = df_latest.copy()
elif dataset_sel == "Olud Emerging":
    work_df = df_emerging.copy()
elif dataset_sel == "Olud Pricing History":
    work_df = df_pricing.copy()
elif dataset_sel == "Olud Alternatives":
    work_df = df_alternatives.copy()
else:
    work_df = df.copy()

# Date range
dates = sorted(work_df["date"].unique()) if "date" in work_df.columns else []
default_start = dates[0] if dates else None
default_end = dates[-1] if dates else None
date_range = st.sidebar.date_input(
    "Período",
    value=(default_start, default_end) if dates else None,
    min_value=dates[0] if dates else None,
    max_value=dates[-1] if dates else None,
)

# Category filter
if "category" in work_df.columns:
    categories = ["Todas"] + sorted(work_df["category"].dropna().unique().tolist())
    cat_sel = st.sidebar.selectbox("Categoria", categories)
else:
    cat_sel = "Todas"

# Provider filter
if "provider" in work_df.columns:
    providers = ["Todos"] + sorted(work_df["provider"].dropna().unique().tolist())
    prov_sel = st.sidebar.selectbox("Provedor/Criador", providers)
else:
    prov_sel = "Todos"

# Entity type filter (NEW)
if "entity_type" in work_df.columns:
    entity_types = ["Todos"] + sorted(work_df["entity_type"].dropna().unique().tolist())
    entity_sel = st.sidebar.selectbox("Tipo de Entidade", entity_types)
else:
    entity_sel = "Todos"

# Context window filter (numeric)
if "context_window" in work_df.columns:
    ctx_min, ctx_max = int(work_df["context_window"].min()), int(work_df["context_window"].max())
    ctx_range = st.sidebar.slider("Context Window (tokens)", ctx_min, ctx_max, (ctx_min, ctx_max))
else:
    ctx_range = None

# Intelligence Index filter (NEW)
if "intelligence_idx" in work_df.columns:
    idx_min, idx_max = float(work_df["intelligence_idx"].min()), float(work_df["intelligence_idx"].max())
    if pd.notna(idx_min) and pd.notna(idx_max) and idx_min != idx_max:
        idx_range = st.sidebar.slider("Intelligence Index", idx_min, idx_max, (idx_min, idx_max))
    else:
        idx_range = None
else:
    idx_range = None

# Olud Ratio filter (NEW)
if "olud_ratio" in work_df.columns:
    ratio_min, ratio_max = float(work_df["olud_ratio"].min()), float(work_df["olud_ratio"].max())
    if pd.notna(ratio_min) and pd.notna(ratio_max) and ratio_min != ratio_max:
        ratio_range = st.sidebar.slider("Olud Ratio (Intelligence/$)", ratio_min, ratio_max, (ratio_min, ratio_max))
    else:
        ratio_range = None
else:
    ratio_range = None

# Health Score filter (NEW)
if "health_score" in work_df.columns:
    health_min, health_max = int(work_df["health_score"].min()), int(work_df["health_score"].max())
    if health_min != health_max:
        health_range = st.sidebar.slider("Health Score", health_min, health_max, (health_min, health_max))
    else:
        health_range = None
else:
    health_range = None

# Free tier only?
free_only = st.sidebar.checkbox("Apenas free tier / open-source confirmado", value=True)

# ──────────────────────────────────────────────
# Apply filters
# ──────────────────────────────────────────────
mask = pd.Series(True, index=work_df.index)

if len(date_range) == 2:
    mask &= (work_df["date"] >= date_range[0]) & (work_df["date"] <= date_range[1])

if cat_sel != "Todas" and "category" in work_df.columns:
    mask &= work_df["category"] == cat_sel

if prov_sel != "Todos" and "provider" in work_df.columns:
    mask &= work_df["provider"] == prov_sel

if entity_sel != "Todos" and "entity_type" in work_df.columns:
    mask &= work_df["entity_type"] == entity_sel

if ctx_range and "context_window" in work_df.columns:
    mask &= work_df["context_window"].between(ctx_range[0], ctx_range[1])

if idx_range and "intelligence_idx" in work_df.columns:
    mask &= work_df["intelligence_idx"].between(idx_range[0], idx_range[1])

if ratio_range and "olud_ratio" in work_df.columns:
    mask &= work_df["olud_ratio"].between(ratio_range[0], ratio_range[1])

if health_range and "health_score" in work_df.columns:
    mask &= work_df["health_score"].between(health_range[0], health_range[1])

if free_only and "free_tier" in work_df.columns:
    mask &= work_df["free_tier"] == True

filtered = work_df[mask].copy()

# ──────────────────────────────────────────────
# Header / KPIs
# ──────────────────────────────────────────────
st.title("🤖 LLM Landscape + Olud Pulse Dashboard")
st.caption(f"Atualizado: {datetime.now().strftime('%Y-%m-%d %H:%M')} | Dataset: {dataset_sel} | Registros: {len(filtered):,} / {len(work_df):,}")

col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Entidades únicas", filtered["model"].nunique() if "model" in filtered else 0)
col2.metric("Provedores/Criadores", filtered["provider"].nunique() if "provider" in filtered else 0)
col3.metric("Categorias", filtered["category"].nunique() if "category" in filtered else 0)
col4.metric("Dias/Semanas cobertos", filtered["date"].nunique() if "date" in filtered else 0)
col5.metric("Tipos de entidade", filtered["entity_type"].nunique() if "entity_type" in filtered else 0)

# ──────────────────────────────────────────────
# Tabs
# ──────────────────────────────────────────────
tab_pulse, tab_daily, tab_alternatives, tab_emerging, tab_pricing, tab_recommendations, tab_table, tab_charts, tab_trends, tab_export = st.tabs([
    "📊 Olud Pulse Weekly", "📅 Daily LLM", "🔄 Alternativas Open-Source", "🚀 Emergentes", "💰 Preços & Olud Ratio", "🎯 Recomendações", "📋 Tabela", "📊 Gráficos", "📈 Tendências", "⬇️ Exportar"
])

# ──────────────────────────────────────────────
# Tab 0: Olud Pulse Weekly Report
# ──────────────────────────────────────────────
with tab_pulse:
    if df_pulse.empty:
        st.info("📭 Nenhum dado do Olud Pulse Weekly ainda. O cron job roda toda segunda-feira 07:00 BRT.")
    else:
        st.subheader("📊 Olud Pulse — Relatórios Semanais")
        
        # Olud Index Summary (latest week)
        index_rows = df_pulse[df_pulse["category"] == "Index_Resumo"] if "category" in df_pulse.columns else pd.DataFrame()
        if not index_rows.empty:
            latest = index_rows.sort_values("date", ascending=False).iloc[0]
            col1, col2, col3, col4, col5 = st.columns(5)
            col1.metric("Olud Index", f"{latest.get('olud_index', '—'):.0f}" if pd.notna(latest.get('olud_index')) else "—")
            col2.metric("Momentum", f"{latest.get('momentum_score', '—'):.0f}" if pd.notna(latest.get('momentum_score')) else "—")
            col3.metric("Shipping", f"{latest.get('shipping_score', '—'):.0f}" if pd.notna(latest.get('shipping_score')) else "—")
            col4.metric("Discovery", f"{latest.get('discovery_score', '—'):.0f}" if pd.notna(latest.get('discovery_score')) else "—")
            col5.metric("Health", f"{latest.get('health_component_score', '—'):.0f}" if pd.notna(latest.get('health_component_score')) else "—")
            st.caption(f"Semana: {latest.get('week_iso', '—')} | Baseline 100 = ritmo normal do ecossistema")
        
        # Top Projects Growth
        growth = df_pulse[df_pulse["category"] == "Projeto_Growth"] if "category" in df_pulse.columns else pd.DataFrame()
        if not growth.empty:
            st.subheader("🏆 Top Projetos por Crescimento (★/7d)")
            display_cols = [c for c in ["date", "week_iso", "model", "provider", "stars_7d", "stars_total", "health_score", "health_label", "best_for", "source_url"] if c in growth.columns]
            st.dataframe(
                growth[display_cols].sort_values("stars_7d", ascending=False).head(15),
                use_container_width=True, hide_index=True,
                column_config={"source_url": st.column_config.LinkColumn("Link"), "stars_7d": st.column_config.NumberColumn("★/7d", format="%,d")}
            )
        
        # New Models This Week
        new_models = df_pulse[df_pulse["category"] == "Novo_Modelo"] if "category" in df_pulse.columns else pd.DataFrame()
        if not new_models.empty:
            st.subheader("🧠 Novos Modelos da Semana")
            display_cols = [c for c in ["date", "week_iso", "model", "provider", "intelligence_idx", "price_output_1m", "context_window", "free_tier", "source_url"] if c in new_models.columns]
            st.dataframe(
                new_models[display_cols].sort_values("intelligence_idx", ascending=False),
                use_container_width=True, hide_index=True,
                column_config={"source_url": st.column_config.LinkColumn("Link"), "intelligence_idx": st.column_config.NumberColumn("Intelligence", format="%.1f")}
            )
        
        # Price Changes
        price_changes = df_pulse[df_pulse["category"] == "Mudanca_Preco"] if "category" in df_pulse.columns else pd.DataFrame()
        if not price_changes.empty:
            st.subheader("💰 Movimentos de Preço Significativos")
            display_cols = [c for c in ["date", "week_iso", "model", "provider", "price_input_1m", "price_output_1m", "price_blended_1m", "olud_ratio", "intelligence_idx", "reasoning_type", "source_url"] if c in price_changes.columns]
            st.dataframe(
                price_changes[display_cols].sort_values("date", ascending=False),
                use_container_width=True, hide_index=True,
                column_config={"source_url": st.column_config.LinkColumn("Link"), "olud_ratio": st.column_config.NumberColumn("Olud Ratio", format="%.2f")}
            )
        
        # Health Alerts
        health_alerts = df_pulse[df_pulse["category"] == "Alerta_Health"] if "category" in df_pulse.columns else pd.DataFrame()
        if not health_alerts.empty:
            st.subheader("⚠️ Alertas de Saúde (Projetos em Risco)")
            display_cols = [c for c in ["date", "week_iso", "model", "health_score", "health_label", "reasoning_type", "best_for", "source_url"] if c in health_alerts.columns]
            st.dataframe(
                health_alerts[display_cols].sort_values("health_score"),
                use_container_width=True, hide_index=True,
                column_config={"source_url": st.column_config.LinkColumn("Link")}
            )

# ──────────────────────────────────────────────
# Tab 1: Daily LLM Landscape
# ──────────────────────────────────────────────
with tab_daily:
    if df_daily.empty:
        st.info("📭 Nenhum dado do Daily LLM Landscape ainda. O cron job roda todo dia 07:00 BRT.")
    else:
        daily_filtered = filtered[filtered.get("entity_type", "model") == "model"] if "entity_type" in filtered.columns else filtered
        
        st.subheader("📅 Daily Free LLM Landscape")
        
        # Category tabs within daily
        cat_tabs_list = st.tabs(["🏆 Código", "🧠 Raciocínio", "⚖️ Decisões/Análise", "📏 Contexto Longo", "🎯 Especializadas", "🆕 Novidades", "💰 Alertas Preço"])
        
        categories_map = {
            0: "Código", 1: "Raciocínio", 2: "Decisões/Análise", 
            3: "Contexto Longo", 4: "Especializadas", 5: "Novidade_Modelo", 6: "Alerta_Preco"
        }
        
        for i, tab in enumerate(cat_tabs_list):
            with tab:
                cat = categories_map[i]
                cat_data = daily_filtered[daily_filtered["category"] == cat] if "category" in daily_filtered.columns else pd.DataFrame()
                if cat_data.empty:
                    st.info(f"Nenhum dado para {cat}")
                else:
                    display_cols = [c for c in ["date", "model", "provider", "context_window", "benchmark", "reasoning_type", "free_limits", "best_for", "intelligence_idx", "olud_ratio", "source_url"] if c in cat_data.columns]
                    st.dataframe(
                        cat_data[display_cols].sort_values(["date", "model"], ascending=[False, True]),
                        use_container_width=True, hide_index=True,
                        column_config={
                            "source_url": st.column_config.LinkColumn("Fonte"),
                            "context_window": st.column_config.NumberColumn("Context Window", format="%,d"),
                            "intelligence_idx": st.column_config.NumberColumn("Intelligence", format="%.1f"),
                            "olud_ratio": st.column_config.NumberColumn("Olud Ratio", format="%.2f"),
                        }
                    )

# ──────────────────────────────────────────────
# Tab 2: Alternativas Open-Source
# ──────────────────────────────────────────────
with tab_alternatives:
    if df_alternatives.empty:
        st.info("📭 Nenhum dado de Alternativas ainda. O relatório semanal Olud Pulse popula isso.")
    else:
        st.subheader("🔄 Alternativas Open-Source para Ferramentas Pagadas")
        
        alt_data = filtered[filtered.get("entity_type") == "alternative"] if "entity_type" in filtered.columns else filtered
        
        if not alt_data.empty:
            display_cols = [c for c in ["date", "paid_tool", "open_alternative_1", "open_alternative_2", "category", "best_for", "source_url"] if c in alt_data.columns]
            st.dataframe(
                alt_data[display_cols].sort_values(["date", "paid_tool"], ascending=[False, True]),
                use_container_width=True, hide_index=True,
                column_config={"source_url": st.column_config.LinkColumn("Link")}
            )
            
            # Summary by category
            if "category" in alt_data.columns:
                st.subheader("Resumo por Categoria")
                cat_summary = alt_data.groupby("category").agg(
                    ferramentas_pagas=("paid_tool", "nunique"),
                    alternativas=("open_alternative_1", "count")
                ).reset_index()
                st.dataframe(cat_summary, use_container_width=True, hide_index=True)

# ──────────────────────────────────────────────
# Tab 3: Projetos Emergentes
# ──────────────────────────────────────────────
with tab_emerging:
    if df_emerging.empty and df_pulse.empty:
        st.info("📭 Nenhum dado de Projetos Emergentes ainda.")
    else:
        st.subheader("🚀 Projetos Emergentes (Health + Aceleração)")
        
        # Combine emerging from pulse + dedicated emerging dataset
        emerging_data = pd.concat([
            filtered[filtered.get("entity_type") == "emerging"] if "entity_type" in filtered.columns else pd.DataFrame(),
            df_pulse[df_pulse.get("category") == "Emergente"] if "category" in df_pulse.columns else pd.DataFrame()
        ], ignore_index=True)
        
        if not emerging_data.empty:
            # Filter health > 70
            if "health_score" in emerging_data.columns:
                emerging_data = emerging_data[emerging_data["health_score"] >= 70]
            
            display_cols = [c for c in ["date", "model", "provider", "health_score", "health_label", "stars_7d", "stars_total", "intelligence_idx", "reasoning_type", "best_for", "source_url"] if c in emerging_data.columns]
            st.dataframe(
                emerging_data[display_cols].sort_values(["health_score", "stars_7d"], ascending=[False, False]),
                use_container_width=True, hide_index=True,
                column_config={
                    "source_url": st.column_config.LinkColumn("Link"),
                    "health_score": st.column_config.NumberColumn("Health", format="%d"),
                    "stars_7d": st.column_config.NumberColumn("★/7d", format="%,d"),
                }
            )
            
            # Health distribution chart
            if "health_label" in emerging_data.columns:
                fig = px.pie(emerging_data, names="health_label", title="Distribuição de Health Label")
                st.plotly_chart(fig, use_container_width=True)

# ──────────────────────────────────────────────
# Tab 4: Preços & Olud Ratio
# ──────────────────────────────────────────────
with tab_pricing:
    pricing_data = pd.concat([
        filtered[filtered.get("entity_type") == "price_change"] if "entity_type" in filtered.columns else pd.DataFrame(),
        df_pricing,
        df_pulse[df_pulse.get("category") == "Mudanca_Preco"] if "category" in df_pulse.columns else pd.DataFrame()
    ], ignore_index=True)
    
    # Also include models with pricing info
    models_with_price = filtered[filtered["price_blended_1m"].notna()] if "price_blended_1m" in filtered.columns else pd.DataFrame()
    pricing_data = pd.concat([pricing_data, models_with_price], ignore_index=True).drop_duplicates(subset=["model", "date"], keep="last")
    
    if pricing_data.empty:
        st.info("📭 Nenhum dado de preços ainda.")
    else:
        st.subheader("💰 Preços de Modelos & Olud Ratio (Intelligence / $)")
        
        col_a, col_b = st.columns(2)
        
        with col_a:
            # Olud Ratio leaderboard (free models only)
            free_models = pricing_data[(pricing_data.get("free_tier", False) == True) & (pricing_data["olud_ratio"].notna())] if "free_tier" in pricing_data.columns and "olud_ratio" in pricing_data.columns else pd.DataFrame()
            if not free_models.empty:
                top_ratio = free_models.nlargest(15, "olud_ratio")
                fig = px.bar(top_ratio, x="olud_ratio", y="model", orientation="h", 
                             color="provider", title="Top 15 Free Models por Olud Ratio (Intelligence/$)",
                             hover_data=["intelligence_idx", "price_blended_1m", "context_window"])
                fig.update_layout(yaxis={'categoryorder': 'total ascending'})
                st.plotly_chart(fig, use_container_width=True)
        
        with col_b:
            # Price vs Intelligence scatter
            if "intelligence_idx" in pricing_data.columns and "price_blended_1m" in pricing_data.columns:
                scatter_data = pricing_data[pricing_data["intelligence_idx"].notna() & pricing_data["price_blended_1m"].notna()]
                if not scatter_data.empty:
                    fig = px.scatter(scatter_data, x="price_blended_1m", y="intelligence_idx", 
                                     color="entity_type" if "entity_type" in scatter_data.columns else "provider",
                                     hover_data=["model", "provider", "context_window", "olud_ratio"],
                                     title="Intelligence Index vs Preço Misto (3:1)")
                    fig.update_xaxes(type="log", title="Preço Misto $/1M tokens (log)")
                    st.plotly_chart(fig, use_container_width=True)
        
        # Price history table
        if "price_input_1m" in pricing_data.columns:
            st.subheader("Histórico de Preços")
            display_cols = [c for c in ["date", "model", "provider", "price_input_1m", "price_output_1m", "price_blended_1m", "intelligence_idx", "olud_ratio", "reasoning_type", "source_url"] if c in pricing_data.columns]
            st.dataframe(
                pricing_data[display_cols].sort_values(["date", "model"], ascending=[False, True]),
                use_container_width=True, hide_index=True,
                column_config={
                    "source_url": st.column_config.LinkColumn("Fonte"),
                    "price_input_1m": st.column_config.NumberColumn("Input $/1M", format="$%.4f"),
                    "price_output_1m": st.column_config.NumberColumn("Output $/1M", format="$%.4f"),
                    "price_blended_1m": st.column_config.NumberColumn("Misto 3:1 $/1M", format="$%.4f"),
                    "olud_ratio": st.column_config.NumberColumn("Olud Ratio", format="%.2f"),
                }
            )

# ──────────────────────────────────────────────
# Tab 5: Recomendações de Configuração
# ──────────────────────────────────────────────
with tab_recommendations:
    st.subheader("🎯 Recomendações de Configuração (do relatório diário)")
    st.markdown("---")
    
    # Modelos para ADICIONAR
    st.markdown("### ✅ Modelos para ADICIONAR nos workflows")
    add_models = [
        ("particle-ai/particle-1:free", "coding agent especializado (novo Oct 28), base DeepSeek V4.1 Flash"),
        ("recursive/flint-v1.1:free", "coding agent leve 40B MoE (novo Dec 2026)"),
        ("inclusionai/ling-3.2-flash:free", "reasoning híbrido 1M context, thinking mode toggleável"),
        ("baidu/ernie-5.5-flash-preview:free", "top intelligence free (31.0), 1M context (novo Nov 10)"),
        ("nvidia/nemotron-3.5-super-vl:free", "multimodal MoE 12B active, 1M context, vision+video"),
    ]
    for i, (model, desc) in enumerate(add_models, 1):
        st.markdown(f"**{i}.** `{model}` — {desc}")
    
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
# Tab 6: Tabela interativa unificada
# ──────────────────────────────────────────────
with tab_table:
    st.subheader(f"Dados filtrados — {dataset_sel}")
    display_cols = [
        c for c in [
            "date", "week_iso", "category", "model", "provider", "entity_type", "entity_subtype",
            "context_window", "benchmark", "reasoning_type", "free_limits", "best_for",
            "intelligence_idx", "olud_pulse", "health_score", "health_label",
            "stars_7d", "stars_total", "price_input_1m", "price_output_1m", "price_blended_1m", "olud_ratio",
            "free_tier", "paid_tool", "open_alternative_1", "open_alternative_2", "source_url"
        ] if c in filtered.columns
    ]
    st.dataframe(
        filtered[display_cols].sort_values(["date", "category", "model"], ascending=[False, True, True]),
        use_container_width=True,
        hide_index=True,
        column_config={
            "source_url": st.column_config.LinkColumn("Fonte"),
            "context_window": st.column_config.NumberColumn("Context Window", format="%,d"),
            "intelligence_idx": st.column_config.NumberColumn("Intelligence", format="%.1f"),
            "olud_pulse": st.column_config.NumberColumn("Pulse", format="%d"),
            "health_score": st.column_config.NumberColumn("Health", format="%d"),
            "stars_7d": st.column_config.NumberColumn("★/7d", format="%,d"),
            "stars_total": st.column_config.NumberColumn("Total ★", format="%,d"),
            "price_input_1m": st.column_config.NumberColumn("Input $/1M", format="$%.4f"),
            "price_output_1m": st.column_config.NumberColumn("Output $/1M", format="$%.4f"),
            "price_blended_1m": st.column_config.NumberColumn("Misto 3:1 $/1M", format="$%.4f"),
            "olud_ratio": st.column_config.NumberColumn("Olud Ratio", format="%.2f"),
        }
    )

# ──────────────────────────────────────────────
# Tab 7: Gráficos
# ──────────────────────────────────────────────
with tab_charts:
    col_a, col_b = st.columns(2)
    
    # Entities per category
    with col_a:
        if "category" in filtered.columns:
            cat_counts = filtered["category"].value_counts().reset_index()
            cat_counts.columns = ["Categoria", "Entidades"]
            fig = px.bar(cat_counts, x="Categoria", y="Entidades", title="Entidades por Categoria", color="Categoria")
            st.plotly_chart(fig, use_container_width=True)
    
    # Entities per provider
    with col_b:
        if "provider" in filtered.columns:
            prov_counts = filtered["provider"].value_counts().reset_index()
            prov_counts.columns = ["Provedor/Criador", "Entidades"]
            fig = px.pie(prov_counts, names="Provedor/Criador", values="Entidades", title="Distribuição por Provedor/Criador")
            st.plotly_chart(fig, use_container_width=True)
    
    # Entity type distribution
    if "entity_type" in filtered.columns:
        st.subheader("Distribuição por Tipo de Entidade")
        type_counts = filtered["entity_type"].value_counts().reset_index()
        type_counts.columns = ["Tipo", "Count"]
        fig = px.bar(type_counts, x="Tipo", y="Count", color="Tipo", title="Tipos de Entidade")
        st.plotly_chart(fig, use_container_width=True)
    
    # Context window distribution
    if "context_window" in filtered.columns:
        st.subheader("Distribuição de Context Window")
        ctx_data = filtered[filtered["context_window"].notna()]
        if not ctx_data.empty:
            fig = px.histogram(ctx_data, x="context_window", nbins=20, color="category" if "category" in ctx_data.columns else None,
                               title="Context Window (tokens) por Categoria")
            st.plotly_chart(fig, use_container_width=True)
    
    # Intelligence Index distribution
    if "intelligence_idx" in filtered.columns:
        idx_data = filtered[filtered["intelligence_idx"].notna()]
        if not idx_data.empty:
            st.subheader("Distribuição de Intelligence Index")
            fig = px.histogram(idx_data, x="intelligence_idx", nbins=20, color="entity_type" if "entity_type" in idx_data.columns else "category",
                               title="Intelligence Index por Tipo")
            st.plotly_chart(fig, use_container_width=True)
    
    # Olud Ratio distribution
    if "olud_ratio" in filtered.columns:
        ratio_data = filtered[filtered["olud_ratio"].notna()]
        if not ratio_data.empty:
            st.subheader("Distribuição de Olud Ratio (Intelligence/$)")
            fig = px.histogram(ratio_data, x="olud_ratio", nbins=20, color="entity_type" if "entity_type" in ratio_data.columns else "category",
                               title="Olud Ratio por Tipo")
            st.plotly_chart(fig, use_container_width=True)
    
    # Health Score distribution
    if "health_score" in filtered.columns:
        health_data = filtered[filtered["health_score"].notna()]
        if not health_data.empty:
            st.subheader("Distribuição de Health Score")
            fig = px.histogram(health_data, x="health_score", nbins=10, color="health_label" if "health_label" in health_data.columns else None,
                               title="Health Score Distribution")
            st.plotly_chart(fig, use_container_width=True)
    
    # Benchmark scatter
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
# Tab 8: Tendências temporais
# ──────────────────────────────────────────────
with tab_trends:
    if "date" in filtered.columns and len(filtered["date"].unique()) > 1:
        st.subheader("Evolução Temporal")
        
        # Entities count per day/week
        daily = filtered.groupby("date").agg(
            entidades=("model", "nunique"),
            provedores=("provider", "nunique"),
            categorias=("category", "nunique"),
        ).reset_index()
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=daily["date"], y=daily["entidades"], name="Entidades", mode="lines+markers"))
        fig.add_trace(go.Scatter(x=daily["date"], y=daily["provedores"], name="Provedores", mode="lines+markers", yaxis="y2"))
        fig.update_layout(
            title="Entidades e Provedores por Data",
            yaxis=dict(title="Entidades"),
            yaxis2=dict(title="Provedores", overlaying="y", side="right"),
            hovermode="x unified"
        )
        st.plotly_chart(fig, use_container_width=True)
        
        # Category trends
        if "category" in filtered.columns:
            cat_daily = filtered.groupby(["date", "category"]).size().reset_index(name="count")
            fig = px.area(cat_daily, x="date", y="count", color="category",
                          title="Entidades por Categoria ao Longo do Tempo")
            st.plotly_chart(fig, use_container_width=True)
        
        # Entity type trends
        if "entity_type" in filtered.columns:
            type_daily = filtered.groupby(["date", "entity_type"]).size().reset_index(name="count")
            fig = px.area(type_daily, x="date", y="count", color="entity_type",
                          title="Entidades por Tipo ao Longo do Tempo")
            st.plotly_chart(fig, use_container_width=True)
        
        # Intelligence Index trend (if available)
        if "intelligence_idx" in filtered.columns:
            idx_daily = filtered[filtered["intelligence_idx"].notna()].groupby("date")["intelligence_idx"].mean().reset_index()
            if not idx_daily.empty:
                fig = px.line(idx_daily, x="date", y="intelligence_idx", title="Intelligence Index Médio por Data")
                st.plotly_chart(fig, use_container_width=True)
        
        # Top entities by frequency
        entity_freq = filtered.groupby("model")["date"].nunique().reset_index(name="dias_presentes")
        entity_freq = entity_freq.sort_values("dias_presentes", ascending=False).head(15)
        fig = px.bar(entity_freq, x="model", y="dias_presentes", title="Top 15 Entidades Mais Frequentes (dias/semanas presentes)")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Precisa de pelo menos 2 datas de dados para mostrar tendências.")

# ──────────────────────────────────────────────
# Tab 9: Export
# ──────────────────────────────────────────────
with tab_export:
    st.subheader("Download dos dados filtrados")
    
    csv = filtered.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇️ Baixar CSV",
        csv,
        f"llm_landscape_{dataset_sel.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.csv",
        "text/csv",
        use_container_width=True
    )
    
    parquet_bytes = filtered.to_parquet(index=False)
    st.download_button(
        "⬇️ Baixar Parquet",
        parquet_bytes,
        f"llm_landscape_{dataset_sel.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.parquet",
        "application/octet-stream",
        use_container_width=True
    )
    
    st.divider()
    st.caption("Dados fonte: `data/daily_llm_landscape.parquet` (diário), `data/olud_pulse_weekly.parquet` (semanal), `data/olud_latest_daily.parquet`, `data/olud_emerging_daily.parquet`, `data/olud_pricing_history.parquet`, `data/olud_alternatives.parquet` (append-only dos cron jobs)")

# ──────────────────────────────────────────────
# Footer
# ──────────────────────────────────────────────
st.markdown("---")
st.caption("🔄 Atualiza automaticamente quando os cron jobs comitam novos Parquet | "
           "[Streamlit Cloud](https://streamlit.io/cloud) | "
           "Dados: olud.ai, HuggingFace, OpenRouter, Groq, Together AI, Fireworks AI, freellmapi, LMSYS, Artificial Analysis")