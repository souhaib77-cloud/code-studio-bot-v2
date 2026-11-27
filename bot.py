"""
بوت تيليغرام بسيط - مساعد المحتوى
المستخدم يبعث فيديو/صوت، البوت يرد عليه (لحد الآن placeholder، بعدها نربطوه بـ Whisper + Claude)
"""

import asyncio
import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import Message

# ضع التوكن تاع البوت هنا (تجيبه من @BotFather في تيليغرام)
BOT_TOKEN = "ضع_التوكن_هنا"

logging.basicConfig(level=logging.INFO)

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        "أهلا! ابعثلي فيديو أو ملف صوتي وراني نجيبلك transcript وملخص.\n"
        "(هاذي نسخة أولية، الميزات الكاملة رايحة تتزاد قريب)"
    )


@dp.message(lambda msg: msg.voice or msg.audio or msg.video)
async def media_handler(message: Message):
    # نحدد نوع الملف
    file_id = None
    if message.voice:
        file_id = message.voice.file_id
    elif message.audio:
        file_id = message.audio.file_id
    elif message.video:
        file_id = message.video.file_id

    await message.answer("وصلني الملف، راني نخدم عليه... ⏳")

    # TODO: تحميل الملف من تيليغرام
    file = await bot.get_file(file_id)
    file_path = file.file_path
    local_path = f"downloads/{file_id}.ogg"

    import os
    os.makedirs("downloads", exist_ok=True)
    await bot.download_file(file_path, local_path)

    # TODO: هنا نربطو مع Whisper باش يحول الصوت لنص
    # TODO: وبعدها نربطو مع Claude API باش يلخص

    await message.answer(
        f"✅ تحمل الملف بنجاح.\n"
        f"(هنا رايح يجي الـ transcript والملخص بمجرد ما نربطو APIs)"
    )


@dp.message()
async def fallback_handler(message: Message):
    await message.answer("ابعتلي فيديو أو صوت باش نبدأ، أو اكتب /start")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
