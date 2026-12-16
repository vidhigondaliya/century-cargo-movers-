# Century Cargo Movers – Transport and Shipment Management System
## Document 03: Application Sitemap and Module Identification

| Metadata | Details |
| :--- | :--- |
| **Document Status** | Draft – Week 1 Discovery Deliverable (For Client Review & Sign-Off) |
| **Phase** | Week 1: Discovery – All Modules |
| **Target Django App** | `main` (mounted via `core/urls.py`) |
| **Prepared By** | Senior Software Architect & Business Analyst |
| **Last Updated** | December 15, 2026 |

---

## 1. Module Identification

All application capabilities are organized into functional modules grouped by the three portal areas. Every module maps directly to the `main` Django app architecture while maintaining strict role-based isolation.

### 1.1 Public & Customer Portal Modules

| Module ID | Module Name | Core Responsibilities | Primary Users |
| :---: | :--- | :--- | :--- |
| **MOD-PUB-01** | **Public Landing & Quick Track** | Branded landing page, service overview, quick public shipment tracking lookup (by Tracking ID), and links to login/register. | Public / Anonymous |
| **MOD-PUB-02** | **Authentication & Account Access** | Customer registration, role-aware login, logout, password reset, and post-login role redirection (Customer / Staff / Admin). | All Roles (Entry) |
| **MOD-CUS-01** | **Customer Dashboard** | Summary metrics (Pending Requests, Open Quotations, Active Shipments, Delivered Count), recent notifications, and quick action shortcuts. | Customer |
| **MOD-CUS-02** | **Transport Request Submission** | Multi-section request form capturing pickup details, delivery details, cargo category, weight, dimensions, quantity, and handling notes. | Customer |
| **MOD-CUS-03** | **Customer Quotation Review** | List and detail views of received quotes showing cost breakdown, transit estimate, validity date, and actions to **Accept**, **Request Revision**, or **Decline**. | Customer |
| **MOD-CUS-04** | **Customer Bookings & Live Tracking** | Confirmed booking details, assigned dispatch summary, and milestone timeline (`Confirmed` → `Picked Up` → `In Transit` → `Out for Delivery` → `Delivered`). | Customer |
| **MOD-CUS-05** | **Customer Profile & Address Book** | Manage contact details, company profile, password changes, and saved pickup/delivery addresses. | Customer |

### 1.2 Transport Staff Portal Modules

