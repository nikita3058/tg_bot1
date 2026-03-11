from aiogram import Router, F
from aiogram.filters import CommandStart, Command
from aiogram.types import Message
import logging
import string

b = {
    "А": "A", "Б": "B", "В": "V",
    "Г": "G", "Д": "D", "Е": "E",
    "Ё": "E", "Ж": "ZH", "З": "Z",
    "И": "I", "Й": "I", "К": "K",
    "Л": "L", "М": "M", "Н": "N",
    "О": "O", "П": "P", "Р": "R",
    "С": "S", "Т": "T", "У": "U",
    "Ф": "F", "Х": "KH", "Ц": "TS",
    "Ч": "CH", "Ш": "SH", "Щ": "SHCH",
    "Ы": "Y", "Ъ": "IE", "Ь": "",
    "Э": "E", "Ю": "IU", "Я": "IA"
}
router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    user_name = message.from_user.full_name
    user_id = message.from_user.id
    logging.info(f"{user_name} {user_id} запустил бота!")
    await message.answer(f"""привет {user_name}!
это телеграм-бот, который принимает в качестве сообщений ФИО в кириллице
и отдаёт ФИО на латинице в соответствии с Приказом
МИД России от 12.02.2020 № 2113"""
)

@router.message()
async def latin(message: Message):
    user_name = message.from_user.full_name
    user_id = message.from_user.id
    text = message.text
    logging.info(f"{user_name} {user_id}: {text}")
    r = ""
    for i in text.upper():
        if i == " ":
            r += i
        elif i in string.punctuation:
            r += i
        elif i not in b:
            r += i
        else:
            r += b[i]
    await message.answer(r.title())
