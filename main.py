from contextlib import asynccontextmanager
from typing import List
from fastapi import FastAPI, HTTPException
from sqlmodel import SQLModel, Session, select

from models import Alter, Item
from requests import (
    engine,
    create_db_and_tables,
    create_test_data,
    get_all_alters,
    get_awake_alters,
    get_items_by_owner_name,
    get_personal_items,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # При запуске сервера проверяем наличие таблиц и тестовых данных
    create_db_and_tables()
    create_test_data()
    yield


app = FastAPI(
    title="Thirteenth Narrative System API",
    description="REST API для управления состоянием альтер-личностей и инвентарём игрового проекта «Тринадцатый»",
    version="1.0.0",
    lifespan=lifespan,
)


class AlterStateUpdate(SQLModel):
    is_awake: bool


@app.get("/", tags=["Система"])
def read_root():
    return {
        "project": "Тринадцатый",
        "status": "online",
        "docs_url": "/docs",
    }


@app.get("/alters", response_model=List[Alter], tags=["Альтеры"])
def read_all_alters():
    """Получить список всех альтеров системы."""
    return get_all_alters()


@app.get("/alters/awake", response_model=List[Alter], tags=["Альтеры"])
def read_awake_alters():
    """Получить список бодрствующих альтеров, доступных для переключения."""
    return get_awake_alters()


@app.get("/alters/{name}/items", response_model=List[Item], tags=["Альтеры"])
def read_alter_items(name: str):
    """Получить список предметов конкретного альтера по его имени."""
    with Session(engine) as session:
        alter = session.exec(select(Alter).where(Alter.name == name)).first()
        if not alter:
            raise HTTPException(
                status_code=404,
                detail=f"Альтер с именем '{name}' не найден",
            )
    return get_items_by_owner_name(name)


@app.get("/items/personal", response_model=List[Item], tags=["Предметы"])
def read_personal_items():
    """Получить список всех личных предметов (is_personal = True)."""
    return get_personal_items()


@app.patch("/alters/{alter_id}/state", response_model=Alter, tags=["Альтеры"])
def update_alter_state(alter_id: int, state_data: AlterStateUpdate):
    """Изменить статус бодрствования альтера (проснулся / уснул)."""
    with Session(engine) as session:
        alter = session.get(Alter, alter_id)
        if not alter:
            raise HTTPException(
                status_code=404,
                detail=f"Альтер с ID {alter_id} не найден",
            )
        alter.is_awake = state_data.is_awake
        session.add(alter)
        session.commit()
        session.refresh(alter)
        return alter