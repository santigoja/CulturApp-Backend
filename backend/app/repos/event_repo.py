from app.models.event import Event
from app.config import SessionLocal

class EventRepository:
    # Obtener todos los eventos
    def get_all(self):
        with SessionLocal() as db:
            return db.query(Event).all()

    # Buscar un evento por ID
    def get_by_id(self, event_id):
        with SessionLocal() as db:
            return db.query(Event).filter(Event.id == event_id).first()

    # Crear un nuevo evento
    def create(self, data):
        with SessionLocal() as db:
            event = Event(**data)
            db.add(event)
            db.commit()
            db.refresh(event)
            return event

    # Actualizar un evento existente
    def update(self, event_id, data):
        with SessionLocal() as db:
            event = db.query(Event).filter(Event.id == event_id).first()
            if event:
                for key, value in data.items():
                    setattr(event, key, value)
                db.commit()
                db.refresh(event)
            return event

    # Eliminar un evento
    def delete(self, event_id):
        with SessionLocal() as db:
            event = db.query(Event).filter(Event.id == event_id).first()
            if event:
                db.delete(event)
                db.commit()
            return event
