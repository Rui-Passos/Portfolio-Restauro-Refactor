from models import SiteSettings
from app import db

def get_settings():
    settings = SiteSettings.query.get(1)
    if not settings:
        settings = SiteSettings(id=1, nome="Inês Sambado", titulo="Conservação e Restauro")
        db.session.add(settings)
        db.session.commit()
    return settings
