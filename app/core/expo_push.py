import httpx
from typing import List, Dict, Any

async def send_expo_push_notifications(messages: List[Dict[str, Any]]) -> None:
    """
    Sends push notifications using Expo's push API.
    messages format: [{"to": "ExponentPushToken[...]", "title": "...", "body": "...", "data": {...}}]
    """
    if not messages:
        return
        
    url = "https://exp.host/--/api/v2/push/send"
    headers = {
        "Accept": "application/json",
        "Accept-encoding": "gzip, deflate",
        "Content-Type": "application/json",
    }
    
    async with httpx.AsyncClient() as client:
        try:
            response = await client.post(url, headers=headers, json=messages)
            response.raise_for_status()
            # print("Push notification response:", response.json())
        except Exception as e:
            # Em um sistema em produção seria melhor logar isso de forma apropriada
            print(f"Failed to send push notification: {e}")
