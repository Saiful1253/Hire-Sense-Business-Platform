# HireSense Business Platform — Backend

## Project Overview

HireSense Business Platform is a recruitment and hiring management system designed to help organizations manage recruiters, candidates, job postings, hiring pipelines, and recruitment activities.

The backend is built using FastAPI and MongoDB.

## Technology Stack

- Python
- FastAPI
- MongoDB Atlas
- Beanie ODM
- PyJWT
- Argon2 Password Hashing
- Pydantic
- Uvicorn

## Implemented Features

### 1. Backend Setup
- FastAPI application initialized.
- MongoDB Atlas connection configured.
- Beanie ODM initialized.
- Environment configuration implemented.
- Application startup and shutdown lifecycle configured.

### 2. User Management
- User database model created.
- User roles implemented.
- Organization association supported.
- User account activation and verification fields added.

### 3. Authentication
- Password hashing using Argon2.
- Password verification.
- Login API implemented.
- JWT access token generation.
- JWT expiration configured.
- JWT token verification implemented.
- Authenticated user retrieval implemented.

### 4. Role-Based Access Control
- Role-based authorization dependency implemented.
- Protected endpoints support role restrictions.
- Super Admin access control implemented for organization creation.

### 5. Super Admin
- Secure one-time bootstrap script implemented.
- Super Admin account creation.
- Password hashing during account creation.
- Duplicate Super Admin creation prevention.
- Super Admin login tested successfully.

### 6. Organization Management
- Organization model implemented.
- Organization creation schema implemented.
- Organization creation service implemented.
- Protected Organization API implemented.
- Organization slug duplication validation.
- Organization creation successfully tested.

### 7. User Profile API

**Endpoint:** `GET /api/auth/me`

- Requires Bearer Token.
- Validates JWT.
- Retrieves authenticated user from MongoDB.
- Returns user profile information.
- Successfully tested using Postman.

## API Endpoints

| Method | Endpoint | Description | Status |
|---|---|---|---|
| GET | `/` | Backend welcome message | Implemented |
| GET | `/health` | Health check | Implemented |
| POST | `/api/auth/login` | User login | Tested |
| GET | `/api/auth/me` | Authenticated user profile | Tested |
| POST | `/api/admin/organizations` | Create organization | Tested |

## Development Setup

### 1. Create Virtual Environment

```bash
python3 -m venv .venv
```

### 2. Activate Virtual Environment

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install fastapi "uvicorn[standard]" beanie pydantic-settings python-multipart email-validator motor "pwdlib[argon2]" "PyJWT[crypto]"
```

### 4. Configure Environment

Create a `.env` file and configure:

- MongoDB connection URI
- Database name
- JWT secret
- JWT algorithm
- Access token expiration

Never commit `.env` or expose secrets publicly.

### 5. Run Backend

```bash
uvicorn app.main:app --reload
```

### 6. API Documentation

Swagger UI:

http://127.0.0.1:8000/docs

## Super Admin Bootstrap

Run the one-time Super Admin creation script:

```bash
python -m scripts.create_super_admin
```

The script:
- Collects admin details.
- Validates password confirmation.
- Requires a minimum 12-character password.
- Hashes the password.
- Prevents duplicate Super Admin creation.

## Testing

The following have been successfully tested:

- MongoDB connection.
- Super Admin creation.
- Super Admin login.
- JWT token generation.
- Authenticated profile retrieval.
- Organization creation.
- Organization ownership association.

API testing performed using Postman.

## Planned Features

- Recruiter invitation system.
- Invitation acceptance and registration.
- Recruiter onboarding.
- Organization management improvements.
- Recruiter management.
- Job posting management.
- Candidate management.
- AI resume analysis.
- Hiring pipeline management.
- Interview scheduling.
- Recruitment analytics.
- Subscription and billing management.
- Audit logs.
- Two-factor authentication.
- Google and Microsoft authentication.

