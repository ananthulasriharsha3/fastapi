from fastapi import FastAPI,HTTPException,Path,Query
import json
app=FastAPI()

def load_data():
    with open ("paitents.json",'r') as f :
        data=json.load(f)
    return data

@app.get('/')
def home():
    return {"message":"hello world"}
@app.get('/about')
def about ():
    return {"about":'''Hi im sri harsha , i am computer science gradute of 2024
             i am currently working as a python developer in the gvkss software company '''}

@app.get('/view')
def view():
    data=load_data()
    return data

@app.get('/paitent/{paitent_id}')
def paintent_view(paitent_id:str=Path(...,description="ID of the paitent in the DB", example="P001")):
    data=load_data()
    if paitent_id in data:
        return data[paitent_id]
    raise HTTPException (status_code=404 , detail="data not found", )

#Query parameter

@app.get("/sort")
def sort_paitents(sort_by:str=Query(...,description="sort by based on height & weight or bmi"),order:str=Query("asc",description="Sort the order in ascending or descending")):
    valid_fields =['height','weight','bmi']
    if sort_by not in valid_fields :
        raise HTTPException (status_code=404, detail=F"Invalid field from {valid_fields}")
    if order not in ["asc","desc"]:
        raise HTTPException (status_code=404,detail="Invalid order select between asc or desc")
    data=load_data()
    sorted_order= True if order =='desc'  else False
    sorted_data=sorted(data.values(), key=lambda x:x.get(sort_by,0),reverse=sorted_order)
    return sorted_data