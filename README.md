# EV_Charge# ⚡ EV Charge Connect

A web-based Electric Vehicle (EV) charging station discovery, slot booking, and management platform built with **Django**. EV Charge Connect bridges the gap between EV owners looking for reliable charging points and station operators managing charger availability.

---

## 🚀 Key Features

* **User & Operator Roles:** Separate authentication flows and dashboards for EV drivers and charging station owners.
* **Station Discovery & Filtering:** Search nearby charging stations by city/pincode, charger type (Type 2, CCS2, CHAdeMO), and real-time availability.
* **Slot Booking System:** Reserve charging time slots in advance to eliminate waiting times at stations.
* **Booking History & Management:** View active reservations, cancel upcoming bookings, and track past charging sessions.
* **Station Management (Admin/Operator):** Add new charging stations, update connector counts, set per-unit (kWh) pricing, and toggle station status.
* **Built-in Security:** Protected against SQL Injection, Cross-Site Scripting (XSS), and Cross-Site Request Forgery (CSRF) using Django's native security middleware and ORM.

---

## 🛠️ Tech Stack

* **Backend:** Python 3.x, Django
* **Frontend:** HTML5, CSS3, Bootstrap / Tailwind CSS, JavaScript
* **Database:** SQLite (Development) / MySQL or PostgreSQL (Production)
* **Tools:** Git, GitHub

---

## 📁 Project Structure

```text
ev-charge-connect/
├── ev_charge_connect/      # Main Django project configuration (settings, urls, wsgi)
├── accounts/               # User registration, login, profile & role management
├── stations/               # Charging station listings, search & operator controls
├── bookings/               # Slot reservation, scheduling & booking history
├── templates/              # HTML templates
├── static/                 # CSS, JavaScript, and image assets
├── .env.example            # Sample environment variables
├── manage.py               # Django CLI utility
└── requirements.txt        # Project dependencies
