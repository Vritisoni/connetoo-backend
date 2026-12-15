

# Connetoo Backend

Backend API for **Connetoo**, a home services marketplace that connects customers with service providers.

## 🚀 Tech Stack

- **Language:** Python 3.14
- **Framework:** Django 6.1.2
- **API Framework:** Django REST Framework
- **Database:** PostgreSQL
- **Authentication:** JWT (SimpleJWT)
- **OTP Integration:** Twilio
- **API Documentation:** drf-spectacular (Swagger / OpenAPI)
- **CORS:** django-cors-headers

## 📁 Project Structure

```text
connetoo-backend/
│
├── apps/
│   ├── accounts/
│   ├── availability/
│   ├── categories/
│   ├── discovery/
│   ├── kyc/
│   ├── locations/
│   └── seller_services/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── .env.example
└── README.md
```

## ✨ Modules

| Module | Description |
|---|---|
| Accounts | User authentication and account management |
| Categories | Home service categories |
| Seller Services | Services offered by providers |
| Availability | Provider availability management |
| Discovery | Service discovery and search |
| KYC | Provider verification |
| Locations | Location management |

## ⚙️ Requirements

Before running the project, install:

- Python 3.14
- PostgreSQL
- Git
- pip

## 💻 Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Vritisoni/connetoo-backend.git
cd connetoo-backend
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate virtual environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file in the project root directory.

Configure the required database, Django secret key, debug settings and Twilio credentials.

Refer to `.env.example` for the required variable names.

**Important:** Never commit your actual `.env` file or credentials to GitHub.

### 6. Configure PostgreSQL

- Install and start PostgreSQL.
- Create a database for Connetoo.
- Configure database credentials in your `.env` file.

### 7. Run database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create a superuser

```bash
python manage.py createsuperuser
```

### 9. Start the development server

```bash
python manage.py runserver
```

The backend will be available at:

http://127.0.0.1:8000/

## 📚 API Documentation

Swagger UI:

http://127.0.0.1:8000/api/docs/

OpenAPI Schema:

http://127.0.0.1:8000/api/schema/

Django Admin:

http://127.0.0.1:8000/admin/

## 🔗 API Base URL

```text
http://127.0.0.1:8000/api/v1/
```

### Available API Modules

| Module | Base Endpoint |
|---|---|
| Authentication | `/api/v1/auth/` |
| Categories | `/api/v1/categories/` |
| Seller Services | `/api/v1/services/` |
| KYC | `/api/v1/kyc/` |
| Availability | `/api/v1/availability/` |
| Locations | `/api/v1/locations/` |
| Search | `/api/v1/search/` |

For detailed API operations, request methods and parameters, refer to Swagger documentation.

## 🔐 Authentication

The project uses JWT-based authentication through Django REST Framework SimpleJWT.

OTP integration is implemented using Twilio.

## 🔒 Security

- Keep secret keys and credentials in environment variables.
- Never commit `.env` files.
- Do not expose database passwords or API credentials.
- Use appropriate production security settings before deployment.

## 👩‍💻 Development

Contributions and improvements are welcome.

---

**Connetoo Backend**  
Building a reliable home services marketplace.