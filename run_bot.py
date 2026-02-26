from app.services.telegram_service import run_bot
from app.services.finance_service import criar_tabela


if __name__ == "__main__":
    print("🤖 Iniciando Telegram Bot...")
    criar_tabela()
    run_bot()
