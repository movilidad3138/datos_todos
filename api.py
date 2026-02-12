from fastapi import FastAPI
import json
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.get("/datos")
def obtener_datos():
    json_path = os.path.join(BASE_DIR, "datos_todos.json")

    if not os.path.exists(json_path):
        return {"error": "Archivo JSON no encontrado"}

    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data


""" from fastapi import FastAPI
import json
import os

app = FastAPI()

@app.get("/datos")
def obtener_datos():
    if not os.path.exists("C:\\xampp\\htdocs\\map\\data\\markerJson\\datos_todos.json"):
        return {"error": "Archivo JSON no encontrado"}

    with open(r"C:\\xampp\\htdocs\\map\\data\\markerJson\\datos_todos.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    return data

 """