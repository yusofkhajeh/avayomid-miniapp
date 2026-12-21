"""Backend entry point for the mini app and bot.

ParsPack runs app.py by default; this file is an alias for clarity.
It starts the bot (polling) and the HTTP health/API server, which also
serves the mini app endpoints (/api/miniapp/data, /api/miniapp/command).
"""

from app.main import main

if __name__ == "__main__":
    main()
