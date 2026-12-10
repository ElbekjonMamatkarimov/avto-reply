# Telegram Auto-Reply Userbot

A clean, asynchronous Python userbot built with **Telethon** that automatically responds to incoming private messages on your Telegram account while safely ignoring group chats, channels, and your own outgoing messages.

## Code Review & Architecture Highlights

This script is structured around Python's `asyncio` event loop and Telethon's event-driven architecture:

* **Targeted Event Filtering (`events.NewMessage`):** Listens for incoming updates in real time and filters them using `event.is_private`, preventing unwanted replies in group chats or channels.
* **Self-Loop Prevention:** Compares `sender.id` against `client.get_me().id` with a `sender` safety check to prevent infinite reply loops on your own messages or crashes on missing sender metadata.
* **Resilient Error Handling:**
* `FloodWaitError`: Respects Telegram API rate limits by pausing for `e.seconds` before continuing.
* `ChatAdminRequiredError`: Catches permission errors without stopping the client.
* **General Exception Catch-All:** Logs unexpected runtime errors while keeping the event loop running.


* **Persistent Session Management:** Stores authentication state in `session_name.session` after the first sign-in so later runs connect without re-entering a login code.

## Prerequisites

* **Python 3.7+** installed on your machine.
* An active **Telegram account**.
* Your personal **API ID** and **API Hash** from [my.telegram.org](https://my.telegram.org) under *API development tools*.

## Installation

1. Clone the repository or place the script in a project folder:
```bash
git clone https://github.com/yourusername/telegram-auto-reply.git
cd telegram-auto-reply

```


2. Install Telethon:
```bash
pip install telethon

```



## Usage

1. Run the script:
```bash
python main.py

```


Replace `main.py` with your actual script filename if different.
2. Enter your credentials when prompted in the terminal:
* **Phone Number:** Include your country code, for example `+998901234567`.
* **API ID:** Enter the numeric ID from Telegram Core.
* **API Hash:** Enter the string hash from Telegram Core.


3. Complete the one-time login verification code sent to your Telegram app. Once authenticated, the console prints `Client is running...` and listens for new messages.

## Customization

Edit the `response` string inside `handler(event)` to change the automated reply:

```python
response = "Thank you for your message! This is an automated response."

```

## Security & Best Practices

* **Keep Credentials Private:** Do not hardcode or publish your `api_id`, `api_hash`, or phone number in public repositories.
* **Ignore Session Files in Git:** Anyone with `session_name.session` can access your Telegram session. Add these entries to `.gitignore`:
```gitignore
*.session
*.session-journal

```


* **Use Responsibly:** Keep automated replies concise and avoid high-volume messaging that could trigger Telegram anti-spam limits.
