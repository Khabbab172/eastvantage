from fastapi import FastAPI
from database import engine, Base
from routes import addresses
import logging

# basic logging configuration
logging.basicConfig(
    level=logging.INFO, # set logging level to INFO
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s" # set logging format
)

app = FastAPI(title="Address Book API") # create FastAPI app

Base.metadata.create_all(bind=engine) # create all tables


app.include_router(addresses.router, prefix="/api/v1", tags=["Addresses"]) # include router

