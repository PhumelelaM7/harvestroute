# HarvestRoute

Live site: [HarvestRoute](https://harvestroute.pythonanywhere.com/)

Portfolio page: [MostOdd Software Solutions Projects](https://mostodd.pythonanywhere.com/projects/)

HarvestRoute is a Django site for South African buyers of used farm and plant machinery. It has plain-English buying guides for bringing used tractors, excavators, TLBs and loaders from the UK into South Africa through Durban, a used-tractor inspection checklist, a repayment calculator, and an equipment finance enquiry form that can be passed to an independent broker with the visitor's consent.

## Run locally

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Set `DJANGO_SECRET_KEY` in `.env`. After Django is installed, this prints a key you can paste in:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

`.env` is listed in `.gitignore`.

```bash
python manage.py migrate
python manage.py runserver
```

`migrate` creates the SQLite database at `db.sqlite3`. The development server is at `http://127.0.0.1:8000/`.

## Tests

```bash
python manage.py test
```

Settings require `DJANGO_SECRET_KEY`, so a local `.env` (or the variable in the environment) has to be in place before this command. GitHub Actions runs the same command on Python 3.13. See `.github/workflows/tests.yml`.

## Pages

Paths below are the ones registered in `harvestroute/urls.py` and `core/guides.py`.

- `/` landing page, with guide search and a repayment estimate
- `/guides/` list of guides
- `/guides/importing-tractors-uk-to-south-africa/` used tractor import guide
- `/guides/importing-construction-machinery-uk-to-south-africa/` construction machinery import guide (excavators, TLBs and loaders)
- `/guides/used-tractor-inspection-checks/` used tractor inspection checks before you pay
- `/finance/` repayment calculator and equipment finance enquiry form
- `/buyers-pack/` Buyer's Pack signup
- `/credits/` photo credits
- `/admin/` Django admin. Finance leads and Buyer's Pack signups are registered in `core/admin.py`.

## Environment variables

`harvestroute/settings.py` reads these from the environment, and `python-dotenv` loads a `.env` file in the project root. The names below are the ones in `.env.example`.

- `DJANGO_SECRET_KEY` is required. If it is empty, startup raises `ImproperlyConfigured`.
- `DJANGO_DEBUG` is `True` in the example file, for local use. If the variable is unset, settings leave debug off.
- `DJANGO_ALLOWED_HOSTS` in the example is `127.0.0.1,localhost`. That is also the default when the variable is unset.
- `DJANGO_SITE_URL` is optional. It is the public site address for canonical links, the sitemap and social tags. If unset, settings use `https://harvestroute.pythonanywhere.com`. The lead alert's admin link is built from this address.
- The example file also shows these production HTTPS settings, commented out: `DJANGO_CSRF_TRUSTED_ORIGINS`, `DJANGO_SECURE_SSL_REDIRECT`, `DJANGO_SECURE_HSTS_SECONDS`, `DJANGO_BEHIND_HTTPS_PROXY`.
- `DJANGO_LEAD_ALERT_TO` is optional. Set one address, or several separated by commas, to email the owner when a visitor submits a new equipment finance enquiry (step 1 only) or a new Buyer's Pack signup. When this variable is unset, no alert is sent and the forms behave as they do today.
- `DJANGO_EMAIL_HOST`, `DJANGO_EMAIL_PORT`, `DJANGO_EMAIL_HOST_USER`, `DJANGO_EMAIL_HOST_PASSWORD`, `DJANGO_EMAIL_USE_TLS`, and `DJANGO_DEFAULT_FROM_EMAIL` are the SMTP settings for that alert. `DJANGO_EMAIL_PORT` defaults to 25. `DJANGO_EMAIL_USE_TLS` stays off until you set it. `DJANGO_DEFAULT_FROM_EMAIL` defaults to `webmaster@localhost` until you set your own sender address. With `DJANGO_DEBUG=True` and no `DJANGO_EMAIL_HOST`, Django prints the message to the console.

A finance alert includes the visitor's name, equipment, province, price band, and timeline. A Buyer's Pack alert includes the name and equipment interest. Both include a link to that record in `/admin/`, built from `DJANGO_SITE_URL`. Neither message includes the visitor's phone number or email address. A failed send is logged and the visitor still gets the normal form response; the lead stays saved.

Supply your own sender mailbox (`DJANGO_DEFAULT_FROM_EMAIL`, and `DJANGO_EMAIL_HOST_USER` when the server requires a login). Confirm that outbound SMTP is allowed on the host before relying on delivery. `.env.example` lists the variable names only. It does not name an email provider.

## Guides

The guides are drafts until they are reviewed by Xola. The import guides also need a licensed clearing agent. See the note at the top of `core/guides.py`.
