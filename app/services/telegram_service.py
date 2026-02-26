import os
import dotenv

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters,
)

from app.services.finance_service import (
    listar_extrato_periodo,
    calcular_saldo,
    listar_extrato,
    salvar_transacao,
)

from app.utils.parser import parse_transaction

# ===============================
# CARREGAR ENV
# ===============================
dotenv.load_dotenv()


# ===============================
# MENU DO BOT
# ===============================
MENU = ReplyKeyboardMarkup(
    [
        ["💰 Registrar", "📊 Saldo"],
        ["📄 Extrato", "📊 Período"],
    ],
    resize_keyboard=True,
)


# ===============================
# ERROR HANDLER (OBRIGATÓRIO)
# ===============================
async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    print("🚨 ERRO NO BOT:", context.error)


# ===============================
# HANDLER PRINCIPAL
# ===============================
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    try:

        if not update.message:
            return

        text = update.message.text.strip()
        user_id = str(update.message.from_user.id)

        # -------- SALDO --------
        if text == "📊 Saldo":
            saldo = calcular_saldo(user_id)

            await update.message.reply_text(
                f"💰 Saldo atual:\n\nR$ {saldo:.2f}",
                reply_markup=MENU,
            )
            return

        # -------- EXTRATO --------
        if text == "📄 Extrato":
            dados = listar_extrato(user_id)

            if not dados:
                await update.message.reply_text(
                    "📄 Nenhuma transação ainda.",
                    reply_markup=MENU,
                )
                return

            msg = "📄 Últimas transações:\n\n"

            for tipo, valor, desc in dados:
                emoji = "🟢" if tipo == "receita" else "🔴"
                msg += f"{emoji} R$ {valor:.2f} — {desc}\n"

            await update.message.reply_text(msg, reply_markup=MENU)
            return

        # -------- MENU PERÍODO --------
        if text == "📊 Período":
            await update.message.reply_text(
                "Escolha o período:\n\n"
                "7d → últimos 7 dias\n"
                "30d → últimos 30 dias\n"
                "90d → últimos 90 dias"
            )
            return

        # -------- CONSULTA PERÍODO --------
        if text.lower() in ["7d", "30d", "90d"]:

            dias = int(text.replace("d", ""))
            dados = listar_extrato_periodo(user_id, dias)

            if not dados:
                await update.message.reply_text("Nenhuma movimentação.")
                return

            msg = f"📊 Últimos {dias} dias\n\n"

            for tipo, valor, desc, cat, data in dados:
                emoji = "🟢" if tipo == "receita" else "🔴"
                msg += f"{emoji} R$ {valor:.2f} — {desc}\n"

            await update.message.reply_text(msg)
            return

        # -------- REGISTRAR --------
        if text == "💰 Registrar":
            await update.message.reply_text(
                "Envie uma transação:\n\n+50 almoço\n-20 uber",
                reply_markup=MENU,
            )
            return

        # -------- TRANSAÇÃO --------
        try:
            data = parse_transaction(text)
        except Exception:
            data = None

        if not data:
            await update.message.reply_text(
                "❌ Formato inválido.\nUse:\n+50 almoço\n-20 uber",
                reply_markup=MENU,
            )
            return

        salvar_transacao(
            user_id,
            data["tipo"],
            data["valor"],
            data["descricao"],
        )

        saldo = calcular_saldo(user_id)

        await update.message.reply_text(
            f"✅ Transação registrada!\n\n"
            f"💰 R$ {data['valor']:.2f}\n"
            f"📝 {data['descricao']}\n"
            f"📊 Saldo atual: R$ {saldo:.2f}",
            reply_markup=MENU,
        )

    except Exception as e:
        print("🚨 ERRO HANDLE_MESSAGE:", e)
        await update.message.reply_text(
            "⚠️ Ocorreu um erro interno. Tente novamente."
        )


# ===============================
# INICIAR BOT
# ===============================
def run_bot():

    TOKEN = os.getenv("TELEGRAM_TOKEN")

    if not TOKEN:
        raise ValueError("❌ TELEGRAM_TOKEN não encontrado no .env")

    app = ApplicationBuilder().token(TOKEN).build()

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    # ⭐ handler global de erro
    app.add_error_handler(error_handler)

    print("✅ Bot rodando...")
    app.run_polling()