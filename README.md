# Flask Task Manager with JWT Authentication

A simple Flask REST API that demonstrates authentication and CRUD operations with per-user task management.
___
### Features

* User registration and login with JWT tokens
* Passoword hashing for security
* CRUD operations for tasks, restricted to the logged-in user
* Session management - tokens can be invalidated on logout
* JSON files for storage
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
|-- data/                           #real data (ignored by git)
|-- data_sample/                    #sample data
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

# copy sample data
mkdir -p data
cp data_sample/* data/

# run server
python app.py
```

Server runs on `http://127.0.0.1:5000`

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


#### Tasks (require auth)

| Endpoint              | Method            | Description                       |
| --------------------- | ----------------- | --------------------------------- |
| `/tasks/`             | POST              | Create a new task                 |
| `/tasks`              | GET               | Get all tasks for logged-in user  |
| `/tasks/<id>`         | PUT               | Update a task by ID               |
| `/tasks/<id>`         | DELETE            | Delete a task by ID               |

___

### How it works

1. Copy sample data to `data/` -> app has demo user/tasks
1. Register -> user saved in `users.json`
2. Login-> JWT issued and stored in `sessions.json`
3. Use JWT in header for task CRUD -> only tasks of logged-in user accessible
4. Logout -> removes token, blocking further access

**Task IDs** increment per user; new tasks get the next avialble ID.

---

### Testing

Use **Postman** or **cURL**:

1. Register
   ```
   POST /auth/register
   {
        "username": "John",
        "password": "Jhn@6032"
   }
   ```
2. Login
   ```
   POST /auth/login
   {
        "username": "John",
        "password": "Jhn@6032"
   }
   ```
   Response:
    ```
    {
        "token": "<JWT_TOKEN>"
    }
    ```
3. Create task
   ```
   POST /tasks/
   Headers: Authorization: Bearer <JWT_TOKEN>
   {
        "title": "Plan for a trip"
   }
   ```
4. Get task
   ```
   GET /tasks/
   Headers: Authorization: Bearer <JWT_TOKEN>
   ```
5. Update task
   ```
   PUT /tasks/<ID>
   Headers: Authorization: Bearer <JWT_TOKEN>
   {
        "title": "Plan for a trip with friends"
   }
   ```
6. Delete task
   ```
   DELETE /tasks/<ID>
   Headers: Authorization: Bearer <JWT_TOKEN>
   ```
7. Logout
   ```
   POST /auth/login
   Headers: Authorization: Bearer <JWT_TOKEN>
   ```

___

### Dependencies

* Flask
* PyJWT
* bcrypy
* python-dotenv
___
