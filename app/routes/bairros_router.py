from fastapi import APIRouter

router = APIRouter(prefix="/bairros", tags=["Bairros"])

@router.get("/")
async def read_bairros():
    return {"message": "List of bairros"}

@router.post("/")
async def create_bairro(bairro: str):
    return {"message": f"Bairro {bairro} created"}

@router.get("/{bairro_id}")
async def read_bairro(bairro_id: int):
    return {"message": f"Details of bairro {bairro_id}"}

@router.put("/{bairro_id}")
async def update_bairro(bairro_id: int, bairro: str):
    return {"message": f"Bairro {bairro_id} updated to {bairro}"}

@router.delete("/{bairro_id}")
async def delete_bairro(bairro_id: int):
    return {"message": f"Bairro {bairro_id} deleted"}
