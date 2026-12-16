# Century Cargo Movers – Transport and Shipment Management System
## Document 01: Project Requirements and Workflow Planning

| Metadata | Details |
| :--- | :--- |
| **Document Status** | Draft – Week 1 Discovery Deliverable (For Client Review & Sign-Off) |
| **Phase** | Week 1: Discovery – All Modules |
| **Target Platform** | Django Web Application (`core` project / `main` app) |
| **Prepared By** | Senior Software Architect & Business Analyst |
| **Last Updated** | December 15, 2026 |

---

## 1. Project Purpose & Scope Overview

### 1.1 Business Purpose
**Century Cargo Movers** requires a centralized, web-based **Transport and Shipment Management System** to digitize and streamline end-to-end freight and cargo operations. Today, manual coordination via phone calls, spreadsheets, and ad-hoc messaging creates delays in quoting, limited visibility into active bookings, and fragmented tracking for customers.

This platform will unify **Customers**, **Transport Staff**, and **Administrators** inside a single role-based portal—enabling structured shipment requests, transparent quotation workflows, controlled booking confirmations, and real-time shipment milestone tracking.

### 1.2 In-Scope Capabilities (Phase 1 / MVP)
- **Role-Based Web Portals:** Dedicated authenticated experiences for Customers, Transport Staff, and Administrators built on the Django `core` project and `main` application.
- **Transport Request Management:** Structured intake of pickup/delivery addresses, schedule preferences, cargo type, weight, dimensions, and special handling instructions.
- **Quotation Lifecycle:** Staff review of incoming requests, calculation/entry of price quotes, customer review, acceptance/rejection, and quote expiration/revision handling.
- **Booking & Dispatch Management:** Conversion of accepted quotations into confirmed bookings, vehicle/driver assignment by staff, and operational scheduling.
- **Shipment & Delivery Tracking:** Step-by-step live status progression from pickup to final delivery with timestamped status history visible to all authorized roles.
- **Administrative Oversight:** Centralized management of customer profiles, staff accounts and permissions, request/booking oversight, and operational monitoring.

### 1.3 Out-of-Scope / Future Phase Candidates (Pending Confirmation)
- Native iOS/Android mobile apps for drivers or customers (responsive web UI is included in Phase 1).
- Automated GPS telematics hardware integration from third-party fleet trackers.
- Full accounting/ERP ledger, payroll, and fleet maintenance inventory.
- Online payment processing, automated distance pricing, and SMS/WhatsApp gateways (tracked in Section 5 for client confirmation).

---

## 2. User Roles & Access Boundaries

The system enforces strict **Role-Based Access Control (RBAC)** so each user sees only the workflows and records relevant to their operational role.

### 2.1 Role Breakdown

| Role | Primary Persona | Core Responsibilities | Access Scope |
| :--- | :--- | :--- | :--- |
| **Customer** | Individual shippers, SMEs, or corporate logistics coordinators | Register/sign in, submit transport requests, review/accept/decline quotations, confirm bookings, track active & past shipments | Own account profile, own requests, own quotations, own bookings & shipment tracking history |
| **Transport Staff** | Dispatchers, pricing coordinators, and operations officers | Triage incoming requests, prepare and issue quotations, manage confirmed bookings, assign transport resources, update live shipment statuses | All assigned or queue-visible customer requests, quotations, bookings, and shipment status logs (no system-wide admin settings) |
| **Administrator** | Operations managers, business owners, and system administrators | Manage customer records, create/manage staff accounts and role permissions, oversee all requests/quotations/bookings, monitor KPIs and operational exceptions | Full platform visibility across customers, staff, requests, quotations, bookings, shipments, and configuration settings |

### 2.2 Role Capability Matrix

| Capability / Module | Customer | Transport Staff | Administrator |
| :--- | :---: | :---: | :---: |
| Self-Registration & Profile Management | Yes | Profile View/Edit | Full Management |
| Submit Transport Request | Yes | No (Create on behalf: *TBD*) | View / Override |
| View Incoming Request Queue | Own Only | Yes | Yes (All) |
| Generate & Send Quotations | No | Yes | View / Override |
| Accept / Decline Quotation & Confirm Booking | Yes (Own) | View Status | View / Override |
| Update Shipment & Delivery Statuses | View Only (Own) | Yes | Yes (All) |
| Manage Customer Accounts | Own Only | View Contact Info | Create / Edit / Suspend |
| Manage Staff Accounts & Permissions | No | No | Create / Edit / Deactivate |
| Operational Monitoring & Reports | Personal History | Daily Ops Queue | Full System Dashboard |

