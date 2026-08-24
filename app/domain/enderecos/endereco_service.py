from app.domain.enderecos.dto.criar_endereco_dto import CriarEnderecoDTO
from app.domain.enderecos.endereco import Endereco
from app.domain.enderecos.endereco_errors import EnderecoNotFoundError
from app.domain.enderecos.geocoding_service import GeocodingService
from app.domain.enderecos.interfaces.endereco_repository import EnderecoRepository
from uuid6 import uuid7


class EnderecoService:
    def __init__(self, repository: EnderecoRepository, geocoding_service: GeocodingService) -> None:
        self.repository = repository
        self.geocoding_service = geocoding_service

    async def get_por_usuario(self, usuario_id: str) -> Endereco:
        endereco = await self.repository.find_by_usuario_id(usuario_id)
        if not endereco:
            raise EnderecoNotFoundError("Endereco do usuario nao encontrado")
        return endereco

    async def get_por_comunidade(self, comunidade_id: str) -> Endereco:
        endereco = await self.repository.find_by_comunidade_id(comunidade_id)
        if not endereco:
            raise EnderecoNotFoundError("Endereco da comunidade nao encontrado")
        return endereco

    async def get_por_vendedor(self, vendedor_id: str) -> Endereco:
        endereco = await self.repository.find_by_vendedor_id(vendedor_id)
        if not endereco:
            raise EnderecoNotFoundError("Endereco do vendedor nao encontrado")
        return endereco

    async def _resolver_coordenadas(self, dto: CriarEnderecoDTO) -> tuple[float | None, float | None]:
        latitude, longitude = dto.get("latitude"), dto.get("longitude")

        # Sem coordenadas informadas (ou 0,0 legado): geocodifica a partir do endereço.
        precisa_geocodificar = (
            latitude is None or longitude is None or (latitude == 0 and longitude == 0)
        )
        if not precisa_geocodificar:
            return latitude, longitude

        coordenadas = await self.geocoding_service.geocodificar(
            rua=dto["rua"],
            numero=dto["numero"],
            bairro=dto["bairro"],
            cidade=dto["cidade"],
            estado=dto["estado"],
        )
        if coordenadas:
            return coordenadas
        return latitude, longitude

    async def criar_ou_atualizar_para_usuario(self, usuario_id: str, dto: CriarEnderecoDTO) -> Endereco:
        latitude, longitude = await self._resolver_coordenadas(dto)

        existente = await self.repository.find_by_usuario_id(usuario_id)
        if existente:
            endereco = existente.model_copy(update={
                "latitude": latitude,
                "longitude": longitude,
                "cep": dto["cep"],
                "cidade": dto["cidade"],
                "rua": dto["rua"],
                "numero": dto["numero"],
                "bairro": dto["bairro"],
                "estado": dto["estado"],
            })
            await self.repository.update(endereco)
            return endereco

        endereco = Endereco(
            id=str(uuid7()),
            usuario_id=usuario_id,
            comunidade_id=None,
            latitude=latitude,
            longitude=longitude,
            cep=dto["cep"],
            cidade=dto["cidade"],
            rua=dto["rua"],
            numero=dto["numero"],
            bairro=dto["bairro"],
            estado=dto["estado"],
        )
        await self.repository.save(endereco)
        return endereco

    async def criar_ou_atualizar_para_comunidade(self, comunidade_id: str, dto: CriarEnderecoDTO) -> Endereco:
        latitude, longitude = await self._resolver_coordenadas(dto)

        existente = await self.repository.find_by_comunidade_id(comunidade_id)
        if existente:
            endereco = existente.model_copy(update={
                "latitude": latitude,
                "longitude": longitude,
                "cep": dto["cep"],
                "cidade": dto["cidade"],
                "rua": dto["rua"],
                "numero": dto["numero"],
                "bairro": dto["bairro"],
                "estado": dto["estado"],
            })
            await self.repository.update(endereco)
            return endereco

        endereco = Endereco(
            id=str(uuid7()),
            usuario_id=None,
            comunidade_id=comunidade_id,
            latitude=latitude,
            longitude=longitude,
            cep=dto["cep"],
            cidade=dto["cidade"],
            rua=dto["rua"],
            numero=dto["numero"],
            bairro=dto["bairro"],
            estado=dto["estado"],
        )
        await self.repository.save(endereco)
        return endereco

    async def criar_ou_atualizar_para_vendedor(self, vendedor_id: str, dto: CriarEnderecoDTO) -> Endereco:
        latitude, longitude = await self._resolver_coordenadas(dto)

        existente = await self.repository.find_by_vendedor_id(vendedor_id)
        if existente:
            endereco = existente.model_copy(update={
                "latitude": latitude,
                "longitude": longitude,
                "cep": dto["cep"],
                "cidade": dto["cidade"],
                "rua": dto["rua"],
                "numero": dto["numero"],
                "bairro": dto["bairro"],
                "estado": dto["estado"],
            })
            await self.repository.update(endereco)
            return endereco

        endereco = Endereco(
            id=str(uuid7()),
            usuario_id=None,
            comunidade_id=None,
            vendedor_id=vendedor_id,
            latitude=latitude,
            longitude=longitude,
            cep=dto["cep"],
            cidade=dto["cidade"],
            rua=dto["rua"],
            numero=dto["numero"],
            bairro=dto["bairro"],
            estado=dto["estado"],
        )
        await self.repository.save(endereco)
        return endereco
