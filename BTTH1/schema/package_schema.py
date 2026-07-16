from pydantic import BaseModel
class Package(BaseModel):
    id : int
    package_code : str
    weight : float
    warehouse_id : int
class PackageUpdate(BaseModel):
    package_code : str | None = None
    weight : float| None = None
    warehouse_id : int| None = None