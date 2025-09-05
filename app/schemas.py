from pydantic import BaseModel, Field

class MassInput(BaseModel):
    mtow: float = Field(gt=0, description="Maximum Takeoff Weigth in lbs")
    lug_d_mm: float = Field(gt=0, description="lug diamter in mm")
    lug_t_mm: float = Field(gt=0, description="lug thickness in mm")

class MassOutput(BaseModel):
    predicted_mass_g: float 
    