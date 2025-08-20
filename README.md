# Bot Financeiro no Telegram (Python + SQLite + Render)

Bot de organização financeira para **entradas**, **saídas** e **consultas** por **dia**, **semana** ou **mês**,
com totalização automática. Feito em **Python**, usando **SQLite** e pronto para deploy no **Render (gratuito)**.

---

## ✅ Funcionalidades
- `/entrada` — registra valor de entrada (pede valor e descrição).
- `/saida` — registra valor de saída (pede valor e descrição).
- `/consulta` — pede o período (dia/semana/mês) e lista:
  - data e hora de cada registro
  - tipo, valor e descrição
  - totais de entradas, saídas e saldo do período

Os registros são salvos por **usuário do Telegram** (cada usuário enxerga apenas os seus).

---

## 🧩 Requisitos
- Python 3.10+
- Telegram Bot Token (via @BotFather)
- (local) SQLite já incluído no Python
- (nuvem) Render.com (web service gratuito)

---

## ⚙️ Variáveis de Ambiente
Crie um arquivo `.env` baseado em `.env.example` com:
```
TELEGRAM_TOKEN=seu_token_aqui
TZ=America/Belem
```

---

## ▶️ Executar localmente
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env  # edite o token
python bot.py
```

---

## ☁️ Deploy no Render (gratuito)
1. Crie um repositório no GitHub e **suba estes arquivos**.
2. Acesse https://render.com e crie um **New Web Service** conectado ao repositório.
3. Configurações sugeridas:
   - **Branch:** main
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `python bot.py`
   - **Environment Variables:** adicione `TELEGRAM_TOKEN` e `TZ=America/Belem`
4. Deploy! 🚀

> **Importante sobre SQLite no Render:** o arquivo `finance.db` fica no filesystem do container
e pode ser perdido em reinícios/deploys. Para uso sério em produção, troque para um banco gerenciado
(PostgreSQL gratuito do Render ou Supabase). O código já isola acesso ao DB para facilitar a troca.

---

## 🗃️ Estrutura
```
finance_bot/
├── bot.py
├── db.py
├── requirements.txt
├── render.yaml
├── .env.example
├── .gitignore
└── README.md
```

---

## 🔐 Segurança básica
- Tokens carregados por variáveis de ambiente (.env local, env no Render).
- Consultas por usuário (cada chat/usuário tem seus próprios dados).
- Sanitização via parâmetros nas queries SQL.

---

## 🔄 Migração futura para Postgres
Substitua `sqlite3` por um client Postgres (ex.: `psycopg[binary]`) e ajuste `db.py`.
Como as funções `add_registro`/`get_registros`/`init_db` já estão isoladas, a migração é direta.
```bash
pip install "psycopg[binary]"
```

Bom uso! 💸
