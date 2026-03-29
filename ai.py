import asyncio
import requests
from aiogram import Bot, Dispatcher, types

TOKEN = "8609495499:AAFTvL-Yfe9aeTA4aw1KnPzrfm6VVoXbDRI"

PANEL_URL = "https://185.251.91.105:53423"
USERNAME = "root"
PASSWORD = "aidar2321"
INBOUND_ID = 1

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)

session = requests.Session()

# 🔐 Логин в панель
def login():
    url = f"{PANEL_URL}/login"
    data = {
        "username": USERNAME,
        "password": PASSWORD
    }
    session.post(url, data=data)

# ➕ Создание клиента
def create_vpn_user(user_id):
    url = f"{PANEL_URL}/panel/inbound/addClient"

    client_id = f"user_{user_id}"

    data = {
        "id": INBOUND_ID,
        "settings": f"""{{
            "clients": [
                {{
                    "id": "{client_id}",
                    "alterId": 0,
                    "email": "{client_id}"
                }}
            ]
        }}"""
    }

    session.post(url, data=data)

    # Ссылка (пример VLESS)
    vpn_link = f"vless://{client_id}@IP:443?type=tcp&security=none#{client_id}"

    return vpn_link

# Старт
@dp.message_handler(commands=['start'])
async def start(msg: types.Message):
    await msg.answer("🚀 VPN бот\n\nНапиши: КУПИТЬ")

# Купить
@dp.message_handler(lambda msg: msg.text.lower() == "купить")
async def buy(msg: types.Message):
    await msg.answer("💳 Оплати и напиши: ОПЛАТИЛ")

# Оплата
@dp.message_handler(lambda msg: msg.text.lower() == "оплатил")
async def paid(msg: types.Message):
    login()

    vpn = create_vpn_user(msg.from_user.id)

    await msg.answer(f"✅ Готово!\n\n🔐 Твой VPN:\n{vpn}")

# Запуск
async def main():
    await dp.start_polling(bot)

if name == "main":
    asyncio.run(main())