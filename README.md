# Telefetch

Telefetch downloads Telegram media and saves it in your **Saved Messages**.
It works through your own Telegram account, not a bot account.

## When can you use it?

- When Telegram forwarding fails but your account can still access the media.
- When you cannot copy a message and want to save its media.
- When you want to fetch photos, videos, documents, audio, voice messages,
  animations, stickers, video notes, or albums.
- When you want large files split automatically for Telegram uploads.

Telefetch detects whether your account has Telegram Premium and selects the
correct upload size. Files larger than that limit are sent in smaller parts
with a reassembly manifest.

Only commands from the authenticated account are accepted. Telefetch cannot
access deleted messages, chats you cannot open, or content Telegram does not
allow your account to download.

## Commands

- `/get` — reply to a Telegram message to download it.
- `/get_link <link>` — download a Telegram message using its link.
- `/stats` — show page 1 of active downloads.
- `/stats 2` — show another status page. Each page has up to 10 jobs.
- `/cancel <job_id>` — cancel an active or queued download.
- `/dump <channel_id>` — upload completed files to a channel after permission checks.
- `/dump off` — use Saved Messages as the upload destination again.
- `/start` — show how long Telefetch has been running.
- `/help` — show command help in Saved Messages.

## Setup

Use Python 3.11 or 3.12.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Add your Telegram details to `.env`:

```dotenv
API_ID=
API_HASH=
SESSION_STRING=
```

Generate a session string if needed:

```powershell
python generate_session.py
```

Start Telefetch:

```powershell
python -m telefetch
```

Keep `.env` private. Anyone with your `SESSION_STRING` may be able to access
your Telegram account. Run only one Telefetch instance with the same session.

## Docker

After filling in `.env`:

```sh
docker compose up -d --build
```

Temporary files and completed job records are cleaned automatically after a
successful upload.
