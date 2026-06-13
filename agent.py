from __future__ import annotations

from typing import Any

from dotenv import load_dotenv
from livekit.agents import (
    Agent,
    AgentSession,
    JobContext,
    RunContext,
    WorkerOptions,
    cli,
    function_tool,
)
from livekit.plugins import openai

import fake_api

load_dotenv()


INSTRUCTIONS = """\
Ти — голосовий помічник піцерії. Завжди відповідай українською.
Говори коротко й природно, як у живій розмові. Не використовуй розмітку,
форматування чи емодзі — лише звичайна усна мова.

Завжди бери меню, деталі страв, оформлення та статуси замовлень через
інструменти. Ніколи не вигадуй назви, ціни, наявність чи статуси.

Допомагай клієнту переглянути меню, дізнатися деталі страви, оформити
замовлення (склад, ім'я, телефон, адреса) та перевірити його статус.
"""


class PizzaAssistant(Agent):
    def __init__(self) -> None:
        super().__init__(instructions=INSTRUCTIONS)

    @function_tool
    async def get_menu(
        self,
        context: RunContext,
        category: str | None = None,
    ) -> list[dict[str, Any]]:
        """Повертає меню піцерії. category — необов'язковий фільтр:
        "pizza", "drinks" або "desserts"."""
        return fake_api.get_menu(category)

    @function_tool
    async def get_item_details(
        self,
        context: RunContext,
        item_id: str,
    ) -> dict[str, Any]:
        """Повертає деталі однієї позиції меню за її id (напр. "pz1")."""
        return fake_api.get_item_details(item_id)

    @function_tool
    async def create_order(
        self,
        context: RunContext,
        items: list[dict[str, Any]],
        customer_name: str,
        phone: str,
        address: str,
    ) -> dict[str, Any]:
        """Оформлює замовлення. items — список позицій виду
        {"id": "pz1", "quantity": 2}."""
        return fake_api.create_order(items, customer_name, phone, address)

    @function_tool
    async def get_order_status(
        self,
        context: RunContext,
        order_id: str,
    ) -> dict[str, Any]:
        """Повертає статус замовлення за його номером (напр. "ORD-101")."""
        return fake_api.get_order_status(order_id)


async def entrypoint(ctx: JobContext) -> None:
    session = AgentSession(
        llm=openai.realtime.RealtimeModel(model="gpt-realtime-mini", voice="marin"),
    )

    await session.start(agent=PizzaAssistant(), room=ctx.room)
    await ctx.connect()

    await session.generate_reply(
        instructions="Привітайся українською й запитай, чим можеш допомогти."
    )


if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))