---

## 3. End-to-End Functional Workflows

### 3.1 High-Level Lifecycle Overview

```mermaid
flowchart LR
    A["1. Transport Request Submitted<br/>(Customer)"] --> B["2. Request Reviewed & Quoted<br/>(Transport Staff)"]
    B --> C{"3. Quotation Decision<br/>(Customer)"}
    C -- "Accepted" --> D["4. Booking Confirmed<br/>(System / Staff)"]
    C -- "Revision Requested" --> B
    C -- "Declined / Expired" --> E["Closed - Not Booked"]
    D --> F["5. Pickup & In-Transit Updates<br/>(Transport Staff)"]
    F --> G["6. Delivered & Completed<br/>(Transport Staff / Customer View)"]
```

### 3.2 Customer Workflow

1. **Account Access & Onboarding**
   - New customers register with full name/company name, email, phone number, and password (or sign in to an existing account).
   - Authenticated customers land on their **Customer Dashboard**, showing active requests, pending quotations, confirmed bookings, and active shipments.
2. **Submitting a Transportation Request**
   - Customer navigates to **New Transport Request** and enters:
     - **Pickup Details:** Contact name, phone, pickup address, city/zone, preferred pickup date/time window.
     - **Delivery Details:** Recipient name, phone, delivery address, city/zone, target delivery window.
     - **Cargo Specifications:** Cargo category/type (e.g., general freight, fragile, palletized, perishable), total weight (kg/lbs), dimensions (L × W × H), package count, and special handling instructions.
   - Upon submission, the system assigns a unique Request Reference ID (e.g., `REQ-YYYYMMDD-XXXX`) with status **`Pending Review`**.
3. **Viewing Quotations**
   - When Transport Staff issues a quotation, the customer receives a status update (and notification per client-confirmed channels).
   - Customer opens the quotation view to inspect itemized/summary charges, estimated transit window, terms, and quote validity date.
4. **Confirming Bookings**
   - Customer selects **Accept Quotation & Confirm Booking** (or **Decline** / **Request Revision** with comments).
   - Acceptance transitions the request into a **Confirmed Booking** with a unique Booking Reference ID (e.g., `BKG-YYYYMMDD-XXXX`) and generates a Shipment Tracking ID.
5. **Tracking Shipments**
   - Customer views the **Shipment Tracking** page for real-time milestone progress (`Booking Confirmed` → `Scheduled for Pickup` → `Picked Up` → `In Transit` → `Out for Delivery` → `Delivered`), along with timestamps and staff remarks.

### 3.3 Transport Staff Workflow

1. **Reviewing Incoming Transport Requests**
   - Transport Staff signs in to the **Operations Portal** and views the incoming queue filtered by status (`Pending Review`, `Revision Requested`, `Urgent`).
   - Staff verifies completeness of pickup/delivery addresses, cargo weight/dimensions, and special handling requirements. If details are missing, staff can flag/message or request clarification.
2. **Generating and Sending Quotations**
   - Staff calculates freight charges (based on cargo weight, dimensions/volumetric weight, distance/route, and vehicle requirement), adds validity dates and operational notes, and submits the quotation.
   - The request status updates to **`Quoted`** and becomes immediately visible in the customer's portal.
3. **Managing Confirmed Bookings**
   - Once a customer accepts a quote, the booking appears in the **Confirmed Bookings** queue.
   - Staff confirms pickup schedule, assigns internal vehicle/driver details (text/reference assignment in Phase 1), and prepares dispatch.
4. **Updating Live Shipment & Delivery Statuses**
   - As cargo moves through operational stages, staff updates the shipment milestone status with optional location notes and timestamps:
     - `Scheduled for Pickup`
     - `Picked Up`
     - `In Transit`
     - `Out for Delivery`
     - `Delivered` (or `Delayed / Exception` with reason note)
   - Each update appends to an immutable **Shipment Status History** log visible to the Customer and Administrator.

