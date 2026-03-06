from typing import Optional

from app.extensions import db
from app.models import Project, ProjectImage
from app.utils.helpers import save_image, delete_upload
from app.forms.project_forms import ProjectPayload


def create_project(payload: ProjectPayload, cover_file, gallery_files) -> Project:
    cover_filename = save_image(cover_file)

    project = Project(
        title=payload.title,
        description=payload.description,
        category=payload.category,
        video_url=payload.video_url,
        image_filename=cover_filename,
    )

    db.session.add(project)
    db.session.commit()  # precisa de id

    _add_gallery_images(project.id, gallery_files)

    db.session.commit()
    return project


def update_project(project: Project, payload: ProjectPayload, cover_file, gallery_files) -> Project:
    project.title = payload.title
    project.description = payload.description
    project.category = payload.category
    project.video_url = payload.video_url

    old_cover = project.image_filename

    if cover_file and cover_file.filename:
        new_cover = save_image(cover_file)
        project.image_filename = new_cover
        db.session.commit()
        if old_cover and old_cover != new_cover:
            delete_upload(old_cover)

    _add_gallery_images(project.id, gallery_files)

    db.session.commit()
    return project


def delete_project(project: Project) -> None:
    if project.image_filename:
        delete_upload(project.image_filename)

    for img in project.images:
        delete_upload(img.filename)

    db.session.delete(project)
    db.session.commit()


def _add_gallery_images(project_id: int, gallery_files) -> None:
    if not gallery_files:
        return

    for f in gallery_files:
        if not f or not f.filename:
            continue
        filename = save_image(f)
        if filename:
            db.session.add(ProjectImage(project_id=project_id, filename=filename))