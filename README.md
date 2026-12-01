# Ошибки котлов — справочник

Статический SEO-справочник кодов ошибок и неисправностей газовых котлов.

## Автоматизация

GitHub Actions:
- трижды в день собирает новые публикации из RSS-поиска;
- сохраняет найденные материалы в `data/discovered.json` как очередь для проверки;
- пересобирает сайт и карту сайта;
- публикует результат в GitHub Pages.

Найденные публикации **не превращаются автоматически в инструкции по ремонту**. Коды, причины и способы устранения добавляются в `data/errors.json` только после проверки по документации производителя или другому надёжному источнику.

## Структура

- `data/errors.json` — проверенные карточки ошибок;
- `data/sources.json` — RSS-запросы для мониторинга;
- `data/discovered.json` — очередь найденных публикаций;
- `scripts/update_sources.py` — сбор RSS;
- `scripts/build_site.py` — генерация статического сайта;
- `.github/workflows/update.yml` — расписание и публикация.

## Локальная сборка

```bash
python scripts/update_sources.py
python scripts/build_site.py
```

Сайт собирается в каталог `site/`.

## GitHub Pages

В репозитории открой Settings → Pages и выбери **GitHub Actions** в разделе Build and deployment, если GitHub ещё не включил Pages автоматически.

Адрес проекта: https://kastomriko.github.io/oshibkikotla/
