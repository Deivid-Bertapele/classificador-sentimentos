import streamlit as st
from transformers import pipeline

# ------------------------------------------------------------------
# Configuração da página
# ------------------------------------------------------------------
st.set_page_config(
    page_title="Classificador de Sentimentos Corporativo",
    page_icon="📊",
    layout="wide",
)

FEEDBACKS_EXEMPLO = [
    "O atendimento foi excelente, resolveram meu problema rapidinho!",
    "Nunca mais compro nessa empresa, o suporte é péssimo.",
    "O produto é ok, nada de mais, mas também não é ruim.",
    "Estou muito satisfeito com a entrega, chegou antes do prazo.",
    "O sistema trava toda hora, extremamente frustrante.",
    "A equipe é competente, mas o processo interno é lento demais.",
]

CORES = {
    "Positivo": "#1DB954",
    "Neutro": "#F2C744",
    "Negativo": "#E53935",
}

EMOJIS = {
    "Positivo": "🟢",
    "Neutro": "🟡",
    "Negativo": "🔴",
}


# ------------------------------------------------------------------
# Carregamento do modelo (cacheado para não recarregar a cada clique)
# ------------------------------------------------------------------
@st.cache_resource(show_spinner="Carregando modelo de NLP (Hugging Face)...")
def carregar_classificador():
    return pipeline(
        "sentiment-analysis",
        model="nlptown/bert-base-multilingual-uncased-sentiment",
    )


def interpretar_resultado(resultado):
    """Converte a saída do modelo ('1 star'...'5 stars') em rótulo de negócio."""
    estrelas = int(resultado["label"][0])
    confianca = round(resultado["score"] * 100, 1)

    if estrelas <= 2:
        sentimento = "Negativo"
    elif estrelas == 3:
        sentimento = "Neutro"
    else:
        sentimento = "Positivo"

    return sentimento, confianca, estrelas


def analisar(classificador, texto: str):
    saida = classificador(texto)[0]
    return interpretar_resultado(saida)


def render_card(texto, sentimento, confianca, estrelas):
    cor = CORES[sentimento]
    emoji = EMOJIS[sentimento]
    st.markdown(
        f"""
        <div style="
            border-left: 6px solid {cor};
            background-color: rgba(128,128,128,0.08);
            border-radius: 8px;
            padding: 14px 18px;
            margin-bottom: 12px;
        ">
            <div style="font-size: 0.95rem; margin-bottom: 6px;">"{texto}"</div>
            <div style="font-weight: 600; color: {cor};">
                {emoji} {sentimento} &nbsp;|&nbsp; Confiança: {confianca}% &nbsp;|&nbsp; Nota: {estrelas}/5
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ------------------------------------------------------------------
# Interface
# ------------------------------------------------------------------
st.title("📊 Classificador de Sentimentos Corporativo")
st.caption(
    "Analise feedbacks de clientes ou pesquisas internas de clima usando "
    "NLP com Hugging Face + Transformers."
)

classificador = carregar_classificador()

tab_manual, tab_lote = st.tabs(["✍️ Analisar um texto", "📋 Analisar em lote"])

# --- Aba 1: análise de um único texto digitado pelo usuário ---
with tab_manual:
    texto_input = st.text_area(
        "Cole aqui o feedback, comentário ou avaliação:",
        placeholder="Ex: O suporte demorou muito para responder, mas resolveram bem.",
        height=100,
    )

    if st.button("Analisar sentimento", type="primary"):
        if texto_input.strip():
            with st.spinner("Classificando..."):
                sentimento, confianca, estrelas = analisar(classificador, texto_input)
            render_card(texto_input, sentimento, confianca, estrelas)
        else:
            st.warning("Digite algum texto antes de analisar.")

# --- Aba 2: análise em lote (exemplos prontos ou texto colado, um por linha) ---
with tab_lote:
    usar_exemplos = st.checkbox("Usar feedbacks de exemplo", value=True)

    if usar_exemplos:
        feedbacks_texto = "\n".join(FEEDBACKS_EXEMPLO)
    else:
        feedbacks_texto = ""

    feedbacks_area = st.text_area(
        "Um feedback por linha:",
        value=feedbacks_texto,
        height=180,
    )

    if st.button("Analisar todos", type="primary"):
        linhas = [l.strip() for l in feedbacks_area.split("\n") if l.strip()]

        if not linhas:
            st.warning("Adicione ao menos um feedback.")
        else:
            resultados = []
            barra = st.progress(0, text="Classificando feedbacks...")
            for i, texto in enumerate(linhas):
                sentimento, confianca, estrelas = analisar(classificador, texto)
                resultados.append((texto, sentimento, confianca, estrelas))
                barra.progress((i + 1) / len(linhas), text=f"Classificando {i+1}/{len(linhas)}")
            barra.empty()

            # Resumo em métricas
            total = len(resultados)
            positivos = sum(1 for r in resultados if r[1] == "Positivo")
            neutros = sum(1 for r in resultados if r[1] == "Neutro")
            negativos = sum(1 for r in resultados if r[1] == "Negativo")

            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total analisado", total)
            col2.metric("🟢 Positivos", f"{positivos} ({positivos/total*100:.0f}%)")
            col3.metric("🟡 Neutros", f"{neutros} ({neutros/total*100:.0f}%)")
            col4.metric("🔴 Negativos", f"{negativos} ({negativos/total*100:.0f}%)")

            st.divider()

            for texto, sentimento, confianca, estrelas in resultados:
                render_card(texto, sentimento, confianca, estrelas)