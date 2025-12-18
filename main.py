from fastapi import FastAPI, Request
from routes.auth import router as auth_router
from routes.shipments import router as shipments_router
from routes.device_data import router as device_data_router
from routes.dashboard import router as dashboard_router
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
# Create FastAPI app
app = FastAPI(title="SCMXPertLite Backend")
app.mount("/static/Templates", StaticFiles(directory="Frontend/Templates"), name="templates_css")
app.mount("/static", StaticFiles(directory="Frontend/static"), name="static")

app.include_router(auth_router)
app.include_router(shipments_router)
app.include_router(device_data_router)
app.include_router(dashboard_router)

# 3. Route to serve the Login Page as the starting page
@app.get("/login")
def login_page():
    return FileResponse("Frontend/Templates/login.html")

# 4. Route to serve the Signup Page
@app.get("/signup")
def signup_page():
    return FileResponse("Frontend/Templates/signup.html")

@app.get("/")
def root():
    return FileResponse("Frontend/Templates/login.html")

@app.get("/all-shipments")
def all_shipments():
    return FileResponse("Frontend/Templates/shipment-list.html")

@app.get("/my-shipments")
def my_shipments():
    return FileResponse("Frontend/Templates/shipment-list.html")

@app.get("/device-data")
def device_data():
    return FileResponse("Frontend/Templates/device-data.html")

@app.get("/account")
def device_data():
    return FileResponse("Frontend/Templates/my-account.html")

@app.get("/dashboard")
def dashboard_page():
    # Use the admin dashboard as the default view
    return FileResponse("Frontend/Templates/dashboard-admin.html")

@app.get("/create-shipment")
def device_data():
    return FileResponse("Frontend/Templates/create-shipment.html")
