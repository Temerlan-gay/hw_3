from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()

templates = Jinja2Templates(directory="templates")

cars = [
    {"name": "BMW", "year": 2020},
    {"name": "Mercedes", "year": 2021},
    {"name": "Audi", "year": 2019},
]


@app.get("/cars", response_class=HTMLResponse)
async def get_cars(request: Request):
    return templates.TemplateResponse(
        "cars/index.html",
        {
            "request": request,
            "cars": cars
        }
    )


@app.get("/cars/search", response_class=HTMLResponse)
async def search_cars(request: Request, car_name: str = ""):
    filtered_cars = []

    if car_name:
        filtered_cars = [
            car for car in cars
            if car_name.lower() in car["name"].lower()
        ]

    return templates.TemplateResponse(
        "cars/search.html",
        {
            "request": request,
            "cars": filtered_cars,
            "car_name": car_name
        }
    )


@app.get("/cars/new", response_class=HTMLResponse)
async def new_car_form(request: Request):
    return templates.TemplateResponse(
        "cars/new.html",
        {
            "request": request
        }
    )


@app.post("/cars/new")
async def create_car(
    name: str = Form(...),
    year: int = Form(...)
):
    cars.append({
        "name": name,
        "year": year
    })

    return RedirectResponse(
        url="/cars",
        status_code=303
    )
