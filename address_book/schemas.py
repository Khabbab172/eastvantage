from pydantic import BaseModel, Field

# Address schema
class AddressBase(BaseModel):
    """
    Base schema for address model.
    """
    name: str = Field(..., description="Name of the address")
    street: str = Field(..., description="Street of the address")
    city: str = Field(..., description="City of the address")
    latitude: float = Field(..., ge=-90, le=90, description="Latitude of the address")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude of the address")


class AddressCreate(AddressBase): # create address
    """
    Create schema for address model.
    """
    pass


class AddressUpdate(BaseModel): # update address
    """
    Update schema for address model.
    """
    name: str | None = None
    street: str | None = None
    city: str | None = None
    latitude: float | None = Field(default=None, ge=-90, le=90)
    longitude: float | None = Field(default=None, ge=-180, le=180)


class AddressResponse(AddressBase):
    """
    Response schema for address model.
    """
    id: int

    model_config = {"from_attributes": True}