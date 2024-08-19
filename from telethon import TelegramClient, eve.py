import telethon
from telethon import TelegramClient, events
from telethon.errors import ChatAdminRequiredError, FloodWaitError
import asyncio

# Замените значения на ваши данные
api_id = 28467286  # Ваш API ID
api_hash = '9733b85079fc1dc18cf0c9f26d133646your_api_hash'  # Ваш API Hash
phone_number = '+998973251822'  # Ваш номер телефона

# Создаем экземпляр клиента
client = TelegramClient('session_name', api_id, api_hash)

@client.on(events.NewMessage)
async def handler(event):
    try:
        # Проверка, является ли сообщение личным
        if event.is_private:
            sender = await event.get_sender()
            if sender.id != (await client.get_me()).id:  # Убедимся, что это не собственное сообщение
                response = "Thank you for your message! This is an automated response."
                await event.reply(response)
        else:
            print("Игнорирование сообщения, так как оно не из личного чата.")
    except ChatAdminRequiredError:
        print("Не хватает прав для отправки сообщений в этот чат.")
    except FloodWaitError as e:
        print(f"Слишком много запросов. Ожидание 10 секунд.")
        await asyncio.sleep(e.seconds)
    except Exception as e:
        print(f"Произошла ошибка: 10")

async def main():
    await client.start(phone_number)
    print("Client is running...")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())
