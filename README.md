# Voice Pizza Agent (LiveKit + OpenAI Realtime)

## Description

A real-time voice AI assistant for a pizza restaurant. The agent talks to the
user by voice in Ukrainian, helps browse the menu, explains dishes, places
orders, and checks order status.

It is built as a test assignment using LiveKit Agents and the OpenAI Realtime
API. Business logic (menu and orders) lives in `fake_api.py` and is exposed to
the model through function calling.

## Tech Stack

- Python
- LiveKit Agents (Worker + AgentSession)
- OpenAI Realtime API (`gpt-realtime-mini`)
- Function calling via `fake_api.py`
- python-dotenv

## Features

The agent can:

- Show the full menu or a single category (pizza, drinks, desserts)
- Explain dish details (ingredients, price, availability)
- Take an order (items, customer name, phone, address)
- Check order status by number (e.g. `ORD-101`, `ORD-102`)

It always uses the tools below for data and does not invent menu items, prices,
or statuses.

### Tools (`fake_api.py`)

| Tool | Description |
|------|-------------|
| `get_menu(category?)` | Returns the menu, optionally filtered by `pizza`, `drinks`, or `desserts` |
| `get_item_details(item_id)` | Returns details for one item (ingredients, price, size, availability) |
| `create_order(items, customer_name, phone, address)` | Creates an order; `items` is a list of `{"id", "quantity"}` |
| `get_order_status(order_id)` | Returns the current status of an order |

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment variables

Create a `.env` file in the project root (see `.env.example`):

```env
OPENAI_API_KEY=your_openai_api_key
LIVEKIT_URL=your_livekit_url
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_api_secret
```

Variables are loaded automatically via python-dotenv. Do not commit `.env`.

## How to run

Console mode (talk to the agent locally through your microphone):

```bash
python agent.py console
```

Dev mode (run as a LiveKit worker and connect to a room):

```bash
python agent.py dev
```

## Example user phrases

- "Покажи меню."
- "Які у вас піци?"
- "Розкажи про Пепероні."
- "Хочу замовити дві Маргарити."
- "Мене звати Олег, телефон 0991234567, адреса вул. Центральна 12."
- "Який статус замовлення ORD-101?"

## Project structure

```
pizza_voice/
├── agent.py          # Voice agent: Worker + AgentSession + tools
├── fake_api.py       # Menu and orders business logic
├── requirements.txt  # Python dependencies
├── .env              # Secrets (not committed)
├── .env.example      # Template for required environment variables
└── README.md
```
