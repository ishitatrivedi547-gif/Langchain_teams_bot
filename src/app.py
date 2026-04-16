import asyncio
from aiohttp import web
from botbuilder.core import BotFrameworkAdapter, BotFrameworkAdapterSettings
from botbuilder.core.integration import aiohttp_error_middleware
from botbuilder.schema import Activity

from .config import Config
from .bot import TeamsBot

config = Config()

adapter_settings = BotFrameworkAdapterSettings(
    app_id=config.APP_ID,
    app_password=config.APP_PASSWORD,
)
adapter = BotFrameworkAdapter(adapter_settings)
bot = TeamsBot()


async def on_messages(req: web.Request) -> web.Response:
    body = await req.json()
    activity = Activity().deserialize(body)
    auth_header = req.headers.get("Authorization", "")

    async def call_bot(turn_context):
        await bot.on_turn(turn_context)

    await adapter.process_activity(activity, auth_header, call_bot)
    return web.Response(status=200)


routes = web.RouteTableDef()
routes.post("/api/messages")(on_messages)

app = web.Application(middlewares=[aiohttp_error_middleware])
app.add_routes(routes)

if __name__ == "__main__":
    mode = "LOCAL (no Azure credentials)" if not config.APP_ID else "PRODUCTION"
    print("=" * 50)
    print(f"  Mode: {mode}")
    print(f"  Server: http://localhost:{config.PORT}")
    print(f"  Endpoint: http://localhost:{config.PORT}/api/messages")
    print("=" * 50)
    if not config.APP_ID:
        print("  Leave App ID/Password EMPTY in Emulator")
    print("  Press Ctrl+C to stop.")
    print("=" * 50)
    web.run_app(app, host="0.0.0.0", port=config.PORT)
