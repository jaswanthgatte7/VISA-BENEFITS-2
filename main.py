from fastapi import FastAPI

app = FastAPI()

@app.post("/check")
def check_before_pay(situation: str):
    return {"message": "You are about to lose ₹120 if you proceed without using your Visa benefit."}
