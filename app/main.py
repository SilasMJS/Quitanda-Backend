from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware

from app.domain.error import DomainError
from app.routers.auth import AuthRouter
from app.routers.comunidades import ComunidadesRouter
from app.routers.pedidos import PedidosRouter
from app.routers.produtos import ProdutosRouter
from app.routers.usuarios import UsuariosRouter
from app.routers.vendedores import VendedoresRouter
from app.routers.postagens import router as PostagensRouter
from app.database import sessionmanager

from fastapi.staticfiles import StaticFiles
import os

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    if sessionmanager._engine is not None:
        await sessionmanager.close()
        
app = FastAPI(lifespan=lifespan)

os.makedirs("storage", exist_ok=True)
app.mount("/storage", StaticFiles(directory="storage"), name="storage")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


from app.routers.public_web import PublicWebRouter
from app.routers.uploads import UploadsRouter

from app.routers.categorias import router as CategoriasRouter
from app.routers.tipos_comunidades import router as TiposComunidadeRouter
from app.routers.suporte import router as SuporteRouter
from app.routers.atividades import AtividadesRouter

app.include_router(AuthRouter())
app.include_router(UsuariosRouter())
app.include_router(VendedoresRouter())
app.include_router(ProdutosRouter())
app.include_router(ComunidadesRouter())
app.include_router(PedidosRouter())
app.include_router(PostagensRouter)
app.include_router(PublicWebRouter)
app.include_router(UploadsRouter())
app.include_router(CategoriasRouter)
app.include_router(TiposComunidadeRouter)
app.include_router(SuporteRouter)
app.include_router(AtividadesRouter())

from sqlalchemy.exc import IntegrityError
from starlette.exceptions import HTTPException as StarletteHTTPException
from app.core.exceptions import (
    domain_exception_handler,
    validation_exception_handler,
    integrity_exception_handler,
    global_exception_handler,
    http_exception_handler
)

app.add_exception_handler(DomainError, domain_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(IntegrityError, integrity_exception_handler)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(Exception, global_exception_handler)

@app.get("/")
async def read_root():
    return {"Hello": "World"}
