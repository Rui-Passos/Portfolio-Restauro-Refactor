from app.extensions import db

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(80), nullable=False)
    image_filename = db.Column(db.String(255), nullable=True)  # imagem “capa” (opcional)
    video_url = db.Column(db.String(255), nullable=True)

    images = db.relationship(
        "ProjectImage",
        backref="project",
        cascade="all, delete-orphan",
        lazy=True
    )


class ProjectImage(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    project_id = db.Column(db.Integer, db.ForeignKey("project.id"), nullable=False)
    filename = db.Column(db.String(255), nullable=False)


class SiteSettings(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False, default="Inês Sambado")
    titulo = db.Column(db.String(160), nullable=True)
    sobre_mim = db.Column(db.Text, nullable=True)
    especialidades = db.Column(db.String(255), nullable=True)
    formacao = db.Column(db.Text, nullable=True)
    email = db.Column(db.String(120), nullable=True)
    instagram = db.Column(db.String(255), nullable=True)
    linkedin = db.Column(db.String(255), nullable=True)
    cv_path = db.Column(db.String(255), nullable=True)
    og_image = db.Column(db.String(255), nullable=True)