from pydantic import BaseModel, Field

class CriarProdutoVendedorDTO(BaseModel):
    produto_id: str = Field(..., description="ID do produto base")
    preco: float = Field(..., description="Preço de venda")
    estoque: int = Field(..., description="Quantidade em estoque")
    imagem_url: str | None = Field(None, description="URL ou Base64 da foto personalizada")

class AtualizarProdutoVendedorDTO(BaseModel):
    preco: float | None = Field(None, description="Novo preço de venda")
    estoque: int | None = Field(None, description="Nova quantidade em estoque")
    imagem_url: str | None = Field(None, description="Nova URL ou Base64 da foto")
    status: str | None = Field(None, description="Novo status do produto")
