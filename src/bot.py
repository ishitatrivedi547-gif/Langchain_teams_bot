from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ChannelAccount

from .langchain_service import get_service


class TeamsBot(ActivityHandler):
    """Microsoft Teams bot that uses LangChain for AI responses."""

    async def on_members_added_activity(
        self, members_added: list[ChannelAccount], turn_context: TurnContext
    ):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity(
                    "Hi! I'm your AI assistant powered by LangChain. "
                    "Send me a message and I'll help you out!"
                )

    async def on_message_activity(self, turn_context: TurnContext):
        user_message = turn_context.activity.text
        conversation_id = turn_context.activity.conversation.id

        try:
            response = await get_service().chat(conversation_id, user_message)
            await turn_context.send_activity(response)
        except Exception as e:
            print(f"Error: {e}")
            await turn_context.send_activity(
                "Sorry, I ran into an error processing your request. Please try again."
            )
