# ELAN Beauty Studio – Appointment Booking System

A web-based Beauty Parlour Appointment Booking System developed using **Python and Django**. This application allows customers to explore beauty services and book appointments online through a simple and user-friendly interface.

## ✨ Features

- **Professional Homepage:** Attractive and responsive beauty studio website.
- **Service Listings:** Displays available beauty and wellness services.
- **Online Appointment Booking:** Customers can book appointments by providing their details.
- **Duplicate Slot Prevention:** Prevents multiple active bookings for the same date and time.
- **Booking Confirmation:** Displays appointment details after successful booking.
- **Admin Dashboard:** Manage customer appointments through Django Admin.
- **Appointment Status Management:** Update bookings as Pending, Confirmed, Completed, or Cancelled.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Bootstrap | UI styling (if included in the project) |

## 📁 Project Structure

```text
Beauty_Parlour/
│
├── beauty_parlour/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── bookings/
│   ├── migrations/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── whatsapp.py
│
├── templates/
│   ├── base.html
│   ├── home.html
│   ├── booking.html
│   └── confirmation.html
│
├── static/
│   └── css/
│       └── style.css
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/RehankhanS5/Beauty-Parlour-Appointment-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Beauty-Parlour-Appointment-System
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create an Admin Account

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser:

- Website: http://127.0.0.1:8000/
- Admin Dashboard: http://127.0.0.1:8000/admin/

## 📅 Appointment Booking Workflow

1. Customer visits the Beauty Studio website.
2. Customer explores the available beauty services.
3. Customer selects a service, date, and time.
4. Customer enters their contact information.
5. The system validates the appointment details.
6. Duplicate active appointment slots are rejected.
7. A successful booking is saved in the database.
8. The customer receives a booking confirmation.
9. The owner can manage appointments through the admin dashboard.

## 🔐 Security

- Sensitive API credentials should be stored in environment variables.
- `.env` and the virtual environment should not be uploaded to GitHub.
- Django's secret key should not be exposed publicly.
- Use a production-ready configuration before deployment.

## 🚀 Future Enhancements

- Online payment integration.
- Customer registration and login.
- Appointment cancellation and rescheduling.
- Email and WhatsApp notifications.
- Customer booking history.
- Advanced admin dashboard and analytics.

## 👨‍💻 Author

**Pathan Rihan Khan**

B.Tech – Artificial Intelligence and Machine Learning

GitHub: [@RehankhanS5](https://github.com/RehankhanS5)

---

*Developed as a Django mini project to simplify beauty parlour appointment management and online booking.*
