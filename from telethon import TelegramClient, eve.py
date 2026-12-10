import asyncio
from telethon import TelegramClient, events
from telethon.errors import ChatAdminRequiredError, FloodWaitError

phone_number = input("Please input your number: ")
print("Now you will need to input the data you got from Telegram Core:")
api_id = int(input("Please input your ID: "))
api_hash = input("Please input your hash: ")

client = TelegramClient('session_name', api_id, api_hash)

@client.on(events.NewMessage)
async def handler(event):
    try:
        if event.is_private:
            sender = await event.get_sender()
            if sender and sender.id != (await client.get_me()).id:
                response = "Thank you for your message! This is an automated response."
                await event.reply(response)
        else:
            print("Ignoring message because it is not from a private chat.")
    except ChatAdminRequiredError:
        print("Insufficient permissions to send messages to this chat.")
    except FloodWaitError as e:
        print(f"Too many requests. Waiting {e.seconds} seconds.")
        await asyncio.sleep(e.seconds)
    except Exception as e:
        print(f"An error occurred: {e}")

async def main():
    await client.start(phone_number)
    print("Client is running...")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())
