"""
Shared configuration
====================
"""
import os

# "gemini-flash-latest" always points to the current Flash model, so the
# template keeps working when Google retires a numbered version.
# Override with ADK_MODEL in .env (e.g. ADK_MODEL=gemini-2.5-pro).
MODEL = os.getenv("ADK_MODEL", "gemini-flash-latest")
