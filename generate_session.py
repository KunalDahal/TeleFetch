"""Interactively generate a Pyrofork session string for Telefetch."""

from getpass import getpass

from pyrogram import Client


def main() -> None:
    try:
        api_id = int(input("API ID: ").strip())
    except ValueError as exc:
        raise SystemExit("API ID must be an integer.") from exc

    api_hash = getpass("API hash: ").strip()
    if not api_hash:
        raise SystemExit("API hash is required.")

    with Client(
        "telefetch-session-generator",
        api_id=api_id,
        api_hash=api_hash,
        in_memory=True,
    ) as client:
        session_string = client.export_session_string()

    print("\nSESSION_STRING:")
    print(session_string)
    print("\nKeep this value private; it grants access to your Telegram account.")


if __name__ == "__main__":
    main()
