from fastapi import FastAPI
from pydantic import BaseModel
from backend import chain

app = FastAPI()

class ProductRequest(BaseModel):
    product: str

@app.post("/get_features/")
def get_features(data: ProductRequest):
    result = chain.invoke({"product": data.product})
    return {"features": result}
