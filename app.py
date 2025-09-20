import sys
from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/add")
def add(x,y):
    return float(x) + float(y)

@app.get("/subtract")
def subtract(x,y):
    return float(x) - float(y)

#x=int(input("give value to x"))
#y=int(input("give value to y"))
#print(add(x,y))
#x= 10
#y = 45

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9321)
    #x = float(sys.argv[1])
    #y = float(sys.argv[2])
    #sum = add(x,y)
    #print(f"sum of args {x} and {y} is {sum}")
