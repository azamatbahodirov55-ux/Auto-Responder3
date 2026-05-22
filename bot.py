import os
import random
from fastapi import FastAPI, Request
from aiogram import Bot, Dispatcher, types

TOKEN = os.getenv("TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()
app = FastAPI()

where_answers = [
    "Он ушёл за хлебом… в параллельную вселенную.",
    "Где он? Учёные всё ещё спорят.",
    "Он в зоне «не беспокоить».",
]

who_answers = [
    "Он — баг в системе реальности.",
    "NPC этой симуляции.",
]

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()

    update = types.Update(**data)
    await dp.feed_update(bot, update)

    return {"ok": True}


@dp.message()
async def handler(message: types.Message):
    text = message.text.lower()

    if "где он" in text:
        await message.answer(random.choice(where_answers))
    elif "кто он" in text:
        await message.answer(random.choice(who_answers))
    else:
        await message.answer("Пиши: Где он? или Кто он?")