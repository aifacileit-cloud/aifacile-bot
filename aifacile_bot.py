import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ============================================
# CONFIGURAZIONE - Modifica solo questi valori
# ============================================
TOKEN = "8735730898:AAGItZT_Ug2mcgtPQZqoiO031euey4rEmDY"
GUMROAD_LINK = "https://facile16.gumroad.com/l/tlsqp"
TELEGRAM_CHANNEL = "t.me/AIFacileIT"
# ============================================

logging.basicConfig(level=logging.INFO)

# Messaggio di benvenuto
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Benvenuto su *AIFacile Bot*!\n\n"
        "Sono qui per aiutarti con l'intelligenza artificiale 🤖\n\n"
        "Scrivi *VOGLIO* per ricevere gratis la guida\n"
        "*50 Prompt ChatGPT in Italiano* 🎁\n\n"
        f"Oppure seguici sul canale 👉 {TELEGRAM_CHANNEL}",
        parse_mode="Markdown"
    )

# Risposta a VOGLIO
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.upper().strip()

    if "VOGLIO" in text:
        await update.message.reply_text(
            "🎁 Eccola! La tua guida gratuita è pronta:\n\n"
            "*50 Prompt ChatGPT in Italiano*\n"
            "La guida AIFacile per lavorare meno e meglio 🤖\n\n"
            f"👉 Scaricala gratis qui: {GUMROAD_LINK}\n\n"
            "✅ Dentro trovi 50 prompt pronti divisi in:\n"
            "💼 Lavoro ed Email\n"
            "📣 Marketing e Contenuti\n"
            "📚 Studio e Apprendimento\n"
            "⚡ Produttività e Organizzazione\n"
            "✨ Idee e Creatività\n\n"
            f"Seguici per altre risorse gratis 👉 {TELEGRAM_CHANNEL} 🙏",
            parse_mode="Markdown"
        )

    elif "GRAZIE" in text:
        await update.message.reply_text(
            "Prego! 😊\n\n"
            "Se la guida ti è utile condividila con chi vuoi 🙏\n\n"
            f"Seguici su {TELEGRAM_CHANNEL} per nuovi prompt e tool AI ogni settimana 🤖"
        )

    elif "CIAO" in text or "HELLO" in text or "HI" in text:
        await update.message.reply_text(
            "👋 Ciao!\n\n"
            "Scrivi *VOGLIO* per ricevere gratis i\n"
            "*50 Prompt ChatGPT in Italiano* 🎁",
            parse_mode="Markdown"
        )

    elif "AIUTO" in text or "HELP" in text:
        await update.message.reply_text(
            "🤖 *AIFacile Bot* — Cosa posso fare:\n\n"
            "• Scrivi *VOGLIO* → ricevi la guida gratuita\n"
            "• Scrivi *CIAO* → ti saluto 👋\n"
            "• Scrivi *GRAZIE* → prego! 😊\n\n"
            f"Per altre risorse seguici su {TELEGRAM_CHANNEL}",
            parse_mode="Markdown"
        )

# Comando /guida
async def guida(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎁 Ecco la tua guida gratuita!\n\n"
        "*50 Prompt ChatGPT in Italiano*\n\n"
        f"👉 {GUMROAD_LINK}\n\n"
        "Zero tecnicismi. Funziona subito. 🚀",
        parse_mode="Markdown"
    )

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("guida", guida))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("✅ AIFacile Bot avviato!")
    app.run_polling()

if __name__ == "__main__":
    main()
