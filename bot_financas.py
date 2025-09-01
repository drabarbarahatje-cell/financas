import telebot

TOKEN = "8378048155:AAEUUGXGaZVu9mfVBYDdqfs1qjVVs9OIzL0"
bot = telebot.TeleBot(TOKEN)

gastos = []

@bot.message_handler(commands=["gasto"])
def registrar_gasto(message):
    try:
        partes = message.text.split(maxsplit=2)
        valor = float(partes[1])
        descricao = partes[2] if len(partes) > 2 else "Sem descrição"
        gastos.append((valor, descricao))
        bot.reply_to(message, f"✅ Gasto registrado: R$ {valor:.2f} ({descricao})")
    except:
        bot.reply_to(message, "⚠ Use o formato: /gasto valor descrição\nEx: /gasto 50 almoço")

@bot.message_handler(commands=["listar"])
def listar_gastos(message):
    if not gastos:
        bot.reply_to(message, "📂 Nenhum gasto registrado ainda.")
    else:
        resposta = "📋 Seus gastos:\n"
        for i, (valor, desc) in enumerate(gastos, 1):
            resposta += f"{i}. R$ {valor:.2f} - {desc}\n"
        bot.reply_to(message, resposta)

@bot.message_handler(commands=["total"])
def total_gastos(message):
    if not gastos:
        bot.reply_to(message, "📂 Nenhum gasto registrado ainda.")
    else:
        total = sum(valor for valor, _ in gastos)
        bot.reply_to(message, f"💰 Total de gastos: R$ {total:.2f}")

@bot.message_handler(func=lambda m: True)
def resposta_padrao(message):
    bot.reply_to(message, "🤖 Comandos disponíveis:\n/gasto valor descrição\n/listar\n/total")

print("Bot rodando...")
bot.polling()