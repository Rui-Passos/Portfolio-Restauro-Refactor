import os
import uuid
from typing import Optional
from flask import current_app
from werkzeug.utils import secure_filename
from models import SiteSettings


ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".svg"}

def get_settings():
    from app import db  # import local para evitar circular import
    settings = SiteSettings.query.get(1)
    if not settings:
        settings = SiteSettings(id=1, nome="Inês Sambado", titulo="Conservação e Restauro")
        db.session.add(settings)
        db.session.commit()
    return settings


def save_image(file_storage) -> Optional[str]:
    if not file_storage or not file_storage.filename:
        return None

    original = secure_filename(file_storage.filename)
    _, ext = os.path.splitext(original.lower())

    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("Formato de imagem inválido.")

    filename = f"{uuid.uuid4().hex}{ext}"
    upload_dir = current_app.config["UPLOAD_FOLDER"]
    os.makedirs(upload_dir, exist_ok=True)

    path = os.path.join(upload_dir, filename)
    file_storage.save(path)
    return filename


def delete_upload(filename: Optional[str]) -> None:
    if not filename:
        return

    path = os.path.join(current_app.config["UPLOAD_FOLDER"], filename)
    try:
        if os.path.isfile(path):
            os.remove(path)
    except OSError:
        pass
