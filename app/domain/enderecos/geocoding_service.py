import httpx


class GeocodingService:
    """Converte um endereço em coordenadas usando o Nominatim (OpenStreetMap)."""

    NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"

    async def geocodificar(
        self, rua: str, numero: str, bairro: str, cidade: str, estado: str
    ) -> tuple[float, float] | None:
        query = f"{rua}, {numero}, {bairro}, {cidade}, {estado}, Brasil"
        params = {"q": query, "format": "json", "limit": 1, "countrycodes": "br"}
        headers = {"User-Agent": "QuitandaApp/1.0 (contato@quitanda.com)"}

        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(self.NOMINATIM_URL, params=params, headers=headers)
                response.raise_for_status()
                resultados = response.json()
        except (httpx.HTTPError, ValueError):
            return None

        if not resultados:
            return None

        try:
            return float(resultados[0]["lat"]), float(resultados[0]["lon"])
        except (KeyError, TypeError, ValueError):
            return None
