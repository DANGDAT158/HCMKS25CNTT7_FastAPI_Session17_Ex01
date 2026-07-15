from fastapi import FastAPI,Depends
from database import engine,get_db
from supply_chain_models import Base
from sqlalchemy.orm import Session
from supply_chain_models import WareHouse

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/appointments", tags=["Show_all"], summary="Lấy toàn bộ danh sách lịch hẹn")
def show_all(db: Session = Depends(get_db)):
    result = db.query(WareHouse).all()
    return result
