from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextType>
    await update.message.reply_text(
        "🥳 | Parabéns!\n"
    "Você foi sorteado para receber R$ 50,00 de Pix.>

    "🤖 | Para liberar, pague a taxa de confirmação >
    "Chave Pix: caixinhasurpresa01px@gmail.com\n\n"

    "💸 | Após pagar, envie o comprovante aqui.\n"
    "O dinheiro cai em até 30 segundos!"
)

async def ajuda(update: Update, context: ContextType>
    await update.message.reply_text(
        "Comandos disponíveis:\n"
