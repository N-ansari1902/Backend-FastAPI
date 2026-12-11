# Importing all the libraries required to execute the path operations
from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional

# Creating an instance of FastAPI
app = FastAPI()

#Creating a class with pydantic basemodel for data validation in path operations
class Post(BaseModel):
    title : str
    content : str
    published : bool = True
    rating : Optional[int] = None

# A hardcoded variable which stores data, only used for get path operation.
my_posts = [{"title" : "This is 1st post", "content" : "This is contents for 1st post", "published" : True, "rating" : 3}, {"title" : "This is 2nd post", "content" : "This is contents for 2nd post", "published" : True, "rating" : 1}]

# root after stating the server
@app.get("/")
def root():
    return {"message" : "Hello World"}

# STAGE 1 : Get Posts Path Operation for first testing. It uses the hardcoded variable of data.
@app.get("/getposts")
def createposts():
    return {"data": my_posts}

# STAGE 2 : Creating Posts using Post Path Operation [First Testing, very basic for understanding purpose].
@app.post("/createposts")
def create_posts(payload: dict = Body(...)):
    print(payload)
    return {"message" : "successfully created a post"}

# STAGE 3 : Creating Post, but this time with a proper Post HTTP method and Pydantic Validation using BaseModel.
@app.post("/posts")
def posts(post : Post):
    print(post.dict())
    return {"message" : "new post created", "title" : post.title, "content" : post.content}