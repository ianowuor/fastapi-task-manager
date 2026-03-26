# FastAPI Task Manager API

A simple task management REST API built with FastAPI, PostgreSQL, and Docker.  
The API allows users to register, authenticate, and manage their personal tasks.

This project demonstrates how to build a modern backend service using FastAPI with proper database modeling, authentication, and containerization.

---

## Overview

The Task Manager API allows authenticated users to:

- Register an account
- Log in and obtain authentication tokens
- Create tasks
- View their tasks
- Update tasks
- Mark tasks as completed
- Delete tasks

Each task belongs to a specific user, ensuring that users only interact with their own data.

---

## Features

### User Authentication
- User registration
- Password hashing
- JWT authentication
- Secure login endpoint

### Task Management
- Create tasks
- Retrieve tasks
- Update tasks
- Mark tasks as completed
- Delete tasks

### Database
- PostgreSQL database
- SQLAlchemy ORM
- Relational mapping between users and tasks

### Containerization
- Dockerized API service
- Dockerized PostgreSQL database
- Docker Compose for orchestration

---

## Technologies Used

Backend
- FastAPI
- Python 3.11
- SQLAlchemy
- Pydantic

Database
- PostgreSQL
- Psycopg2

Authentication
- JWT Tokens
- Passlib for password hashing

DevOps
- Docker
- Docker Compose

---

---

## API Endpoints

### Authentication

**Register User**

```
POST /auth/register
```

**Login**

```
POST /auth/login
```

Returns a JWT access token.

---

### Tasks

All task endpoints require authentication.

**Create Task**

```
POST /tasks
```

**Get All Tasks**

```
GET /tasks
```

**Get Single Task**

```
GET /tasks/{id}
```

**Update Task**

```
PUT /tasks/{id}
```

**Delete Task**

```
DELETE /tasks/{id}
```

---

## Running the Project

### Requirements

- Docker
- Docker Compose

---

### Start the Application

```bash
docker compose up --build
```

The API will be available at:

```
http://localhost:8000
```

---

### API Documentation

FastAPI automatically generates documentation:

Swagger UI

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

## Environment Variables

The application reads the following variables:

```
POSTGRES_USER
POSTGRES_PASSWORD
POSTGRES_DB
POSTGRES_HOST
POSTGRES_PORT
```

Defaults are provided for development.

---

## Example Task Object

```json
{
  "id": 1,
  "title": "Finish API project",
  "description": "Implement authentication",
  "completed": false,
  "owner_id": 1
}
```

---

## Development Notes

- SQLAlchemy manages database interactions.
- Pydantic handles request validation and response serialization.
- Docker Compose orchestrates both the API and PostgreSQL containers.
- Each task is associated with a user through a foreign key relationship.

---

## Future Improvements

Possible enhancements include:

- Pagination for task lists
- Task filtering
- Task due dates
- Role-based access control
- Unit and integration testing
- CI/CD pipeline

---

## License

This project is open source and available for learning and experimentation.
```

---