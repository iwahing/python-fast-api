from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from dummy import generate_dummy_data

app = FastAPI()

templates = Jinja2Templates(directory="templates")

# from fastapi.responses import HTMLResponse
# @app.get("/", response_class=HTMLResponse, include_in_schema=False)
# async def home():
#     return "<h1>Hello World!</h1>"

data = [
  {
    "id": 1,
    "name": "Roberto Smith",
    "address": "70474 Jacob Garden\nJohnsonfurt, MS 35206"
  },
  {
    "id": 2,
    "name": "Kyle Cameron",
    "address": "29322 Bryant Pass Apt. 725\nHernandezborough, KY 79515"
  },
  {
    "id": 3,
    "name": "Veronica Zimmerman",
    "address": "91848 Robert Gateway Suite 491\nSouth Scottshire, AS 46572"
  },
  {
    "id": 4,
    "name": "Sharon Burke",
    "address": "8200 Bush Crossroad\nNorth Jonathan, MH 65100"
  },
  {
    "id": 5,
    "name": "Jenna Davis",
    "address": "566 Dan Flat\nZimmermanfort, ME 39103"
  },
  {
    "id": 6,
    "name": "Amber Sosa",
    "address": "819 Pope Rapids Apt. 297\nNorth Kevinfort, HI 62035"
  },
  {
    "id": 7,
    "name": "Linda Salazar",
    "address": "680 Melissa Motorway Apt. 697\nShepardfurt, TX 43981"
  },
  {
    "id": 8,
    "name": "Elijah Jackson",
    "address": "59788 Montes Stream\nRobertshaven, IL 87377"
  },
  {
    "id": 9,
    "name": "Travis Robinson",
    "address": "57337 Gregory Curve\nBaxterchester, MA 91836"
  },
  {
    "id": 10,
    "name": "Lisa Frazier",
    "address": "39643 Frank Ridges\nNorth Davidmouth, NE 86524"
  }
]

@app.get("/", include_in_schema=False)
async def home(request: Request):
    return templates.TemplateResponse(request, "home.html", {"data": data})

@app.get("/api/generate-data")
@app.get("/api/generate-data/{count}")
async def generate_data(count: int = 10):
    return generate_dummy_data(count)