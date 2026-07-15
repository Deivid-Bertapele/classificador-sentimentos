# 📊 Classificador de Sentimentos Corporativo

Script em Python que usa **NLP com Hugging Face (Transformers)** para
analisar automaticamente grandes volumes de feedbacks — avaliações de
clientes, pesquisas internas de clima organizacional, comentários de
suporte — classificando cada texto como **Positivo**, **Neutro** ou
**Negativo**, com pontuação de confiança.

Inclui versão de terminal (`main.py`) e uma interface visual interativa
em **Streamlit** (`app.py`), ideal para demonstrações e apresentações.

---

## ✨ Funcionalidades

- ✅ Classificação automática de sentimento (Positivo / Neutro / Negativo)
- ✅ Pontuação de confiança (%) e nota estimada (1 a 5 estrelas)
- ✅ Análise individual ou em lote (vários feedbacks de uma vez)
- ✅ Suporte a português (modelo multilíngue)
- ✅ Interface visual com Streamlit, sem precisar mexer em código
- ✅ Resumo estatístico automático (% positivos, neutros e negativos)

---

## 🎬 Exemplo de uso

**Entrada (texto bruto):**
> "O sistema trava toda hora, extremamente frustrante."

**Saída da IA:**
> 🔴 Negativo — Confiança: 87.3% — Nota estimada: 1/5

---

## 🛠️ Tecnologias

| Tecnologia | Uso |
|---|---|
| [Python](https://www.python.org/) | Linguagem principal |
| [Hugging Face Transformers](https://huggingface.co/docs/transformers) | Modelo de NLP pré-treinado |
| [PyTorch](https://pytorch.org/) | Backend do modelo |
| [Streamlit](https://streamlit.io/) | Interface visual interativa |
| [UV](https://docs.astral.sh/uv/) | Gerenciador de dependências e ambiente |

Modelo utilizado: [`nlptown/bert-base-multilingual-uncased-sentiment`](https://huggingface.co/nlptown/bert-base-multilingual-uncased-sentiment) — treinado para prever de 1 a 5 estrelas em múltiplos idiomas, incluindo português.

---

## 🚀 Como rodar

### Pré-requisitos

- [Python 3.12+](https://www.python.org/)
- [UV](https://docs.astral.sh/uv/getting-started/installation/) instalado

### 1. Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/classificador-sentimentos.git
cd classificador-sentimentos
```

### 2. Instalar as dependências

```bash
uv sync
```

Esse comando cria o ambiente virtual automaticamente e instala tudo que
está listado no `pyproject.toml` (`transformers`, `torch`, `streamlit`).

### 3. Rodar o projeto

**Opção A — Interface visual (recomendada):**

```bash
uv run streamlit run app.py
```

Abre automaticamente no navegador em `http://localhost:8501`, com duas abas:

- **✍️ Analisar um texto** — cole um feedback e veja o resultado na hora, em um card colorido (verde/amarelo/vermelho).
- **📋 Analisar em lote** — analise vários feedbacks de uma vez (já vem com exemplos prontos), com barra de progresso e um resumo estatístico no topo (total, % positivo/neutro/negativo).

**Opção B — Terminal:**

```bash
uv run main.py
```

Roda a análise sobre uma lista de feedbacks de exemplo (já incluída no código) e imprime um relatório completo direto no terminal.

> ⏳ Na primeira execução, o modelo é baixado do Hugging Face (pode levar alguns minutos, dependendo da conexão). Nas próximas vezes, ele já fica em cache local.

---

## 📂 Estrutura do projeto

```
classificador-sentimentos/
├── main.py          # versão terminal
├── app.py           # versão Streamlit (interface visual)
├── pyproject.toml   # dependências do projeto
├── .python-version   # versão do Python usada
├── .gitignore
└── README.md
```

---

## 🧠 Como funciona por dentro

1. O texto bruto é enviado para o pipeline `sentiment-analysis` da biblioteca `transformers`.
2. O modelo retorna uma classificação de 1 a 5 estrelas com uma pontuação de confiança.
3. O script converte essa saída em um rótulo de negócio:
   - 1-2 estrelas → **Negativo**
   - 3 estrelas → **Neutro**
   - 4-5 estrelas → **Positivo**
4. O resultado é exibido (terminal ou interface) junto com a confiança da IA na classificação.

---

## 📌 Possíveis melhorias futuras

- [ ] Upload de arquivo CSV com feedbacks em massa
- [ ] Exportação dos resultados (CSV/Excel)
- [ ] Gráfico de tendência de sentimento ao longo do tempo
- [ ] Deploy da versão Streamlit (Streamlit Community Cloud / Hugging Face Spaces)

---

## 📄 Licença

Projeto de estudo, livre para uso e adaptação.


https://github.com/user-attachments/assets/eb582fcd-83a0-4112-91d6-2583ccefec4d
