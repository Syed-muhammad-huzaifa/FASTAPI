from fastapi import FastAPI,HTTPException
import uuid

app = FastAPI()

# In memory Todo app

todos : list[dict] = []

@app.get("/home")
def health():
    return {"message" : "server is running successfully"}

@app.get("/todos")
def get_all_todos():
    return todos

@app.put("/todo/{todo_id}")
def update_todo(todo_id:str, title:str, description:str):
    for todo in todos :
        if todo["id"] == todo_id :
            if title is not None :
                todo["title"] = title
            if description is not None :
                todo["description"] = description
        
            return {"message":"todo is updated"} 
        
    raise HTTPException(400,"todo not found")

@app.post("/create")
def add_todo(title:str, description:str|None = None) :
    if not title.strip():
        raise HTTPException(status_code=400,detail="title is required")
    
    todo = {
        "id" : str(uuid.uuid4()),
        "title" : title,
        "description" : description
    }

    todos.append(todo)

    return todo

@app.delete("/todo/{todo_id}")
def delete_todo(id:str):
    for i, todo in enumerate(todos) :
        if todo["id"] == id :
            delete = todos.pop(i)

            return {"message" : delete}
    
    raise HTTPException(400,"todo not found")