### 3.4 Administrator Workflow

1. **Managing Customer Records**
   - Administrator views the complete Customer directory, inspects customer shipment history, updates contact/account details if needed, and activates or suspends accounts.
2. **Managing Staff Accounts & Permissions**
   - Administrator creates Transport Staff accounts, assigns operational roles/permissions (e.g., standard dispatcher vs. senior operations lead), resets access if required, and deactivates departing staff.
3. **Overseeing All Transport Requests & Quotations**
   - Administrator accesses a master view of all requests, quotations, and bookings across all customers and staff—enabling bottleneck detection (e.g., unquoted requests exceeding SLA) and manual reassignment or status override when necessary.
4. **Monitoring Overall Shipment Operations**
   - Administrator monitors the **Executive Operations Dashboard**: total active requests, quote conversion rate, confirmed bookings in progress, on-time vs. delayed shipments, and recent operational audit activity.

---

## 4. Non-Functional Requirements

| Category | Requirement Specification |
| :--- | :--- |
| **Authentication & RBAC** | Secure Django session-based authentication with salted password hashing (`PBKDF2`/`Argon2`), CSRF protection, and strict route-level permission decorators/mixins preventing horizontal (customer-to-customer) and vertical (customer-to-staff/admin) privilege escalation. |
| **Data Security & Privacy** | HTTPS/TLS in production, environment-variable management for secrets (`SECRET_KEY`, DB/API credentials), input validation & ORM parameterization against SQL injection/XSS, and strict scoping of customer PII and shipment records. |
| **Auditability & Status History** | All quotation issuances, booking confirmations, and shipment status updates must record the acting user, timestamp, previous state, and new state for operational traceability. |
| **Status Notifications** | Users must see clear in-app status indicators and alerts on key state transitions (Request Submitted, Quote Sent, Booking Confirmed, Shipment Status Updated). External email/SMS triggers are subject to client confirmation (Section 5). |
| **Usability & Responsiveness** | Clean, mobile-friendly responsive web interface so customers and staff can access dashboards, forms, and tracking pages across desktop, tablet, and mobile browsers. |
| **Performance & Maintainability** | Server-rendered Django views with indexed database queries on reference IDs and statuses, paginated list views for large request/shipment tables, and modular separation inside the `main` app. |

---

## 5. API & Client Confirmation Checklist

The following external integrations and APIs are identified as potential enhancements to the core platform. **No third-party SDKs or API integrations will be built until confirmed by Century Cargo Movers.**

| # | Integration Area | Potential Use Case in System | Trigger Point | Status |
| :---: | :--- | :--- | :--- | :---: |
| 1 | **Transactional Email Service** (e.g., SMTP / SendGrid / Amazon SES) | Send account verification, quotation alerts, booking confirmations, and delivery notifications | Account signup, Quote Sent, Booking Confirmed, Delivered | **Pending Client Confirmation** |
| 2 | **SMS / WhatsApp Notification API** (e.g., Twilio / Gupshup / Meta Cloud API) | Real-time SMS/WhatsApp alerts to customers or recipients during pickup and out-for-delivery milestones | Quote Sent, Picked Up, Out for Delivery, Delivered | **Pending Client Confirmation** |
| 3 | **Maps, Geocoding & Distance Calculation API** (e.g., Google Maps Distance Matrix / Mapbox / OpenRouteService) | Address autocomplete, route validation, and automated km/mileage calculation to assist Transport Staff quoting | Request Submission & Staff Quotation Screen | **Pending Client Confirmation** |
| 4 | **Online Payment Gateway** (e.g., Stripe / Razorpay / PayPal) | Allow customers to pay booking deposits or full freight invoices online upon accepting a quotation | Booking Confirmation Stage | **Pending Client Confirmation** |
| 5 | **PDF Document / Label Generation** (Internal library or external service) | Downloadable printable Quotation PDFs, Booking Receipts, or Waybills/Consignment Notes | Quote Issued & Booking Confirmed | **Pending Client Confirmation** |
| 6 | **Cloud Object Storage** (e.g., AWS S3 / Cloudflare R2) | Store cargo photos, signed Proof of Delivery (e-POD) attachments, or company branding assets | Delivery Confirmation & Admin Settings | **Pending Client Confirmation** |
