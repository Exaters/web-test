import uvicorn
from Cat import Cat as cat_data_class
from crud import get_cat_by_id, add_cat
from database import init_db
from fastapi import FastAPI, Form
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def index():
    return {"message": "Hello World"}

@app.post("/postworld")
async def post_world():
    return {"message": "Hello World"}

@app.get("/calc")
async def calc(a: int, b: int):
    return {"result": a + b}


@app.get("/get_cat")
async def get_cat(cat_id: int):
    cat: cat_data_class = get_cat_by_id(cat_id=cat_id)
    return {"id": cat.id, "name": cat.name, "breed": cat.breed}



@app.post("/add_cat")
async def add_cat_method(
    name: str = Form(...),
    breed: str = Form(...)
):
    add_cat(name=name, breed=breed)
    return {"message": "Cat created"}

if __name__ == "__main__":
    init_db()
    uvicorn.run(app, host="0.0.0.0", port=8000)
