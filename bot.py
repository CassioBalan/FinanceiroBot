import os
from flask import Flask, request
import telebot
from telebot import types
from db import init_db, add_registro, get_registros

TOKEN = os.getenv("TELEGRAM_TOKEN")
URL = os.getenv("WEBHOOK_URL")  # exemplo: https://seuapp.deta.dev/webhook

bot = telebot.TeleBot(TOKEN, parse_mode="HTML")
app = Flask(__name__)

init_db()

def _fmt_money(v):
    return f"R$ {float(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

# Handlers normais
@bot.message_handler(commands=["start"])
def start(message):
    kb = types.ReplyKeyboardMarkup(resize_keyboard=True)
    kb.row("/entrada", "/saida")
    kb.row("/consulta")
    bot.send_message(message.chat.id, "Olá! Eu sou seu bot financeiro 💰", reply_markup=kb)

@bot.message_handler(commands=["entrada"])
def entrada(message):
    msg = bot.send_message(message.chat.id, "Digite o valor da entrada (ex.: 100,50):")
    bot.register_next_step_handler(msg, lambda m: salvar(m, "entrada"))

@bot.message_handler(commands=["saida"])
def saida(message):
    msg = bot.send_message(message.chat.id, "Digite o valor da saída (ex.: 50,00):")
    bot.register_next_step_handler(msg, lambda m: salvar(m, "saida"))

def salvar(message, tipo):
    try:
        valor = float(message.text.replace(",", "."))
        add_registro(message.from_user.id, tipo, valor, None)
        bot.reply_to(message, f"✅ {tipo.capitalize()} registrada: {_fmt_money(valor)}")
    except:
        bot.reply_to(message, "Valor inválido.")

@bot.message_handler(commands=["consulta"])
def consulta(message):
    msg = bot.send_message(message.chat.id, "Qual período? (dia/semana/mes)")
    bot.register_next_step_handler(msg, mostrar_consulta)

def mostrar_consulta(message):
    periodo = message.text.lower()
    rows = get_registros(message.from_user.id, periodo)
    if not rows:
        bot.reply_to(message, f"Nenhum registro em {periodo}.")
        return
    txt, entradas, saidas = "", 0, 0
    for t,v,dsc,dt in rows:
        txt += f"[{dt:%d/%m %H:%M}] {t.upper()} - {_fmt_money(v)}\n"
        if t=="entrada": entradas+=float(v)
        else: saidas+=float(v)
    saldo = entradas - saidas
    txt += f"\nEntradas: {_fmt_money(entradas)}\nSaídas: {_fmt_money(saidas)}\nSaldo: {_fmt_money(saldo)}"
    bot.reply_to(message, txt)

# Flask endpoint (webhook)
@app.route("/webhook", methods=["POST"])
def webhook():
    update = request.get_data().decode("utf-8")
    bot.process_new_updates([telebot.types.Update.de_json(update)])
    return "OK", 200

# Configurar webhook no Telegram
@app.route("/setwebhook")
def set_webhook():
    bot.remove_webhook()
    bot.set_webhook(url=URL)
    return "Webhook configurado!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))
