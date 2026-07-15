from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

package_truck = Table(
    "package_truck",
    Base.metadata,
    Column("package_id", Integer, ForeignKey("packages.id"), primary_key=True),
    Column("truck_id", Integer, ForeignKey("trucks.id"), primary_key=True),
)

class WareHouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True, autoincrement=True)
    warehouse_name = Column(String(255), nullable=False)
    location = Column(String(255), nullable=False)

    packages = relationship("Package", back_populates="warehouse")


class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True, autoincrement=True)
    package_code = Column(String(255), unique=True, nullable=False)
    weight = Column(Float, nullable=False)
    warehouse_id = Column(Integer, ForeignKey("warehouses.id"), nullable=False)

    warehouse = relationship("WareHouse", back_populates="packages")
    trucks = relationship("Truck", back_populates="packages", secondary=package_truck)
    waybill = relationship("Waybill", back_populates="package", uselist=False)


class Waybill(Base):
    __tablename__ = "waybills"

    id = Column(Integer, primary_key=True, autoincrement=True)
    tracking_number = Column(String(255), nullable=False, unique=True)
    shipping_status = Column(String(255), nullable=False)
    package_id = Column(Integer, ForeignKey("packages.id"), unique=True, nullable=False )

    package = relationship("Package", back_populates="waybill", uselist=False)


class Truck(Base):
    __tablename__ = "trucks"

    id = Column(Integer, primary_key=True, autoincrement=True)
    license_plate = Column(String(255), nullable=False)

    packages = relationship("Package", back_populates="trucks", secondary=package_truck)
