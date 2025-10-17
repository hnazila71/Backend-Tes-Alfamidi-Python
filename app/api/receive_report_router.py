from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from ..database import get_db
from ..controllers import receive_report_controller
from ..schemas import receive_schema

router = APIRouter(
    prefix="/reports/receives",
    tags=["Laporan Receive"]
)

@router.get("/", response_model=List[receive_schema.ReceiveReport])
def get_receive_report(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return receive_report_controller.get_all_receives(db, skip=skip, limit=limit)