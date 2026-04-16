"""LangChain + OpenAI service with conversation memory."""

from typing import Dict
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory


class LangChainService:
    """Manages LangChain conversations with per-user memory."""

    def __init__(self):
        from src.config import config

        api_key = config.OPENAI_API_KEY
        model = config.OPENAI_MODEL

        self._llm = ChatOpenAI(
            api_key=api_key,
            model=model,
            temperature=0.7,
        )

        self._prompt = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    "You are a helpful AI assistant in Microsoft Teams. Be concise and friendly.",
                ),
                MessagesPlaceholder(variable_name="history", optional=True),
                ("human", "{input}"),
            ]
        )

        self._chain = self._prompt | self._llm | StrOutputParser()
        self._histories: Dict[str, InMemoryChatMessageHistory] = {}

        self._chain_with_history = RunnableWithMessageHistory(
            self._chain,
            self._get_session_history,
            input_messages_key="input",
            history_messages_key="history",
        )

    def _get_session_history(self, session_id: str) -> InMemoryChatMessageHistory:
        if session_id not in self._histories:
            self._histories[session_id] = InMemoryChatMessageHistory()
        return self._histories[session_id]

    async def chat(self, conversation_id: str, user_message: str) -> str:
        response = await self._chain_with_history.ainvoke(
            {"input": user_message},
            config={"configurable": {"session_id": conversation_id}},
        )
        return response


_service = None


def get_service() -> LangChainService:
    global _service
    if _service is None:
        _service = LangChainService()
    return _service
