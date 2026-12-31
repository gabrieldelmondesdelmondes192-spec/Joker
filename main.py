import os, telebot
from flask import Flask
from threading import Thread

TOKEN = os.environ.get("TOKEN")
bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

@app.route('/')
def home():
    return "Bot online!"

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "Olá! Bem-vindo à Loja Ozanam! 🛍️\n\nDigite /produtos para ver os produtos\nDigite /pedido para fazer um pedido")

@bot.message_handler(commands=['produtos'])
def produtos(m):
    bot.reply_to(m, "📦 PRODUTOS:\n\n1 - Camisa - R$ 50\n2 - Calça - R$ 80\n3 - Boné - R$ 30\n\nPara pedir, digite /pedido")

@bot.message_handler(commands=['pedido'])
def pedido(m):
    bot.reply_to(m, "Para fazer seu pedido, me manda:\nNome, produto e endereço!")

@bot.message_handler(func=lambda m: True)
def tudo(m):
    bot.reply_to(m, "Recebi! Em breve te atendemos! Digite /start para ver o menu.")

def run():
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))

Thread(target=run, daemon=True).start()
bot.infinity_polling()
