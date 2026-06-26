from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Address
from schemas import AddressCreate, AddressResponse, AddressUpdate
from utils.distance import haversine
import logging


# initialize logger
logger = logging.getLogger(__name__)

# initialize router
router = APIRouter()


@router.post("/addresses", response_model=AddressResponse, status_code=201)
def create_address(address: AddressCreate, db: Session = Depends(get_db)):
    """
    Create a new address.
    """
    db_address = Address(**address.model_dump())
    db.add(db_address)
    db.commit()
    db.refresh(db_address)
    logger.info(f"Address added with id: {db_address.id}")
    return db_address


@router.get("/addresses", response_model=list[AddressResponse])
def get_addresses(db: Session = Depends(get_db)):
    """
    Get all addresses.
    """
    logger.info("Getting all addresses")
    return db.query(Address).all()


# NOTE: /addresses/nearby must be declared BEFORE /addresses/{address_id}
# to avoid FastAPI treating "nearby" as an integer ID.
@router.get("/addresses/nearby", response_model=list[AddressResponse])
def get_nearby_addresses(
    lat: float, long: float, distance_km: float, db: Session = Depends(get_db)
):
    """
    Get all addresses within a given distance from a given coordinate.
    """
    all_addresses = db.query(Address).all()
    nearby = [
        addr
        for addr in all_addresses
        if haversine(lat, long, addr.latitude, addr.longitude) <= distance_km
    ]
    logger.info(f"Found {len(nearby)} nearby addresses within {distance_km}km")
    return nearby


@router.get("/addresses/{address_id}", response_model=AddressResponse)
def get_address(address_id: int, db: Session = Depends(get_db)):
    """
    Get an address by its ID.
    """
    logger.info(f"Getting address with id: {address_id}")
    db_address = db.query(Address).filter(Address.id == address_id).first()
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    return db_address


@router.put("/addresses/{address_id}", response_model=AddressResponse)
def update_address(
    address_id: int, address: AddressUpdate, db: Session = Depends(get_db)
):
    """
    Update an address by its ID.
    """
    logger.info(f"Updating address with id: {address_id}")
    db_address = db.query(Address).filter(Address.id == address_id).first()
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")

    for key, value in address.model_dump(exclude_none=True).items():
        setattr(db_address, key, value)
    db.commit()
    db.refresh(db_address)
    logger.info(f"Address updated with id: {db_address.id}")
    return db_address


@router.delete("/addresses/{address_id}")
def delete_address(address_id: int, db: Session = Depends(get_db)):
    """
    Delete an address by its ID.
    """
    logger.info(f"Deleting address with id: {address_id}")
    db_address = db.query(Address).filter(Address.id == address_id).first()
    if not db_address:
        raise HTTPException(status_code=404, detail="Address not found")
    db.delete(db_address)
    db.commit()
    logger.info(f"Address deleted with id: {address_id}")
    return {"message": "Address deleted successfully"}