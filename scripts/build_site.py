#!/usr/bin/env python3
"""Build a lightweight static Russian-language boiler error directory."""
import html
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
BASE = "https://kastomriko.github.io/oshibkikotla"
BRANDS = [
    ("baxi", "Baxi", "Коды ошибок газовых котлов Baxi"),
    ("navien", "Navien", "Коды ошибок газовых котлов Navien"),
    ("protherm", "Protherm", "Коды ошибок котлов Protherm"),
    ("ariston", "Ariston", "Коды ошибок газовых котлов Ariston"),
    ("bosch", "Bosch", "Коды ошибок газовых котлов Bosch"),
    ("buderus", "Buderus", "Коды ошибок котлов Buderus"),
]


def read_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default


def page(title, description, body, canonical):
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="index,follow">
<link rel="stylesheet" href="/oshibkikotla/assets/style.css">
</head>
<body>
<header class="top"><a class="logo" href="/oshibkikotla/">Ошибки котлов</a><span>Справочник неисправностей</span></header>
<main>{body}</main>
<footer>Справочник ошибок газовых котлов · Информация требует сверки с руководством конкретной модели</footer>
</body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    (SITE / "assets").mkdir(parents=True)
    (SITE / "kody-oshibok").mkdir()
    (SITE / "proizvoditeli").mkdir()
    errors_data = read_json(ROOT / "data" / "errors.json", {"errors": []})
    discovered = read_json(ROOT / "data" / "discovered.json", {"items": []})
    errors = errors_data.get("errors", [])

    css = """
:root{color-scheme:dark;--bg:#0d1117;--panel:#161b22;--line:#30363d;--text:#e6edf3;--muted:#9da7b3;--accent:#58a6ff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 system-ui,-apple-system,Segoe UI,sans-serif}
.top{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:20px max(22px,calc((100% - 1080px)/2));border-bottom:1px solid var(--line);color:var(--muted)}
.logo{font-size:20px;font-weight:750;color:var(--text);text-decoration:none}main{max-width:1080px;margin:0 auto;padding:52px 22px 70px}
h1{font-size:clamp(30px,5vw,48px);line-height:1.12;letter-spacing:-1.3px;margin:0 0 20px}h2{margin-top:42px;font-size:25px}
p{color:#c9d1d9}.lead{font-size:19px;max-width:800px;color:#c9d1d9}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;margin:24px 0}
.card{display:block;padding:20px;background:var(--panel);border:1px solid var(--line);border-radius:12px;color:var(--text);text-decoration:none}
.card:hover{border-color:var(--accent)}.card strong{display:block;font-size:18px;margin-bottom:6px}.muted,small{color:var(--muted)}
a{color:var(--accent)}.notice{padding:18px 20px;border-left:3px solid var(--accent);background:var(--panel);border-radius:8px;margin:28px 0}
ul{padding-left:22px}li{margin:8px 0}footer{border-top:1px solid var(--line);padding:24px;text-align:center;color:var(--muted);font-size:14px}
@media(max-width:600px){.top{align-items:flex-start;flex-direction:column}main{padding-top:36px}}
"""
    (SITE / "assets" / "style.css").write_text(css, encoding="utf-8")

    brand_cards = "".join(
        f'<a class="card" href="/oshibkikotla/proizvoditeli/{slug}/"><strong>{name}</strong><span class="muted">{label}</span></a>'
        for slug, name, label in BRANDS
    )
    verified_count = len(errors)
    home_body = f"""
<section>
<p class="muted">Коды ошибок · причины неисправностей · диагностика</p>
<h1>Ошибки газовых котлов: справочник кодов и неисправностей</h1>
<p class="lead">Помогаем разобраться, что означает код ошибки на дисплее газового котла, где искать причину и какие действия безопасно выполнить до обращения в сервис.</p>
<div class="notice"><strong>Важно:</strong> значение одного и того же кода может отличаться в зависимости от модели и поколения котла. Перед любыми действиями сверяйтесь с руководством именно вашей модели. Не разбирайте газовую арматуру и не выполняйте ремонт газовой части самостоятельно.</div>
</section>
<h2>Выберите производителя</h2>
<div class="grid">{brand_cards}</div>
<h2>Как правильно определить ошибку</h2>
<ol>
<li>Запишите код точно, включая буквы, цифры и символы.</li>
<li>Найдите полное название и модель котла на шильдике или в документах.</li>
<li>Сверьте код с инструкцией производителя для этой модели.</li>
<li>Если есть запах газа, дым, признаки перегрева или срабатывает сигнализация — прекратите использование оборудования и обратитесь в аварийную газовую службу.</li>
</ol>
<p class="muted">В справочнике опубликовано проверенных карточек ошибок: {verified_count}. Новые материалы сначала проходят проверку по документации.</p>
<p><a href="/oshibkikotla/kody-oshibok/">Открыть каталог кодов ошибок</a></p>
"""
    (SITE / "index.html").write_text(page(
        "Ошибки газовых котлов — коды, причины и диагностика",
        "Справочник ошибок газовых котлов Baxi, Navien, Protherm, Ariston, Bosch и Buderus. Значения кодов, причины и безопасная диагностика.",
        home_body, BASE + "/"
    ), encoding="utf-8")

    for slug, name, label in BRANDS:
        brand_errors = [e for e in errors if str(e.get("brand", "")).lower() == name.lower()]
        rows = "".join(
            f'<li><a href="/oshibkikotla/kody-oshibok/{html.escape(str(e.get("slug", "")))}.html">{html.escape(str(e.get("code", "")))}</a> — {html.escape(str(e.get("title", "")))}</li>'
            for e in brand_errors
        ) or '<p class="muted">Проверенные коды для этого производителя добавляются по мере сверки с официальными руководствами. Непроверенные сведения не публикуются.</p>'
        body = f'<p class="muted"><a href="/oshibkikotla/">Главная</a> / Производители</p><h1>{html.escape(label)}</h1><p class="lead">Справочная информация по кодам ошибок {html.escape(name)}. Для точной расшифровки важны полная модель котла и версия инструкции.</p><h2>Проверенные карточки ошибок</h2>{rows}<div class="notice">Не выполняйте самостоятельный ремонт газовой арматуры, автоматики безопасности и дымохода. При сомнениях обратитесь в авторизованный сервис.</div>'
        folder = SITE / "proizvoditeli" / slug
        folder.mkdir(parents=True)
        (folder / "index.html").write_text(page(label + " — расшифровка кодов ошибок", "Справочник кодов ошибок котлов " + name + ". Проверенные значения и безопасные рекомендации.", body, BASE + "/proizvoditeli/" + slug + "/"), encoding="utf-8")

    error_items = "".join(
        f'<li><a href="/oshibkikotla/kody-oshibok/{html.escape(str(e.get("slug", "")))}.html">{html.escape(str(e.get("brand", "")))} {html.escape(str(e.get("code", "")))}</a> — {html.escape(str(e.get("title", "")))}</li>'
        for e in errors
    ) or '<p>Каталог пополняется проверенными карточками. Каждая расшифровка будет привязана к производителю и модели.</p>'
    catalog_body = f'<p class="muted"><a href="/oshibkikotla/">Главная</a></p><h1>Каталог кодов ошибок газовых котлов</h1><p class="lead">Список опубликованных расшифровок, прошедших проверку источников.</p><ul>{error_items}</ul>'
    (SITE / "kody-oshibok" / "index.html").write_text(page("Каталог кодов ошибок газовых котлов", "Каталог проверенных кодов ошибок газовых котлов разных производителей.", catalog_body, BASE + "/kody-oshibok/"), encoding="utf-8")

    for error in errors:
        slug = str(error.get("slug", "")).strip()
        if not slug:
            continue
        brand = html.escape(str(error.get("brand", "")))
        code = html.escape(str(error.get("code", "")))
        title = html.escape(str(error.get("title", "")))
        description = html.escape(str(error.get("description", "")))
        source = html.escape(str(error.get("source_url", "")), quote=True)
        source_name = html.escape(str(error.get("source_name", "Источник")))
        content = f'<p class="muted"><a href="/oshibkikotla/">Главная</a> / <a href="/oshibkikotla/kody-oshibok/">Коды ошибок</a></p><h1>{brand}: ошибка {code}</h1><p class="lead">{title}</p><h2>Что означает код</h2><p>{description}</p><h2>Источник проверки</h2><p><a href="{source}" rel="nofollow noopener">{source_name}</a></p><div class="notice">Уточните точную модель котла. Если инструкция предписывает обратиться в сервис, не пытайтесь обходить защиту или ремонтировать газовую часть самостоятельно.</div>'
        (SITE / "kody-oshibok" / (slug + ".html")).write_text(page(f"{brand} {code} — расшифровка ошибки", f"Что означает ошибка {code} на котле {brand}: проверенная информация и источник.", content, BASE + "/kody-oshibok/" + slug + ".html"), encoding="utf-8")

    urls = [BASE + "/", BASE + "/kody-oshibok/"] + [BASE + "/proizvoditeli/" + slug + "/" for slug, _, _ in BRANDS]
    urls += [BASE + "/kody-oshibok/" + str(e.get("slug")) + ".html" for e in errors if e.get("slug")]
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{html.escape(u)}</loc></url>\n" for u in urls) + "</urlset>\n"
    (SITE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (SITE / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: " + BASE + "/sitemap.xml\n", encoding="utf-8")
    print(f"Сайт собран: {len(urls)} URL; проверенных карточек ошибок: {verified_count}; найдено материалов в очереди: {len(discovered.get('items', []))}")


if __name__ == "__main__":
    main()
