from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()

def calc_result(marks):
    if marks >=40:
        return "Pass"
    else:
        return "Fail"
    

@app.get("/result/{marks}")
def get_result(marks:int):
    res = calc_result(marks)
    return {
        "marks": marks, 
        "result": res
        }

class data(BaseModel):
    a: int
    b: int

def add(a,b):
    return a+b

@app.get("/add")
def get_add(data:data):
    res = add(data.a,data.b)
    return {
        "a": data.a, 
        "b": data.b,
        "result": res
        }   