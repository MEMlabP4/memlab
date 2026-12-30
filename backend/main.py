from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import subprocess
import json
import os

app = FastAPI(title="MemLab OS Simulator API", version="1.0.0")

class SimulationRequest(BaseModel):
    frames: int = 3
    pages: list[int] = [7, 0, 1, 2, 0, 3, 0, 4]

@app.get("/")
def root():
    return {"message": "MemLab OS API is running!", "status": "ok"}

@app.post("/simulate/fifo")
def run_fifo_simulation(req: SimulationRequest):
    if req.frames <= 0 or not req.pages:
        raise HTTPException(status_code=400, detail="Frames must be > 0 and pages cannot be empty.")

    pages_str = ",".join(map(str, req.pages))
    binary_path = "./memlab"

    if not os.path.exists(binary_path):
        raise HTTPException(status_code=500, detail="C++ binary ./memlab not found. Compile core/memlab.cpp first.")

    try:
        result = subprocess.run(
            [binary_path, str(req.frames), pages_str],
            capture_output=True,
            text=True,
            check=True
        )
        return json.loads(result.stdout)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
