# FastAPI URL Shortener (L3 Demo)

A clean, modular URL shortener service built with FastAPI and Tortoise ORM.

## Project Structure

- **main.py**: Application entry point and route definitions.
- **models.py**: Database models (Tortoise ORM).
- **schemas.py**: Pydantic models for request/response validation.
- **utils.py**: Business logic (Slug generation, QR code).
- **config.py**: Configuration settings.
- **templates/**: HTML templates for the UI.

## Features

- Generate random short links (e.g., `http://domain/x7z9a`).
- QR Code generation.
- Visit statistics (basic view count).
- SQLite database support.

## Installation & Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt

2. Run the server:
   ```bash
   python main.py
