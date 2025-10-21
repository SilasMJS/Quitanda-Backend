from fastapi import FastAPI
from .routes.bairros_router import router as router_bairros

app = FastAPI(title="Api Quitanda.com", version="1.0.0", description="API para gerenciamento de vendedores em bairros/comunidades.")

app.include_router(router_bairros)

