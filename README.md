# Restraurant-Website-for-project
Website i did for a web development class
https://calebmayaka.github.io/COMP-341-SUBMISSION/#go_to_top

## Django version (341.calebmayaka.com)

The same site is served by a small Django project (`config/`, `core/`, `templates/`),
live at https://341.calebmayaka.com. The root `index.html` still works for GitHub Pages.

Local development:

    pip install -r requirements.txt
    DJANGO_DEBUG=1 python manage.py migrate
    DJANGO_DEBUG=1 python manage.py runserver

Tests: `DJANGO_DEBUG=1 python manage.py test`

Production (VPS): Docker + Caddy + shared PostgreSQL. Server files live in `deploy/vps/`;
deploy with `/srv/apps/341.calebmayaka.com/bin/deploy.sh`, roll back with `bin/rollback.sh`.
Needs `DJANGO_SECRET_KEY` and `DB_*` in the server's `.env`.
