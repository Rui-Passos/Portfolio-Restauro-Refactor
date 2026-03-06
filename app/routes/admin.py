from flask import Blueprint, render_template, request, redirect, url_for

from app.forms.project_forms import parse_project_form
from app.services.project_service import create_project, update_project, delete_project
from app.extensions import db
from app.models import Project, ProjectImage
from app.utils.decorators import login_required
from app.utils.helpers import save_image, delete_upload, get_settings

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/")
@login_required
def admin_dashboard():
    trabalhos = Project.query.all()
    return render_template("admin.html", trabalhos=trabalhos)

@admin_bp.route("/novo", methods=["GET", "POST"])
@login_required
def novo_projeto():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        category = request.form["category"]
        video_url = request.form.get("video_url") or None

        # capa (opcional)
        cover = request.files.get("image")
        print("COVER:", cover)
        print("FILENAME:", cover.filename if cover else "None") 
        cover_filename = save_image(cover)

        projeto = Project(
            title=title,
            description=description,
            category=category,
            video_url=video_url,
            image_filename=cover_filename
        )

        db.session.add(projeto)
        db.session.commit()  # precisa do id para ligar imagens

        # galeria (opcional): <input name="images" multiple>
        gallery_files = request.files.getlist("images")
        for f in gallery_files:
            filename = save_image(f)
            if filename:
                db.session.add(ProjectImage(project_id=projeto.id, filename=filename))

        db.session.commit()
        return redirect(url_for("admin.admin_dashboard"))

    return render_template("novo_projeto.html")



@admin_bp.route("/editar/<int:id>", methods=["GET", "POST"])
@login_required
def editar_projeto(id):
    projeto = Project.query.get_or_404(id)

    if request.method == "POST":
        projeto.title = request.form["title"]
        projeto.description = request.form["description"]
        projeto.category = request.form["category"]
        projeto.video_url = request.form.get("video_url") or None

        # 1) atualizar capa (se vier nova)
        old_cover = projeto.image_filename
        cover = request.files.get("image")
        if cover and cover.filename:
            new_cover = save_image(cover)
            if new_cover:
                projeto.image_filename = new_cover

        # 2) apagar imagens selecionadas da galeria
        ids_to_delete = request.form.getlist("delete_images")
        if ids_to_delete:
            images = ProjectImage.query.filter(ProjectImage.id.in_(ids_to_delete)).all()
            for img in images:
                delete_upload(img.filename)
                db.session.delete(img)

        # 3) adicionar novas imagens à galeria
        gallery_files = request.files.getlist("images")
        for f in gallery_files:
            filename = save_image(f)
            if filename:
                db.session.add(ProjectImage(project_id=projeto.id, filename=filename))

        db.session.commit()

        # apaga capa antiga só se foi substituída
        if cover and cover.filename and old_cover and old_cover != projeto.image_filename:
            delete_upload(old_cover)

        return redirect(url_for("admin.admin_dashboard"))

    return render_template("editar_projeto.html", projeto=projeto)


@admin_bp.route("/apagar/<int:id>", methods=["POST"])
@login_required
def apagar_projeto(id):
    projeto = Project.query.get_or_404(id)

    # apaga capa
    delete_upload(projeto.image_filename)

    # apaga galeria (ficheiros + registos)
    for img in projeto.images:
        delete_upload(img.filename)

    db.session.delete(projeto)
    db.session.commit()

    return redirect(url_for("admin.admin_dashboard"))


@admin_bp.route("/config", methods=["GET", "POST"])
@login_required
def config_site():
    settings = get_settings()

    if request.method == "POST":
        settings.nome = request.form.get("nome", "").strip()
        settings.titulo = request.form.get("titulo", "").strip()
        settings.sobre_mim = request.form.get("sobre_mim", "")
        settings.especialidades = request.form.get("especialidades", "").strip()
        settings.formacao = request.form.get("formacao", "")

        settings.email = request.form.get("email", "").strip()
        settings.instagram = request.form.get("instagram", "").strip()
        settings.linkedin = request.form.get("linkedin", "").strip()

        db.session.commit()
        return redirect(url_for("admin.admin_dashboard"))

    return render_template("admin_config.html", info=settings)