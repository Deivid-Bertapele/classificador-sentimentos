from transformers import pipeline
from datetime import datetime


def carregar_classificador():
    """
    Carrega o pipeline de análise de sentimentos.

    Usamos um modelo multilíngue (suporta português) treinado
    para prever de 1 a 5 estrelas, que depois convertemos em
    Positivo / Neutro / Negativo.
    """
    print("Carregando modelo de NLP... (pode levar alguns segundos na primeira vez)\n")
    classificador = pipeline(
        "sentiment-analysis",
        model="nlptown/bert-base-multilingual-uncased-sentiment"
    )
    return classificador


def interpretar_resultado(resultado):
    """
    Converte a saída do modelo (ex: '1 star', '5 stars')
    em um rótulo de negócio: Positivo, Neutro ou Negativo.
    """
    label = resultado["label"]
    estrelas = int(label[0])  # pega o número antes de " star(s)"
    score = round(resultado["score"] * 100, 1)

    if estrelas <= 2:
        sentimento = "Negativo"
    elif estrelas == 3:
        sentimento = "Neutro"
    else:
        sentimento = "Positivo"

    return sentimento, score, estrelas


def analisar_feedbacks(classificador, feedbacks):
    """
    Roda o pipeline de classificação sobre uma lista de textos
    e retorna uma lista de resultados estruturados.
    """
    resultados = []
    for texto in feedbacks:
        saida = classificador(texto)[0]
        sentimento, confianca, estrelas = interpretar_resultado(saida)
        resultados.append({
            "texto": texto,
            "sentimento": sentimento,
            "confianca": confianca,
            "estrelas": estrelas
        })
    return resultados


def exibir_resultados(resultados):
    """Imprime os resultados em formato legível no terminal."""
    emojis = {"Positivo": "🟢", "Neutro": "🟡", "Negativo": "🔴"}

    print("=" * 70)
    print(f"RELATÓRIO DE ANÁLISE DE SENTIMENTOS - {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    print("=" * 70)

    for i, r in enumerate(resultados, start=1):
        emoji = emojis.get(r["sentimento"], "⚪")
        print(f"\n[{i}] Feedback: \"{r['texto']}\"")
        print(f"    → Sentimento: {emoji} {r['sentimento']}")
        print(f"    → Confiança: {r['confianca']}%  |  Nota estimada: {r['estrelas']}/5")

    # Resumo estatístico
    total = len(resultados)
    positivos = sum(1 for r in resultados if r["sentimento"] == "Positivo")
    neutros = sum(1 for r in resultados if r["sentimento"] == "Neutro")
    negativos = sum(1 for r in resultados if r["sentimento"] == "Negativo")

    print("\n" + "-" * 70)
    print("RESUMO GERAL")
    print("-" * 70)
    print(f"Total analisado: {total}")
    print(f"🟢 Positivos: {positivos} ({positivos/total*100:.1f}%)")
    print(f"🟡 Neutros:   {neutros} ({neutros/total*100:.1f}%)")
    print(f"🔴 Negativos: {negativos} ({negativos/total*100:.1f}%)")
    print("=" * 70)


if __name__ == "__main__":
    # Exemplos de feedbacks brutos (clientes ou pesquisa interna de clima)
    feedbacks_exemplo = [
        "O atendimento foi excelente, resolveram meu problema rapidinho!",
        "Nunca mais compro nessa empresa, o suporte é péssimo.",
        "O produto é ok, nada de mais, mas também não é ruim.",
        "Estou muito satisfeito com a entrega, chegou antes do prazo.",
        "O sistema trava toda hora, extremamente frustrante.",
        "A equipe é competente, mas o processo interno é lento demais.",
    ]

    classificador = carregar_classificador()
    resultados = analisar_feedbacks(classificador, feedbacks_exemplo)
    exibir_resultados(resultados)