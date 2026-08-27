import logging
from typing import Any, Dict, List

import httpx

logger = logging.getLogger(__name__)


async def send_expo_push_notifications(messages: List[Dict[str, Any]]) -> None:
    """
    Sends push notifications using Expo's push API.
    messages format: [{"to": "ExponentPushToken[...]", "title": "...", "body": "...", "data": {...}}]
    """
    if not messages:
        return

    # Expo so toca som se "sound" vier explicito em cada mensagem.
    for message in messages:
        message.setdefault("sound", "default")

    url = "https://exp.host/--/api/v2/push/send"
    headers = {
        "Accept": "application/json",
        "Accept-encoding": "gzip, deflate",
        "Content-Type": "application/json",
    }

    # Timeout padrao do httpx e de 5s - insuficiente quando o Render acabou
    # de sair do modo ocioso (plano free) e a rede de saida ainda esta lenta.
    async with httpx.AsyncClient(timeout=20.0) as client:
        try:
            response = await client.post(url, headers=headers, json=messages)
            response.raise_for_status()
        except Exception:
            logger.exception("Falha ao chamar a API de push do Expo")
            return

    # A API do Expo responde HTTP 200 mesmo quando um ticket individual falha
    # (ex: token expirado/invalido) - o erro fica dentro do corpo da resposta.
    try:
        tickets = response.json().get("data", [])
    except Exception:
        logger.exception("Falha ao interpretar a resposta da API de push do Expo")
        return

    enviados = 0
    for message, ticket in zip(messages, tickets):
        if ticket.get("status") == "error":
            logger.warning(
                "Push notification falhou para %s: %s",
                message.get("to"),
                ticket.get("message"),
            )
        else:
            enviados += 1

    logger.info("Push do Expo: %d/%d mensagens aceitas", enviados, len(messages))
