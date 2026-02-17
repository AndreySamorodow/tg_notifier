import asyncio
from aiogram import Dispatcher, Bot
from aiogram.types import Message
from faststream.rabbit import RabbitBroker

from config import TOKEN


broker = RabbitBroker()

bot = Bot(TOKEN)
dp = Dispatcher()

@broker.subscriber("status_task")
async def handle_status_and_send_message(data: dict):
    text = f"У вашего отклика на заказ {data["task_id"]} изменился статус: {data["status"]}"
    await bot.send_message(text=text, chat_id=data["user_id"])


async def main() -> None:
    async with broker:
        await broker.start()
        await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())