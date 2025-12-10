import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

from models.rating.inference import is_negative_comment
from models.embeddings.inference import get_embedding
from database.database import add_to_db

API_TOKEN = "8547962400:AAHTlGMOVfdZTJ51w-LTPqa7xqeXW6s-xac"

bot = Bot(token = API_TOKEN)
dp = Dispatcher(storage=MemoryStorage())


# --- FSM ---
class ReviewState(StatesGroup):
    waiting_for_review = State()


# --- Клавиатура ---
def main_menu():
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="📝 Написать отзыв")],
            [KeyboardButton(text="📂 Посмотреть типы отзывов")],
        ],
        resize_keyboard=True,
    )


# --- Старт ---
@dp.message(Command("start"))
async def start_handler(message: types.Message):
    await message.answer(
        "Привет! Я бот для сбора отзывов.\nВыберите действие:",
        reply_markup=main_menu()
    )


# --- Написать отзыв ---
@dp.message(lambda m: m.text == "📝 Написать отзыв")
async def ask_review(message: types.Message, state: FSMContext):
    await message.answer("Введите текст вашего отзыва:")
    await state.set_state(ReviewState.waiting_for_review)


@dp.message(ReviewState.waiting_for_review)
async def process_review(message: types.Message, state: FSMContext):
    user_review = message.text.strip()
    loop = asyncio.get_event_loop()
    is_negative = await loop.run_in_executor(None, is_negative_comment, user_review)
    if is_negative:
        generic_answer = "Ваш отзыв был расценен как негативный"
        emb = await loop.run_in_executor(None, get_embedding, user_review)
        await loop.run_in_executor(None, add_to_db, user_review, emb)
    else:
        generic_answer = "Ваш отзыв был расценен как положительный"
    print("Получен отзыв:", user_review)

    await message.answer(
        generic_answer,
        reply_markup=main_menu()
    )

    await state.clear()


# --- Типы отзывов (заглушка) ---
@dp.message(lambda m: m.text == "📂 Посмотреть типы отзывов")
async def show_review_types(message: types.Message):
    await message.answer("Доступные типы отзывов:\n• Позитивные\n• Нейтральные\n• Негативные\n(логика вывода — на вашей стороне)")


# --- Запуск ---
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