| Module ID | Module Name | Core Responsibilities | Primary Users |
| :---: | :--- | :--- | :--- |
| **MOD-STF-01** | **Staff Operations Dashboard** | Daily operational queue counts (New Requests to Quote, Revision Requests, Today's Pickups, In-Transit Shipments, Exceptions). | Transport Staff |
| **MOD-STF-02** | **Incoming Request Triage** | Filterable queue of submitted requests, cargo/route inspection, completeness verification, and clarification notes. | Transport Staff |
| **MOD-STF-03** | **Quotation Builder & Management** | Create, price, revise, and issue quotations against requests; set validity dates and operational terms; monitor pending customer responses. | Transport Staff |
| **MOD-STF-04** | **Confirmed Booking & Dispatch Ops** | Manage customer-accepted bookings, schedule pickup dates/windows, and assign vehicle type/unit and driver details. | Transport Staff |
| **MOD-STF-05** | **Live Shipment Status Updater** | Progress active shipments through lifecycle milestones with timestamps, hub/location remarks, and delay/exception logging. | Transport Staff |

### 1.3 Administrator Dashboard Modules

| Module ID | Module Name | Core Responsibilities | Primary Users |
| :---: | :--- | :--- | :--- |
| **MOD-ADM-01** | **Executive Operations Dashboard** | System-wide KPIs (total requests, quote-to-booking conversion rate, active fleet dispatches, delayed shipments, recent audit events). | Administrator |
| **MOD-ADM-02** | **Customer Record Management** | Search, view, edit, activate, or suspend customer accounts and inspect per-customer request/shipment history. | Administrator |
| **MOD-ADM-03** | **Staff Account & Permission Management** | Create Transport Staff accounts, assign operational permission levels, reset access, and deactivate accounts. | Administrator |
| **MOD-ADM-04** | **Master Request & Shipment Oversight** | Global visibility over all requests, quotations, bookings, and shipments; reassign staff owners or perform administrative status overrides. | Administrator |
| **MOD-ADM-05** | **System Configuration & Reference Data** | Manage master lists (cargo categories, vehicle classes, default quote validity, notification toggles) once confirmed by client. | Administrator |

---

## 2. Hierarchical Application Sitemap

### 2.1 Visual Sitemap Diagram

```mermaid
flowchart TD
    Root["Century Cargo Movers Web App"] --> Public["Public Area"]
    Root --> Customer["Customer Portal"]
    Root --> Staff["Transport Staff Portal"]
    Root --> Admin["Administrator Dashboard"]

    Public --> P1["Home / Services"]
    Public --> P2["Public Quick Track"]
    Public --> P3["Login / Register / Password Reset"]

    Customer --> C1["Customer Dashboard"]
    Customer --> C2["Transport Requests"]
    C2 --> C2a["Submit New Request"]
    C2 --> C2b["My Requests List & Detail"]
    Customer --> C3["Quotations"]
    C3 --> C3a["Pending & Past Quotes"]
    C3 --> C3b["Quote Detail & Accept/Decline"]
    Customer --> C4["Bookings & Tracking"]
    C4 --> C4a["Confirmed Bookings List"]
    C4 --> C4b["Live Shipment Timeline"]
    Customer --> C5["My Profile & Addresses"]

    Staff --> S1["Staff Operations Dashboard"]
    Staff --> S2["Request Queue"]
    S2 --> S2a["Incoming Requests"]
    S2 --> S2b["Request Detail & Review"]
    Staff --> S3["Quotation Workspace"]
    S3 --> S3a["Generate / Revise Quote"]
    S3 --> S3b["Sent Quotations Tracker"]
    Staff --> S4["Confirmed Bookings & Dispatch"]
    S4 --> S4a["Assign Vehicle / Driver"]
    Staff --> S5["Live Shipment Status Console"]
    S5 --> S5a["Update Milestone & Remarks"]

    Admin --> A1["Admin Executive Dashboard"]
    Admin --> A2["Customer Management"]
    A2 --> A2a["Customer Directory & History"]
    A2 --> A2b["Edit / Activate / Suspend"]
    Admin --> A3["Staff Management"]
    A3 --> A3a["Staff Directory & Roles"]
    A3 --> A3b["Create / Edit Staff Permissions"]
    Admin --> A4["Global Operations Oversight"]
    A4 --> A4a["All Requests & Quotes"]
    A4 --> A4b["All Bookings & Shipments"]
    Admin --> A5["Master Data & Settings"]
```

### 2.2 Complete Page & Sub-Page Inventory

| Portal Area | Page / Sub-Page | Parent Page | Purpose |
| :--- | :--- | :--- | :--- |
| **Public** | Home / Landing Page | — | Brand overview, workflow highlights, CTAs for Request/Login |
| **Public** | Quick Shipment Track | Home | Lookup public milestone summary via Tracking ID |
| **Public** | Sign In | Home | Role-aware login routing to Customer, Staff, or Admin dashboard |
| **Public** | Customer Registration | Sign In | Self-service account creation for new shippers |
| **Public** | Password Reset Flow | Sign In | Email/token-based password recovery |
| **Customer** | Customer Dashboard | — | Overview cards, pending quote alerts, active shipment widget |
| **Customer** | New Transport Request | Customer Dashboard | Form for pickup, delivery, cargo specs, and schedule |
| **Customer** | My Requests List | Customer Dashboard | Filterable table of submitted requests and statuses |
| **Customer** | Request Detail & Quote View | My Requests List | Full request summary plus linked quotation breakdown & actions |
| **Customer** | My Quotations List | Customer Dashboard | Quick view of quotes awaiting decision, accepted, or expired |
| **Customer** | Confirmed Bookings List | Customer Dashboard | Active and historical confirmed bookings |
| **Customer** | Shipment Tracking Detail | Confirmed Bookings List | Timestamped visual timeline & delivery status remarks |
| **Customer** | Profile & Saved Addresses | Customer Dashboard | Account info, password update, saved pickup/delivery locations |
| **Staff** | Staff Operations Dashboard | — | Daily operational metrics and priority action queues |
| **Staff** | Incoming Requests Queue | Staff Dashboard | Filter/search requests (`Pending Review`, `Revision Requested`) |
| **Staff** | Request Review & Quote Form | Incoming Requests Queue | Inspect cargo specs and generate/revise price quotation |
| **Staff** | Quotations Tracker | Staff Dashboard | Track sent quotes awaiting customer approval or expiring soon |
| **Staff** | Confirmed Bookings Queue | Staff Dashboard | Bookings ready for scheduling and vehicle/driver assignment |
| **Staff** | Booking Dispatch Detail | Confirmed Bookings Queue | Assign transport resource, pickup slot, and dispatch notes |
| **Staff** | Active Shipments Console | Staff Dashboard | List of active shipments requiring milestone updates |
| **Staff** | Update Shipment Status Page | Active Shipments Console | Post new status milestone, location note, and delivery confirmation |
| **Admin** | Admin Executive Dashboard | — | System-wide KPIs, pipeline volume, SLA/delay alerts |
| **Admin** | Customer Directory | Admin Dashboard | Searchable list of all customer accounts |
| **Admin** | Customer Detail & Actions | Customer Directory | View customer history, edit profile, toggle active/suspended |
| **Admin** | Staff Directory | Admin Dashboard | List of Transport Staff and Admin accounts |
| **Admin** | Create / Edit Staff Account | Staff Directory | Provision staff login, assign role/permissions, deactivate user |
| **Admin** | All Requests & Quotations | Admin Dashboard | Cross-system oversight, staff assignment, and SLA tracking |
| **Admin** | All Bookings & Shipments | Admin Dashboard | Global shipment monitor with administrative override capability |
| **Admin** | Reference Data & Settings | Admin Dashboard | Manage cargo categories, vehicle types, and system preferences |

---

## 3. Navigation & Cross-Role User Flow Mapping

The core business journey connects the **Customer Portal**, **Transport Staff Portal**, and **Administrator Dashboard** through deterministic status transitions:

```mermaid
sequenceDiagram
    actor C as Customer
    participant CP as Customer Portal
    participant SP as Staff Portal
    actor S as Transport Staff
    participant AD as Admin Dashboard
    actor A as Administrator

    C->>CP: 1. Submit Transport Request
    Note over CP,SP: Status: PENDING_REVIEW
    CP-->>SP: Appears in Staff Incoming Queue
    CP-->>AD: Visible in Admin Global Oversight

    S->>SP: 2. Review Request & Generate Quotation
    Note over SP,CP: Status: QUOTED
    SP-->>CP: Quote appears in Customer Quotations & Request Detail

    C->>CP: 3. Review & Accept Quotation
    Note over CP,SP: Status: BOOKING_CONFIRMED + Tracking ID Generated
    CP-->>SP: Moves to Staff Confirmed Bookings Queue

    S->>SP: 4. Assign Dispatch & Update Live Milestones
    Note over SP,CP: PICKED_UP -> IN_TRANSIT -> OUT_FOR_DELIVERY -> DELIVERED
    SP-->>CP: Live timeline updates in Customer Tracking View
    SP-->>AD: KPI & operational logs updated in real time

    A->>AD: 5. Monitor SLAs, Manage Users & Intervene if Delayed
```

### Navigation Handoff Rules
- **Post-Login Routing:** A single `/login/` endpoint authenticates the user and redirects automatically based on role:
  - `Customer` → `/portal/` (Customer Dashboard)
  - `Transport Staff` → `/staff/` (Staff Operations Dashboard)
  - `Administrator` → `/manage/` (Administrator Dashboard — kept separate from Django's built-in `/admin/` technical backend)
- **Unauthorized Access Handling:** Attempting to navigate to another role's URL prefix returns an HTTP `403 Forbidden` screen (or redirects safely with an access warning), never leaking record existence.
- **Entity Cross-Linking:**
  - From **Request Detail**, users can jump directly to the linked **Quotation**.
  - From an **Accepted Quotation**, users jump directly to the **Confirmed Booking** and **Shipment Tracking** view.

---

## 4. Preliminary Django URL / Route Structure (`main` App)

> **DRAFT – TO BE FINALIZED DURING DESIGN & DEVELOPMENT**
> No routes have been registered in `core/urls.py` or `main/urls.py` during Week 1 Discovery. The route structure below serves as the architectural blueprint for Week 2 implementation.

Assuming `core/urls.py` delegates root paths to `include('main.urls')` (while reserving `/django-admin/` or `/admin/` for Django's internal superuser database console):

### 4.1 Public & Authentication Routes

| URL Pattern | Django Route Name (`main:...`) | Purpose | Access |
| :--- | :--- | :--- | :--- |
| `/` | `home` | Public landing page | Public |
| `/track/` | `public_track` | Quick shipment status lookup by Tracking ID | Public |
| `/login/` | `login` | Role-aware sign-in page | Public |
| `/logout/` | `logout` | Session termination | Authenticated |
| `/register/` | `register` | Customer self-registration | Public |
| `/password-reset/` | `password_reset` | Password recovery flow | Public |

### 4.2 Customer Portal Routes (`/portal/...`)

| URL Pattern | Django Route Name (`main:...`) | Purpose | Access |
| :--- | :--- | :--- | :--- |
| `/portal/` | `customer_dashboard` | Customer summary dashboard | Customer |
| `/portal/requests/` | `customer_request_list` | List customer's transport requests | Customer (Own) |
| `/portal/requests/new/` | `customer_request_create` | Submit new transport request | Customer |
| `/portal/requests/<str:ref_id>/` | `customer_request_detail` | View request specs & linked quotation | Customer (Own) |
| `/portal/quotations/` | `customer_quotation_list` | List quotations received | Customer (Own) |
| `/portal/quotations/<str:quote_id>/` | `customer_quotation_detail` | Inspect quote breakdown | Customer (Own) |
| `/portal/quotations/<str:quote_id>/respond/` | `customer_quotation_respond` | Accept (confirm booking), Decline, or Request Revision | Customer (Own) |
| `/portal/bookings/` | `customer_booking_list` | List confirmed bookings | Customer (Own) |
| `/portal/bookings/<str:booking_id>/` | `customer_booking_detail` | Booking summary & live shipment tracking timeline | Customer (Own) |
| `/portal/profile/` | `customer_profile` | Edit profile & saved addresses | Customer (Own) |

### 4.3 Transport Staff Portal Routes (`/staff/...`)

| URL Pattern | Django Route Name (`main:...`) | Purpose | Access |
| :--- | :--- | :--- | :--- |
| `/staff/` | `staff_dashboard` | Operations KPIs & priority queues | Staff / Admin |
| `/staff/requests/` | `staff_request_list` | Incoming request triage queue | Staff / Admin |
| `/staff/requests/<str:ref_id>/` | `staff_request_detail` | Inspect request & prepare action | Staff / Admin |
| `/staff/requests/<str:ref_id>/quote/` | `staff_quotation_create` | Generate or revise quotation for request | Staff / Admin |
| `/staff/quotations/` | `staff_quotation_list` | Monitor sent/pending/accepted quotes | Staff / Admin |
| `/staff/bookings/` | `staff_booking_list` | Confirmed bookings & dispatch queue | Staff / Admin |
| `/staff/bookings/<str:booking_id>/` | `staff_booking_detail` | Manage dispatch, vehicle/driver assignment | Staff / Admin |
| `/staff/shipments/` | `staff_shipment_list` | Active shipments console | Staff / Admin |
| `/staff/shipments/<str:tracking_id>/update/` | `staff_shipment_update` | Post live shipment status milestone & notes | Staff / Admin |

### 4.4 Administrator Dashboard Routes (`/manage/...`)

| URL Pattern | Django Route Name (`main:...`) | Purpose | Access |
| :--- | :--- | :--- | :--- |
| `/manage/` | `admin_dashboard` | Executive operations & SLA dashboard | Admin |
| `/manage/customers/` | `admin_customer_list` | Search & filter all customer records | Admin |
| `/manage/customers/<int:user_id>/` | `admin_customer_detail` | Edit customer record, view history, toggle status | Admin |
| `/manage/staff/` | `admin_staff_list` | List Transport Staff & Admin accounts | Admin |
| `/manage/staff/new/` | `admin_staff_create` | Create new staff account & assign permissions | Admin |
| `/manage/staff/<int:user_id>/edit/` | `admin_staff_edit` | Update staff permissions or deactivate account | Admin |
| `/manage/requests/` | `admin_request_oversight` | Global view of all requests & quotations | Admin |
| `/manage/shipments/` | `admin_shipment_oversight` | Global view of all bookings, shipments & overrides | Admin |
| `/manage/settings/` | `admin_settings` | Cargo categories, vehicle types & system config | Admin |
