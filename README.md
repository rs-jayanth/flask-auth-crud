# Flask Task Manager with JWT Authentication

A Flask REST API demonstrating JWT-based authentication, user-specific task management, and CRUD operations.
___
### Features
* 🔐 JWT-based Authentication (Register, Login, Logout)
* 👤 User-specific task isolation
* 📝 Task CRUD operations
* ⚠️ Error handling (invalid and expired tokens, duplicate users)
* 💾 JSON-based file storage

___
### Project Structure

```
flask-auth-crud/
|-- app.py
|-- routes/
|   |-- auth.py
|   |-- tasks.py
|-- utils/
|   |-- auth_middleware.py
|   |-- storage.py
|-- data/                           # Real data (ignored by git)
|-- data_sample/                    # Sample data
|   |-- sessions.json
|   |-- tasks.json
|   |-- users.json
|-- requirements.txt
|-- README.md
```
___
### Setup

```
# create environment
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

# install dependencies
pip install -r requirements.txt

# Initialize sample data
mkdir -p data
cp data_sample/* data/

# run server
python3 app.py
```

Server runs on `http://127.0.0.1:8000`

---
### API Endpoints

#### Auth

| Endpoint                      | Method            | Description              |
| ----------------------------- | ----------------- | ------------------------ |
| `/auth/register`              | POST              | Creates new user         |
| `/auth/login`                 | POST              | Login & get JWT token    |
| `/auth/logout`                | POST              | Logout, invalidate token |

**Auth header for protected routes:**
`Authorization: Bearer <JWT_TOKEN>`


#### Tasks (Protected)

| Endpoint              | Method            | Description                       |
| --------------------- | ----------------- | --------------------------------- |
| `/tasks/`             | POST              | Create task                 |
| `/tasks`              | GET               | Get all user tasks  |
| `/tasks/<id>`         | PUT               | Update task               |
| `/tasks/<id>`         | DELETE            | Delete task               |

___

### How it works

1. Register -> Users saved in `users.json`
2. Login -> JWT issued and stored in `sessions.json`
3. Authenticated requests → Users can only access their own tasks
4. Logout -> JWT invalidated

**Note:**
* Task IDs are **user-specific**
* Each user starts task IDs from `1`

---
### API Demo
#### ✅ Full Flow (cURL)

![cURL full flow](screenshots/cURL_API.png)

#### ⚠️ Error Handling

![cURL error handling](screenshots/cURL_error.png)

Examples:
* Invalid token
* Expired token
* Duplicate user

#### 🧰 Postman Example

![Postman example](screenshots/create_task.png)

cURL demonstrates low-level API interaction, while Postman provides a visual testing interface
___
### 🧪 Manual Testing (cURL)

Example:

```
curl -X POST http://localhost:8000/auth/login -H "Content-Type: application/json" -d '{"username": "John", "password": "Jhn@6032"}'
```
___

### Dependencies

* Flask
* PyJWT
* bcrypt
* python-dotenv
___
