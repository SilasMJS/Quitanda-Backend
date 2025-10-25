from fastapi import FastAPI
from presentation.api.v1.endpoints import users

app = FastAPI()


app.include_router(users.router, prefix='/api/v1/users', tags=["users"])

@app.get('/')
async def root():
    
    return {
        'hello': 'world'
    }