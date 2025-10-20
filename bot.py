import random
import logging
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, FSInputFile
from aiogram.filters import Command

logging.basicConfig(level=logging.INFO)
print("✅ Бот запускается...")

API_TOKEN = '8195074771:AAHD4NEt--ks3bPM8zYvnINg7mIiJeCpS8E'

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

word_image_dict = {
    'Кино иллюзион(халява)': 'кино.jpg',
    'Кино под открытым небом': 'кино депо.jpg',
    'Остров мечты': 'остров мечты.jpg',
    'Павильон Космос ВДНХ(куда мы хотели, но было уже поздно)': 'космос.jpg',
    'Большой театр(или другой)': 'театр!!!.jpg',
    'Смотровая площадка РАН': 'смотровая площадка ран.jpg',
    'Трамвай 39,25, крутой маршрут': 'трамвай.jpg',
    'Яндекс музей!': 'яндекс музей(прикольно).jpg',
    'Парящий дом где сити ': 'парящий дом.jpg',
    'Речной трамвай': 'речной трамвай.jpg',
    'Выпивание, культурное и не очень))))': 'алк.jpg',
    'Ваганьковское кладбище': 'ваг.jpg',
    'Парк Горького': 'горького.jpg',
    'Совместный кукинг!! вообще любой, хоть так же макароны сварить))': 'кукинг.jpg',
    'Мещерский парк и другие': 'мещерский.jpg',
    'Моментальный массаж': 'массаж.jpg',
    'Покровское Стрешнево и трамвай 6': 'трамвай 6.jpg',
}

# 🎯 Дополнительные сообщения, которые бот может прислать после фото
extra_messages = [
    "Я тебя люблю, Степочка!❤️",
    "Пойдем??",
    "Можем и в несколько мест сразу):))",
    "От меня массаж бонусом💋💋",
    "Ты у меня самый самый лучший, Степашик💋🥹",
    "Как тебе такой вариант?",
    "И обязательно приготовлю тебе ужин💋",
    "Люблю тебя сильно сильно, мой дорогой!!!💋💋💋💋"
]

keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎲 Сюда!")]
    ],
    resize_keyboard=True
)

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    await message.answer("Куда пойдем, любимый?", reply_markup=keyboard)

@dp.message(lambda message: message.text == "🎲 Сюда!")
async def send_word_with_image(message: types.Message):
    word = random.choice(list(word_image_dict.keys()))
    photo_path = word_image_dict[word]

    try:
        photo = FSInputFile(photo_path)
        await message.answer_photo(photo=photo, caption=f"🔤 Сюда!!: {word}")

        # 🧠 Случайный шанс прислать дополнительное сообщение (например, 50%)
        if random.random() < 0.35:
            extra = random.choice(extra_messages)
            await message.answer(extra)

    except Exception as e:
        await message.answer(f"Ошибка при отправке фото: {e}")

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())

