# Century Cargo Movers – Transport and Shipment Management System
## Document 02: Project Kickoff and Development Plan

| Metadata | Details |
| :--- | :--- |
| **Document Status** | Draft – Week 1 Discovery Deliverable (For Client Review & Sign-Off) |
| **Phase** | Week 1: Discovery – All Modules |
| **Technical Baseline** | Python 3.11 + Django 5.2 (`core` project & `main` app initialized) |
| **Prepared By** | Senior Software Architect & Business Analyst |
| **Last Updated** | December 15, 2026 |

---

## 1. Kickoff Summary

### 1.1 Core Project Objectives
1. **Digitize Cargo Intake & Quoting:** Replace manual phone/email/spreadsheet request intake with a structured online request and quotation workflow.
2. **Enforce Role-Based Operations:** Provide tailored workspaces for **Customers**, **Transport Staff**, and **Administrators** with clear data isolation and accountability.
3. **Establish End-to-End Shipment Visibility:** Track every cargo movement from initial request through quotation, booking confirmation, pickup, transit, and final delivery.
4. **Create a Scalable Django Foundation:** Build cleanly on the initialized Django `core` project and `main` app so future enhancements (payments, GPS tracking, SMS/email APIs) can be plugged in without re-architecting.

### 1.2 Target Outcomes
- **Faster Quote Turnaround:** Transport Staff receive complete cargo specifications upfront (origin, destination, weight, dimensions, handling notes), reducing back-and-forth clarification.
- **Higher Booking Conversion:** Customers review clear quotations and confirm bookings in one click from their portal.
- **Reduced Support Inquiries:** Self-service live shipment status tracking gives customers immediate visibility into delivery progress.
- **Centralized Management Oversight:** Administrators gain a single source of truth across customers, staff activity, request pipelines, and active shipments.

### 1.3 Module Priority Order

| Priority | Module Group | Rationale |
| :---: | :--- | :--- |
| **P0 (Foundation)** | Authentication, Role Routing & Core Data Schema | Establishes user accounts, RBAC boundaries, and relational integrity for requests, quotes, bookings, and shipments. |
| **P1 (Core Revenue Flow)** | Customer Request Intake & Staff Quotation Engine | Enables the primary business loop: Customer submits request → Staff sends quote → Customer accepts booking. |
| **P2 (Operations & Tracking)** | Booking Dispatch & Live Shipment Status Tracking | Powers day-to-day Transport Staff execution and customer-facing delivery visibility. |
| **P3 (Governance & Polish)** | Administrator Dashboard, User Management & Notifications | Delivers operational oversight, staff/customer management, audit views, and client-confirmed notification triggers. |

---

## 2. Weekly Development Roadmap & Milestones

> **Current Gate:** We are in **Week 1 (Discovery – All Modules)**. No Django models, views, templates, URLs, or database migrations are written until Week 1 discovery deliverables and client inputs are reviewed and approved.

| Week | Phase / Milestone | Key Activities & Technical Deliverables | Exit Criteria / Artifact |
| :---: | :--- | :--- | :--- |
| **Week 1** *(Current)* | **Discovery & Architecture Planning** | • Finalize functional requirements & role workflows<br>• Validate application sitemap & module scope<br>• Confirm third-party APIs & client business rules | Signed-off Discovery Docs (`01`, `02`, `03`) & Client Input Checklist |
| **Week 2** | **Database Modeling, Auth & Base UI Shell** | • Register `main` app in `core/settings.py` & `core/urls.py`<br>• Design & migrate Django models (User Profiles/Roles, TransportRequest, Quotation, Booking, ShipmentStatusLog)<br>• Implement authentication (Login, Register, Logout, Password Reset) & RBAC decorators/mixins<br>• Set up base responsive templates & Century Cargo branding layout | Working role-based login & verified database migrations |
| **Week 3** | **Customer Module (Requests & Quotations)** | • Build Customer Dashboard (summary cards & recent activity)<br>• Implement Transport Request submission form & validation<br>• Build Customer Request & Quotation detail views<br>• Implement Quote Acceptance / Decline / Revision Request actions converting quotes to Confirmed Bookings | Customer can submit requests, view quotes, and confirm bookings end-to-end |
| **Week 4** | **Transport Staff Module (Quoting, Bookings & Tracking)** | • Build Staff Operations Queue (Pending, Quoted, Confirmed filters)<br>• Implement Quotation Creation & Pricing Entry interface<br>• Build Confirmed Booking management (pickup scheduling, vehicle/driver assignment)<br>• Implement Live Shipment Status Update workflow & immutable status history log | Staff can quote requests, manage bookings, and update live shipment statuses |
| **Week 5** | **Administrator Module & Notifications** | • Build Admin Operations Dashboard (KPIs, pipeline bottlenecks, active shipments)<br>• Implement Customer Record Management & Staff Account/Permission Management<br>• Implement Admin Request/Booking oversight & override controls<br>• Integrate in-app status alerts (and client-confirmed Email/SMS/PDF hooks) | Full 3-role workflow operational across Customer, Staff, and Admin |
| **Week 6** | **Testing, UAT & Production Deployment** | • Automated Django unit & integration tests (RBAC isolation, workflow state transitions)<br>• End-to-end QA bug fixing & UI/responsiveness polish<br>• Client User Acceptance Testing (UAT) on staging environment<br>• Production deployment hardening (`DEBUG=False`, HTTPS, backups, admin seed) & handover | Client UAT Sign-Off & Live Production Launch |

