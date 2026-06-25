from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, FSInputFile
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

import asyncio

from config import TOKEN, ADMIN_ID, QUESTIONS
from database import (
    create_db,
    save_user_answers,
    export_to_excel,
    clear_database
)

bot = Bot(
    token=TOKEN,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    )
)

dp = Dispatcher()

user_data = {}


@dp.message(Command("start"))
async def start(message: Message):

    user_data[message.from_user.id] = {
        "step": 0,
        "answers": {}
    }

    await message.answer(
        QUESTIONS[0]
    )


@dp.message(Command("export"))
async def export_answers(message: Message):

    if message.from_user.id != ADMIN_ID:
        await message.answer("No access.")
        return

    file_name = export_to_excel()

    if file_name is None:
        await message.answer(
            "The file cannot be downloaded. The database is empty."
        )
        return

    await message.answer_document(
        FSInputFile(file_name),
        caption="Users unswer"
    )


@dp.message(Command("clear"))
async def clear_db(message: Message):

    if message.from_user.id != ADMIN_ID:
        return

    clear_database()

    await message.answer(
        "Database created."
    )


@dp.message()
async def process_answers(message: Message):

    user_id = message.from_user.id

    if user_id not in user_data:
        await message.answer(
            "Write /start"
        )
        return

    step = user_data[user_id]["step"]

    question = QUESTIONS[step]

    user_data[user_id]["answers"][question] = message.text

    step += 1
    user_data[user_id]["step"] = step

    if step < len(QUESTIONS):
        await message.answer(
            QUESTIONS[step]
        )
    else:

        save_user_answers(
            user_id=user_id,
            username=message.from_user.username or "",
            answers_dict=user_data[user_id]["answers"]
        )

        del user_data[user_id]

        await message.answer(
            "Thank you all answers collected."
        )


async def main():
    create_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
    #On first start starting uncomment next line
    #create_db()