from fastapi import FastAPI
from .schemas import MassInput, MassOutput

app = FastAPI(title="Mass Estimation API")

@app.get("/healthz")

def health():
    return {"status": "ok"}

@app.get("/")

def root():
    return {"message": "Welcome to the Mass Estimation API"}

def _predict_mass(x: MassInput) -> float:
    return 0.005 * x.mtow + 2 * x.lug_d_mm + 5 * x.lug_t_mm

@app.post("/predict", response_model=MassOutput)
def predict(payload: MassInput):
    y = _predict_mass(payload)
    return MassOutput(predicted_mass_g=round(y,3))

