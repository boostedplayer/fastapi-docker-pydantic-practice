from pydantic import BaseModel,Field, field_validator
from typing import List,Annotated
from fastapi import FastAPI,HTTPException
from fastapi.responses import JSONResponse
import numpy as np
import joblib as joblib

app =FastAPI(title='ML prediction')

model = joblib.load("best_adaboost_digits_model.joblib")
MODEL_VERSION = "1.0.0" #MLFLOW also seekhna h

class DigitInput(BaseModel):
    pixels: Annotated[List[float],Field(description="64 values of pixels between 0.0-1.0",strict=True, max_length=64,min_length=64)]
    @field_validator('pixels')
    @classmethod
    def validate_pixels(cls,v):
        if len(v.pixels) != 64:
            raise ValueError('Must be exactly 64 pixels')
        if any(p < 0.0 or p > 1.0 for p in v.pixels):
            raise ValueError('Pixels must be 0.0-1.0')
        return v
    
class DigitPrediction(BaseModel):
    digit: Annotated[int,Field(description="predicted value in between 0-9",ge=0,le=9,strict=True)]
    confidence: Annotated[float, Field(description="Model confidence (0.0-1.0)", ge=0.0, le=1.0)]


@app.get('/')
def home(): #human readable 
    return {"message ":"MNIST dataset inference prediction api"}

@app.get('/health') # aws or kubernetes jaisi websites hits here.
def health_check(): #machine readable , usually aws and kubernetes hits on these endpoints to check health status
    return {"status":"ok","version":MODEL_VERSION,"model_loaded": model is not None}


@app.post('/predict',response_model=DigitPrediction) #better, can use this as for strict responses
async def predict_digit(data: DigitInput):

    pixel_array = np.array(data.pixels).reshape(1,-1)
    prediction = model.predict(pixel_array)[0]
    probabilities = model.predict_proba(pixel_array)[0]
    confidence = float(np.max(probabilities))
    res = DigitPrediction(digit=int(prediction), confidence=confidence)
    return res
    # manual return JSONResponse(status_code=200, content ={'digit':res.digit,'confidence':res.confidence})


    # always use seprate files for seprate concerns 
    # always use try catch when using other file function



#RESPONSE MODEL 
# response model is used to validate response from the model
# so output mai jo cheez aarhi h usko bhee validate kr skte ho using pydantic model
# docs or improve hojayega, usme batadia jayega ki aap kis tarah ka res expect krskte ho




