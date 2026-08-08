# Maharashtra Gas Solutions — website

Django website for **Maharashtra Gas Solutions** (महाराष्ट्र गॅस सोल्यूशन्स),
_EPC - Gas Storage & Pipeline Services_, Pune.

All company details (name, tagline, GSTIN, Udyam number, contact person, phone,
email, office and works addresses) and the nine product & service lines live in
one file: [core/company.py](core/company.py). Edit that file to update the site —
every page and the footer read from it.

## Run it

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Pages

| URL | Page |
| --- | --- |
| `/` | Home — hero, service cards, strengths, sectors, locations |
| `/about/` | About — company profile, codes & compliance, company details table |
| `/services/` | Products & Services — all nine lines with scope, plus the 6-stage delivery process |
| `/services/<slug>/` | Individual service page with full scope and enquiry link |
| `/contact/` | Contact details + enquiry form |
| `/admin/` | Django admin — read the enquiries received |

## Enquiries

The contact form saves to the `Enquiry` model and emails
`mahagas.solutions@gmail.com`. In development the email backend is the console,
so the message is printed in the terminal instead of being sent.

To read enquiries in the admin, create a login first:

```bash
python manage.py createsuperuser
```

Enquiries are listed with name, company, phone, service, city and date, and can
be marked **Followed up** directly from the list.

## Before going live

1. Set real environment variables instead of the development defaults in
   [mgs_site/settings.py](mgs_site/settings.py):
   - `DJANGO_SECRET_KEY` — a fresh random key
   - `DJANGO_DEBUG=0`
   - `DJANGO_ALLOWED_HOSTS=maharashtragassolutions.in,www.maharashtragassolutions.in`
2. Configure a real SMTP backend so enquiry emails are actually delivered
   (replace `EMAIL_BACKEND` and add `EMAIL_HOST`, `EMAIL_HOST_USER`,
   `EMAIL_HOST_PASSWORD`, `EMAIL_PORT`, `EMAIL_USE_TLS`).
3. Run `python manage.py collectstatic` and serve `staticfiles/` from the web
   server (or add WhiteNoise).
4. Serve over HTTPS and consider `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`
   and `CSRF_COOKIE_SECURE`.

## Assets

The flame logo in [static/img/logo.svg](static/img/logo.svg) is a vector
approximation of the stationery mark. If you have the original artwork, drop it
in as `static/img/logo.svg` (or update the `<img>` src in
[templates/base.html](templates/base.html)) for an exact match.
