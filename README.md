# Century Cargo Movers – Transport and Shipment Management System

A Django web application for **Century Cargo Movers** to digitize and manage freight operations across **Customers**, **Transport Staff**, and **Administrators**—covering public service information, quote and contact inquiries, transport requests, quotations, confirmed bookings, and live shipment tracking.

---

## Project Goal

Replace fragmented phone, email, and spreadsheet freight coordination with a unified, role-based web platform:

1. **Public Website & Intake:** Showcase transport services, service areas, and shipment workflows, while capturing public quote (`QuoteInquiry`) and contact (`ContactInquiry`) submissions.
2. **Customer Portal:** Enable customers to register, submit transportation requests with pickup/delivery and cargo details, review/accept quotations, confirm bookings, and track shipment milestones.
3. **Transport Staff Operations:** Provide dispatch and pricing teams with incoming request queues, quotation creation, booking dispatch assignment, and live shipment status updates.
4. **Administrative Oversight:** Give administrators centralized control over customer records, staff accounts/permissions, public inquiries, and end-to-end operational monitoring.

---

## Tech Stack & Project Structure

- **Backend:** Python 3.11, Django 5.2.20, SQLite (`db.sqlite3`)
- **Frontend:** Django Templates (`templates/`), custom CSS (`static/css/styles.css`), vanilla JS (`static/js/main.js`), SVG branding (`static/images/logo.svg`)
- **Project Package:** `CenturyCargoMovers/` (`settings.py`, `urls.py`, `wsgi.py`, `asgi.py`)
- **Registered Apps:**
  - `core` — Public website (`Home`, `About`, `Transport Services`, `Service Areas`, `Contact`, `Request a Quote`, `Workflow`, `Quick Track`)
  - `accounts` — Registration, login, logout, profile, and role-based redirects
  - `customers` — Customer portal overview
  - `transport_requests` — Transport request module
  - `quotations` — Freight quotation module
  - `bookings` — Confirmed booking & dispatch module
  - `shipments` — Shipment & live tracking module
  - `administration` — Staff/Admin dashboard and public inquiries ledger (`/administration/inquiries/`)
- **Project Documentation:** See [`docs/`](docs/):
  - [`docs/01_Requirements_and_Workflows.md`](docs/01_Requirements_and_Workflows.md) — Requirements, user roles, workflows, and API checklist
  - [`docs/02_Kickoff_and_Development_Plan.md`](docs/02_Kickoff_and_Development_Plan.md) — Kickoff summary, weekly roadmap, and sign-off process
  - [`docs/03_Application_Sitemap_and_Modules.md`](docs/03_Application_Sitemap_and_Modules.md) — Module breakdown, sitemap, and route plan

---

## Local Setup Steps

### 1. Clone the Repository
```bash
git clone https://github.com/vidhigondaliya/century-cargo-movers-.git
cd century-cargo-movers-
```

### 2. Create & Activate a Virtual Environment
**Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and set a secret key for local development:

**Windows (PowerShell):**
```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**
```bash
cp .env.example .env
```

Edit `.env` as needed:
```ini
DJANGO_SECRET_KEY=replace-with-a-long-random-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```
*(Never commit `.env` or `db.sqlite3` to version control.)*

### 5. Apply Database Migrations
```bash
python manage.py migrate
```

### 6. (Optional) Create an Administrator Account
```bash
python manage.py createsuperuser
```

### 7. Start the Development Server
```bash
python manage.py runserver
```
Open **http://127.0.0.1:8000/** in your browser.

---

## Running Tests

```bash
python manage.py test -v 2
```

---

## Key Routes

| Route | Purpose | Access |
| :--- | :--- | :--- |
| `/` | Public Home page | Public |
| `/about/` | About Century Cargo Movers | Public |
| `/services/` | Transport services, cargo categories & fleet classes | Public |
| `/service-areas/` | Pickup & delivery coverage corridors | Public |
| `/contact/` | Contact details & inquiry form | Public |
| `/request-quote/` | Public quote request form | Public |
| `/workflow/` | End-to-end shipment lifecycle overview | Public |
| `/track/` | Quick shipment tracking ID validation | Public |
| `/accounts/register/` | Customer registration | Public |
| `/accounts/login/` | Role-aware sign-in | Public |
| `/accounts/profile/` | Signed-in account profile & role | Authenticated |
| `/administration/inquiries/` | Submitted quote & contact inquiries | Staff / Admin |
| `/django-admin/` | Django built-in admin console | Staff / Superuser |
