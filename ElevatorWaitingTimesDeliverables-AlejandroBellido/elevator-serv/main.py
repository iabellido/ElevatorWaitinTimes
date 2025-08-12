
import uvicorn
import logging
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from routes.api import router as api_router

logging.basicConfig(filename='/Proyectos/logs/elevator-serv.log', encoding='utf-8', level=logging.DEBUG)

app = FastAPI()

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)

if __name__ == '__main__':
    uvicorn.run("main:app", host='127.0.0.1', port=8086, log_level="info", reload=True)
    print("running")
    logging.info("corriendo")
