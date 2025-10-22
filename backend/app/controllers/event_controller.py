from flask import Blueprint, request, jsonify
from app.repos.event_repo import EventRepository

event_bp = Blueprint('event_bp', __name__)
repo = EventRepository()

# Obtener todos los eventos
@event_bp.route('/events', methods=['GET'])
def get_all_events():
    events = repo.get_all()
    return jsonify([
        {
            "id": e.id,
            "title": e.title,
            "description": e.description,
            "venue_name": e.venue_name,
            "address": e.address,
            "latitude": e.latitude,
            "longitude": e.longitude,
            "tags": e.tags,
            "source_url": e.source_url,
            "created_at": e.created_at,
            "updated_at": e.updated_at
        } for e in events
    ])

# Crear un nuevo evento
@event_bp.route('/events', methods=['POST'])
def create_event():
    data = request.json
    event = repo.create(data)
    return jsonify({"message": "Evento creado", "id": event.id}), 201

# Obtener un evento por ID
@event_bp.route('/events/<int:event_id>', methods=['GET'])
def get_event(event_id):
    event = repo.get_by_id(event_id)
    if not event:
        return jsonify({"error": "Evento no encontrado"}), 404
    return jsonify({
        "id": event.id,
        "title": event.title,
        "description": event.description,
        "venue_name": event.venue_name,
        "address": event.address,
        "latitude": event.latitude,
        "longitude": event.longitude,
        "tags": event.tags,
        "source_url": event.source_url
    })

# Actualizar un evento
@event_bp.route('/events/<int:event_id>', methods=['PUT'])
def update_event(event_id):
    data = request.json
    updated = repo.update(event_id, data)
    if not updated:
        return jsonify({"error": "Evento no encontrado"}), 404
    return jsonify({"message": "Evento actualizado"})

# Eliminar un evento
@event_bp.route('/events/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):
    deleted = repo.delete(event_id)
    if not deleted:
        return jsonify({"error": "Evento no encontrado"}), 404
    return jsonify({"message": "Evento eliminado"})
