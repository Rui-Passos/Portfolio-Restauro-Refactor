from flask import Blueprint, render_template, Response, url_for
from datetime import date

from app.models import Project
from app.utils.helpers import get_settings



public_bp = Blueprint("public", __name__)


@public_bp.route("/")
def index():
    info = get_settings()
    trabalhos = Project.query.all()
    categorias = sorted(set(p.category for p in trabalhos))
    return render_template("index.html", info=info, trabalhos=trabalhos, categorias=categorias)

    
@public_bp.route("/projeto/<int:id>")
def projeto_detalhe(id):
    info = get_settings()
    projeto = Project.query.get_or_404(id)
    return render_template("projeto_detalhe.html", info=info, projeto=projeto)


@public_bp.route("/robots.txt")
def robots():
    content = "User-agent: *\nAllow: /\nSitemap: " + url_for("public.sitemap", _external=True) + "\n"
    return Response(content, mimetype="text/plain")

@public_bp.route("/sitemap.xml")
def sitemap():
    today = date.today().isoformat()

    urls = [
        {"loc": url_for("public.index", _external=True), "priority": "1.0", "changefreq": "weekly"},
    ]

    for p in Project.query.all():
        urls.append({
            "loc": url_for("public.projeto_detalhe", id=p.id, _external=True),
            "priority": "0.7",
            "changefreq": "monthly",
        })

    xml = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
    ]

    for u in urls:
        xml.append("<url>")
        xml.append(f"<loc>{u['loc']}</loc>")
        xml.append(f"<lastmod>{today}</lastmod>")
        xml.append(f"<changefreq>{u['changefreq']}</changefreq>")
        xml.append(f"<priority>{u['priority']}</priority>")
        xml.append("</url>")

    xml.append("</urlset>")
    return Response("\n".join(xml), mimetype="application/xml")
