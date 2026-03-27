from fastapi import FastAPI
from app.core.database import Base, engine
from app.controllers import user_controller, product_controller, application_controller, repayment_controller
from app.middleware.cors import add_cors
from app.exceptions.exception_handlers import register_exception_handlers

app = FastAPI()

# DB Tables
Base.metadata.create_all(bind=engine)

# Middleware
add_cors(app)

# Exception handlers
register_exception_handlers(app)

# Routers
app.include_router(user_controller.router)
app.include_router(product_controller.router)
app.include_router(application_controller.router)
app.include_router(repayment_controller.router)

@app.get("/")
def root():
    return {"message": "Banking LMS Running 🚀"}