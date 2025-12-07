import asyncio
import app  # импортируем ваш основной файл

async def main():
    print("Запуск бота...")
    await app.bot.infinity_polling()

if __name__ == "__main__":
    asyncio.run(main())