---

## 3. Client Review & Sign-Off Process

To keep delivery predictable and prevent scope drift, each weekly milestone follows a structured 3-step approval gate:

1. **Milestone Demo & Walkthrough (End of Week):**
   - The development team presents the week's completed deliverables (documentation in Week 1; live staging walkthroughs in Weeks 2–6).
2. **Client Review Window (2 Business Days):**
   - Century Cargo Movers stakeholders review the deliverables against the agreed acceptance criteria and log any consolidated feedback or adjustments.
3. **Formal Sign-Off & Next-Phase Unlock:**
   - Upon written approval (email or signed milestone table below), the milestone is locked and the next week's build begins.
   - *Change Control:* Requests introducing new modules or unconfirmed external APIs mid-sprint are logged as Change Requests (CRs) for scheduling in Week 6+ or Phase 2 so core launch dates remain protected.

### Milestone Sign-Off Tracker

| Milestone | Target Week | Deliverable Summary | Client Reviewer | Sign-Off Status | Date |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **M1: Discovery & Sitemap** | Week 1 | Requirements, Roadmap, Sitemap & Draft Routes | *TBD* | Pending Review | — |
| **M2: Data Model & Auth** | Week 2 | Schema, Migrations, Login & Role Routing | *TBD* | Not Started | — |
| **M3: Customer Portal** | Week 3 | Requests, Quote Viewing & Booking Confirmation | *TBD* | Not Started | — |
| **M4: Staff Operations** | Week 4 | Request Triage, Quoting, Dispatch & Status Updates | *TBD* | Not Started | — |
| **M5: Admin & Alerts** | Week 5 | Admin Dashboard, User Mgmt & Notifications | *TBD* | Not Started | — |
| **M6: UAT & Go-Live** | Week 6 | QA Sign-off, UAT Approval & Production Release | *TBD* | Not Started | — |

---

## 4. Information Required from Client

The items below are required from **Century Cargo Movers** to unblock Week 2 database modeling and Week 3–5 business logic implementation.

| # | Information Item | Why It Is Needed | Needed By | Client Owner | Status |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | **Quotation Pricing Rules & Currency** | Define whether quotes are manually entered by staff, calculated via rate tables (base rate + per-kg/per-km + surcharges), tax/GST rules, and currency symbol (e.g., INR, USD). | End of Week 1 | Operations / Finance | **Pending** |
| 2 | **Cargo Categories & Restrictions** | Standardized list of cargo types (e.g., General Goods, Fragile, Electronics, Perishable, Industrial Pallet, Hazardous) and any prohibited items or weight limits. | End of Week 1 | Operations Lead | **Pending** |
| 3 | **Vehicle / Fleet Types** | Standard vehicle classes used in dispatch/quoting (e.g., Mini Van, 14ft Box Truck, 20ft Container, Flatbed) and capacity tiers. | End of Week 1 | Fleet / Dispatch | **Pending** |
| 4 | **Company Branding & Assets** | Official Century Cargo Movers logo (SVG/PNG), brand color palette, company address/support phone/email for portal headers and quotes. | Start of Week 2 | Marketing / Admin | **Pending** |
| 5 | **Notification Preferences** | Which status events require Email/SMS/WhatsApp vs. in-app alerts only, plus preferred sender domain/gateway credentials (if enabled). | End of Week 1 | Product Owner | **Pending** |
| 6 | **Service Coverage & Zones** | Cities, states, or pin/zip code corridors served (local, regional, national) to structure pickup/delivery validation. | Start of Week 2 | Operations Lead | **Pending** |
| 7 | **Quote Validity & Cancellation Policy** | Default quotation expiry window (e.g., 48 hours / 7 days) and rules for editing or cancelling a confirmed booking. | Start of Week 2 | Operations / Legal | **Pending** |
| 8 | **Initial Staff & Admin Accounts** | Names, email addresses, and role assignments for initial Administrators and Transport Staff who will participate in testing and UAT. | Week 2 / Week 5 | IT / Admin | **Pending** |
