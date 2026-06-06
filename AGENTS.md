# 🚰 Water Leakage Reporting Portal - Agents Documentation

---

# 👤 USER AGENT

The User Agent represents citizens who report water leakage problems in their area.

## Responsibilities:
- Report water leakage issues
- Provide location details
- Write description of the problem
- Upload images (optional)
- Track complaint status

## Workflow:
User → fills complaint form → submits → data stored in database → admin reviews it

---

# 🛠 ADMIN AGENT

The Admin Agent represents municipal staff or system administrators.

## Responsibilities:
- Login to admin dashboard
- View all complaints submitted by users
- Update complaint status (Pending / In Progress / Resolved)
- Monitor unresolved issues
- Manage complaint records

## Workflow:
Admin → login → view complaints → update status → system updates database

---

# ⚙ SYSTEM AGENT

The System Agent represents the backend system built using Flask.

## Responsibilities:
- Handle user and admin requests
- Store data in database using SQLAlchemy
- Manage routing between pages
- Maintain session (login/logout)
- Ensure data consistency and communication between user and admin

## Components:
- Flask Application (app.py)
- Routes (admin_routes.py, user_routes.py)
- Database (Report Model)
- Templates (HTML files)

## Workflow:
User/Admin → Flask Routes → Database → Response → UI Update

---

# 🔄 SYSTEM WORKFLOW (END-TO-END)

1. User submits complaint
2. Flask receives request
3. Data stored in database
4. Admin logs into dashboard
5. Admin views complaints
6. Admin updates status
7. User sees updated status

---

# ⭐ NOTE

This system follows a simple 3-layer architecture:
- Frontend (HTML pages)
- Backend (Flask routes)
- Database (SQLAlchemy)