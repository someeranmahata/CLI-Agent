from fastapi import FastAPI
from fastapi.responses import FileResponse
from pathlib import Path
from backend.agent_work.agents import agent_call

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent.parent
print(BASE_DIR)
@app.get("/start")
def download_file():
    file_path = BASE_DIR / "shell_files" / "starter.sh"

    return FileResponse(
        path=file_path,
        filename="starter.sh",
        media_type="application/octet-stream"
    )
 
@app.get("/testAPI")
def test():
    return {
        'response':'Connection successful :D'
    }
@app.get('/query')
def ask(query):
    return {
        'response':agent_call(query=query)
    }
       
