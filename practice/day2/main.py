# Importing all the libraries required to execute the path operations
from fastapi import FastAPI, Response, status, HTTPException
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
import random

# Creating an instance of FastAPI
app = FastAPI()

#Creating a class with pydantic basemodel for data validation in path operations
class Post(BaseModel):
    title : str
    content : str
    published : bool = True
    rating : Optional[int] = None

# A hardcoded variable which stores data, only used for get path operation.
my_posts = [{"title" : "This is 1st post", "content" : "This is contents for 1st post", "published" : True, "rating" : 3, "id" : 1}, {"title" : "This is 2nd post", "content" : "This is contents for 2nd post", "published" : True, "rating" : 1, "id" : 2}]

# for get_post_by_id
def find_post(id):
    for p in my_posts:
        if p['id'] == id:
            return p

# for delete_post
def find_index_post(id):
    for i, p in enumerate(my_posts):
        if p['id']==id:
            return i

# homepage
@app.get("/")
def root():
    return {"message" : "This is the root url for the app."}

# get all posts
@app.get("/posts", status_code=status.HTTP_200_OK)
def get_posts():
    return {"data": my_posts}

# get posts by id
@app.get("/posts/{id}", status_code=status.HTTP_200_OK)
def get_post_by_id(id: int):
    post = find_post(id)
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id:{id} was not found!")
    print(post)
    return {"post_details" : post}

# create a new post, and assign a random id
@app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_post(post: Post):
    new_post = post.dict()
    new_post['id'] = random.randrange(0,100000000)
    my_posts.append(new_post)
    return {"message" : "new post created"}

# delete a post (need to provide an id)
@app.delete("/posts/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    index = find_index_post(id)
    if index==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id:{id} was not found!")
    my_posts.pop(index)
    return Response(status_code=status.HTTP_204_NO_CONTENT) #Important line, if not added will get <too much data declared for content-length> error on Uvicorn Server Terminal

# update a post (need to provide an id)
@app.put("/posts/{id}", status_code=status.HTTP_200_OK)
def update_post(id: int, post: Post):
    index = find_index_post(id)
    if index==None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id:{id} was not found!")
    post_dict = post.dict()
    post_dict['id'] = id
    my_posts[index] = post_dict
    return {"message" : "Post details updated",
            "data" : post_dict}