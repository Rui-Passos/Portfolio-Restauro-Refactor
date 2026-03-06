from dataclasses import dataclass
from typing import Optional

@dataclass
class ProjectPayload:
    title: str
    description: str
    category: str
    video_url: Optional[str] = None


def parse_project_form(form) -> ProjectPayload:
    title = (form.get("title") or "").strip()
    description = (form.get("description") or "").strip()
    category = (form.get("category") or "").strip()
    video_url = (form.get("video_url") or "").strip() or None

    if not title:
        raise ValueError("Título é obrigatório.")
    if not description:
        raise ValueError("Descrição é obrigatória.")
    if not category:
        raise ValueError("Categoria é obrigatória.")

    return ProjectPayload(
        title=title,
        description=description,
        category=category,
        video_url=video_url,
    )