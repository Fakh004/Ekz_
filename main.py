import uvicorn
from fastapi import FastAPI
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session


app = FastAPI()

security = HTTPBearer()
blacklist_token = set()




if __name__ == "__main__":
    uvicorn.run("main:app", host="localhost", port=8000, reload=True)

