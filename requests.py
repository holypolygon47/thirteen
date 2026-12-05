from sqlmodel import Session, create_engine, select
from models import Alter, Item, SQLModel

sqlite_file_name = "thirteenth_db.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(sqlite_url, echo=False) 

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def create_test_data():
    with Session(engine) as session:
        if session.exec(select(Alter)).first():
            return

        # Создаем Альтеров
        raymond = Alter(name="Реймонд", role="Публичный", color_filter="#D6C5A7")
        arthur = Alter(name="Артур", role="Защитник", color_filter="#A8695A", is_awake=True)
        lily = Alter(name="Лили", role="Хранитель детства", color_filter="#F4A261", is_awake=False)
        
        # Создаем Предметы
        item1 = Item(name="Пинцет", description="Инструмент Дороти", owner=arthur, is_personal=True)
        item2 = Item(name="Игрушка", description="Любимая игрушка Лили", owner=lily, is_personal=True)
        item3 = Item(name="Ручка", description="Общая ручка", is_personal=False) # Без владельца
        
        session.add(raymond)
        session.add(arthur)
        session.add(lily)
        session.add(item1)
        session.add(item2)
        session.add(item3)
        session.commit()

# --- МЕТОДЫ ВЫБОРКИ ---

# 1. Получить всех альтеров
def get_all_alters():
    with Session(engine) as session:
        return session.exec(select(Alter)).all()

# 2. Получить только тех, кто не спит
def get_awake_alters():
    with Session(engine) as session:
        statement = select(Alter).where(Alter.is_awake == True)
        return session.exec(statement).all()

# 3. Получить предметы конкретного альтера (по имени)
def get_items_by_owner_name(name: str):
    with Session(engine) as session:
        alter = session.exec(select(Alter).where(Alter.name == name)).first()
        if alter:
            return alter.items
        return []

# 4. Получить только личные предметы (is_personal == True)
def get_personal_items():
    with Session(engine) as session:
        statement = select(Item).where(Item.is_personal == True)
        return session.exec(statement).all()

# --- ТЕСТИРОВАНИЕ ---
if __name__ == "__main__":
    create_db_and_tables()
    create_test_data()
    
    print("=== Все альтеры ===")
    for a in get_all_alters():
        print(f"[{a.id}] {a.name} - {a.role} (Цвет: {a.color_filter})")
        
    print("\n=== Бодрствующие альтеры ===")
    for a in get_awake_alters():
        print(f"{a.name} не спит")
        
    print("\n=== Предметы Артура ===")
    for item in get_items_by_owner_name("Артур"):
        print(f"- {item.name}: {item.description}")
        
    print("\n=== Все личные предметы ===")
    for item in get_personal_items():
        print(f"- {item.name} (владелец ID: {item.owner_id})")