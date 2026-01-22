import os
from fastapi import FastAPI,HTTPException
from dotenv import load_dotenv
from openai import OpenAI
#config env
load_dotenv()
#openai sdk   
client = OpenAI(api_key=os.getenv("OPENAI_KEY"))
app = FastAPI()
@app.post("/")
async def quote_generator():
    try:
        response=client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role":"system",
                    "content":"your the motivational speaker"
                },
                {
                    "role":"user",
                    "content":"i want a powerfull motivational quote"
                }
            ],
            max_tokens=40,
            temperature=0.7
        )
        return {"quote":response.choices[0].message.content.strip()}
    except Exception as err:
        raise HTTPException(status_code=500,detail=str(err))