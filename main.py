# This is a sample Python script.
from fastapi import FastAPI
from enum import Enum

class ModelName(str,Enum):
    llm = "llm"
    cnn = "alexnet"
    tts = "Indica"


app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}
# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
@app.get("/inu/{key}")
async def inu(key:str):
    return {"key": key}

@app.get("/h/{key}")
async def root(key:int):
    return {"key": key}


@app.get("/users/me")
async def me():
    return {"user_id": "current me"}

@app.get("/users/{user_id}")
async def users(user_id:str):
    return {"user_id": user_id}


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    if model_name is ModelName.llm:
        return {"model_name": model_name, "message": "gpt from scratch"}
    if model_name.value == "alexnet":
        return {"model_name": model_name, "message": "cv bootcamp ?"}
    if model_name.value == "Indica":
        return {"model_name": model_name, "message" : "Indica triggered"}
    return {"model_name": model_name, "message": "No such model"}

@app.get("/files/{file_path:path}")
async def read_file(file_path: str):
    return {"file_path": file_path}















def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
