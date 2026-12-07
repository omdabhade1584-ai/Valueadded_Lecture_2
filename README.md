# Full-Stack Backend Development with Python and FastAPI

## Learning Journey: From Your First API to a Complete Authentication Module

### What will you learn?

By completing these notes and practical tasks, you will be able to:

1. Understand how frontend, backend, APIs and databases communicate.
2. Create REST APIs using Python and FastAPI.
3. Connect an HTML, CSS and JavaScript frontend to a backend.
4. Connect Python applications to MySQL.
5. Implement CRUD operations using FastAPI and MySQL.
6. Secure user passwords using Bcrypt.
7. Generate and verify JWT tokens.
8. Build a complete authentication module with registration, login and protected APIs.

---

# Stage 1: Understanding Frontend, Backend and APIs

## 1.1 What is Frontend?

Frontend is the part of an application that users see and interact with.

Examples:
- Login page
- Registration form
- Calculator interface
- Student dashboard

**Technologies:** HTML, CSS, JavaScript, React, etc.

## 1.2 What is Backend?

Backend handles the application's business logic, data processing and communication with databases.

Examples:
- Calculating the total price of an order
- Checking login credentials
- Saving student information
- Retrieving examination results

**Technologies:** Python, FastAPI, Node.js, Java, etc.

## 1.3 What is an API?

API stands for Application Programming Interface.

An API allows two software applications to communicate with each other.

**Real-world analogy: Restaurant**

Imagine visiting a restaurant:

1. You are the customer.
2. You see the menu and place an order.
3. The waiter takes your order to the kitchen.
4. The kitchen prepares the food.
5. The waiter delivers the food to you.

In an application:

| Restaurant | Application |
|---|---|
| Customer | Frontend |
| Waiter | API |
| Kitchen | Backend |
| Ingredients and storage | Database |
| Prepared food | API response |

The frontend sends a request to the backend through an API. The backend processes it and sends a response.

## 1.4 How does communication happen?

```text
User
  |
  v
Frontend (HTML, CSS, JavaScript)
  |
  | HTTP Request
  v
Backend API (FastAPI)
  |
  | Process Business Logic
  v
Database (MySQL)
  |
  | Return Data
  v
Backend API
  |
  | HTTP Response (JSON)
  v
Frontend
  |
  v
Display Result to User
```

## 1.5 What is JSON?

JSON stands for JavaScript Object Notation.

It is a common format used to exchange data between applications.

Example:

```json
{
    "name": "Rahul",
    "age": 22,
    "course": "MCA"
}
```

The backend can receive JSON data and also return JSON data.

---

# Stage 2: Building Your First Backend API

We will use **Python + FastAPI** to create our backend.

## 2.1 Setting up the project

Create a folder:

```text
calculator-project/
```

Open the terminal inside this folder.

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install the required libraries:

```bash
pip install fastapi uvicorn
```

## 2.2 Create your first FastAPI application

Create a file named `main.py`.

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "Welcome to my first API"
    }
```

Run the application:

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

You should receive a JSON response.

## 2.3 Understanding the code

| Code | Meaning |
|---|---|
| `FastAPI()` | Creates the application |
| `@app.get("/")` | Defines a GET API endpoint |
| `def home()` | Function executed when the endpoint is called |
| `return` | Sends a response to the client |
| `uvicorn` | Runs the FastAPI application |

## 2.4 What is an endpoint?

An endpoint is a specific URL through which an API can be accessed.

Examples:

```text
GET /students
GET /students/10
POST /students
POST /login
```

Each endpoint performs a particular operation.

## 2.5 Test your API

FastAPI automatically provides interactive API documentation.

Open:

```text
http://127.0.0.1:8000/docs
```

You can test your APIs directly from this page.

**Practical Task 1**

Create the following endpoints:

1. `GET /` – Return a welcome message.
2. `GET /about` – Return your name, course and college.
3. `GET /health` – Return the application's health status.

Test all three endpoints using the browser and FastAPI documentation.

---

# Stage 3: Understanding HTTP Requests and Responses

Frontend and backend communicate using HTTP.

## 3.1 HTTP Methods

HTTP methods describe what operation the client wants to perform.

| Method | Purpose | Real-world example |
|---|---|---|
| GET | Retrieve data | View student details |
| POST | Create data or trigger an operation | Register a student |
| PUT | Replace existing data | Replace complete student details |
| PATCH | Update selected fields | Change only student's email |
| DELETE | Delete data | Remove a student |

Remember:

- GET = Read
- POST = Create
- PUT/PATCH = Update
- DELETE = Delete

## 3.2 Request and Response

An HTTP request generally contains:

- URL
- HTTP method
- Headers
- Optional request body

An HTTP response generally contains:

- Status code
- Headers
- Response body

Example request body:

```json
{
    "num1": 10,
    "num2": 5
}
```

Example response:

```json
{
    "result": 15
}
```

## 3.3 Important HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | Request successful |
| 201 | Resource created successfully |
| 204 | Request successful, no response body |
| 400 | Bad request |
| 401 | Authentication required or invalid |
| 403 | Access forbidden |
| 404 | Resource not found |
| 409 | Conflict |
| 422 | Input validation failed |
| 500 | Internal server error |

**Practical Task 2**

Create a GET API that accepts a student ID and returns student information.

Try:
- A valid student ID.
- An invalid student ID.
- An ID that does not exist.

Observe the response and status code.

---

# Stage 4: Connecting Frontend with Backend

Now we will build a simple calculator application.

### Objective

Create a calculator website using:

- HTML – Structure
- CSS – Styling
- JavaScript – Frontend interaction
- FastAPI – Backend calculations

**Important:** JavaScript must not perform the mathematical calculation. It should send the numbers to the backend. Python will perform the calculation and return the result.

## 4.1 Application flow

```text
User enters two numbers
          |
          v
Clicks an operation button
          |
          v
JavaScript sends API request
          |
          v
FastAPI receives the numbers
          |
          v
Python performs calculation
          |
          v
FastAPI returns JSON response
          |
          v
JavaScript displays the result
```

## 4.2 Create the project structure

```text
calculator-project/
│
├── backend/
│   └── main.py
│
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
```

## 4.3 Create the backend APIs

We need four separate endpoints:

| Endpoint | Method | Operation |
|---|---|---|
| `/add` | POST | Addition |
| `/subtract` | POST | Subtraction |
| `/multiply` | POST | Multiplication |
| `/divide` | POST | Division |

Example request:

```json
{
    "num1": 20,
    "num2": 5
}
```

Example response:

```json
{
    "result": 25
}
```

Create the backend in `main.py`:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class CalculatorInput(BaseModel):
    num1: float
    num2: float

@app.post("/add")
def add(data: CalculatorInput):
    return {"result": data.num1 + data.num2}

@app.post("/subtract")
def subtract(data: CalculatorInput):
    return {"result": data.num1 - data.num2}

@app.post("/multiply")
def multiply(data: CalculatorInput):
    return {"result": data.num1 * data.num2}

@app.post("/divide")
def divide(data: CalculatorInput):
    if data.num2 == 0:
        return {"error": "Cannot divide by zero"}

    return {"result": data.num1 / data.num2}
```

For a production application, restrict `allow_origins` to the actual frontend origin rather than allowing every origin.

## 4.4 Understanding Pydantic

We created a model:

```python
class CalculatorInput(BaseModel):
    num1: float
    num2: float
```

This tells FastAPI what data it expects.

If the frontend sends:

```json
{
    "num1": 10,
    "num2": 5
}
```

FastAPI validates the input and provides the values to our function.

If required values are missing or have invalid types, FastAPI returns a validation error.

## 4.5 What is CORS?

CORS stands for Cross-Origin Resource Sharing.

Browsers restrict certain requests between different origins for security reasons.

For example:

```text
Frontend: http://127.0.0.1:5500
Backend:  http://127.0.0.1:8000
```

These are different origins.

CORS configuration allows the browser to communicate with the backend when the server permits that origin.

## 4.6 Calling an API using JavaScript

JavaScript provides `fetch()` to send HTTP requests.

Example:

```javascript
async function addNumbers() {
    const num1 = Number(document.getElementById("num1").value);
    const num2 = Number(document.getElementById("num2").value);

    const response = await fetch("http://127.0.0.1:8000/add", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            num1: num1,
            num2: num2
        })
    });

    const data = await response.json();

    document.getElementById("result").innerText =
        data.result ?? data.error;
}
```

### Understanding fetch()

| Part | Purpose |
|---|---|
| `fetch()` | Sends an HTTP request |
| `method` | Specifies the HTTP method |
| `headers` | Provides request metadata |
| `JSON.stringify()` | Converts JavaScript data into JSON text |
| `await` | Waits for an asynchronous operation |
| `response.json()` | Reads the JSON response |
| `data.result` | Accesses the returned result |

### What are async and await?

An API request takes time. JavaScript should not freeze while waiting for the server.

`async` allows a function to use `await`.

`await` pauses that function until the operation completes, without blocking the entire browser.

## 4.7 Frontend implementation

Your HTML should contain:

- First number input
- Second number input
- Four operation buttons
- A result section

Each button should call the corresponding API using JavaScript.

**Practical Task 3: Build the Calculator**

Complete the calculator application.

Requirements:

1. Accept two numbers.
2. Provide four operation buttons.
3. Each button must call its respective backend endpoint.
4. Display the result returned by Python.
5. Do not perform calculations in JavaScript.
6. Handle empty or invalid inputs.
7. Handle division by zero.
8. Display appropriate error messages.
9. Show a loading state while waiting for the API response.

**Testing Challenge**

Try the following:

| Input 1 | Input 2 | Operation | Expected Result |
|---|---|---|---|
| 10 | 5 | Addition | 15 |
| 10 | 5 | Subtraction | 5 |
| 10 | 5 | Multiplication | 50 |
| 10 | 5 | Division | 2 |
| 10 | 0 | Division | Error |
| Empty | 5 | Addition | Validation error |

---

# Stage 5: Connecting Python with MySQL

Until now, our backend has processed data but has not permanently stored it.

Imagine a college application.

When a student registers, their details must remain available even after the application is restarted.

This is where a database is required.

## 5.1 Understanding the connection

```text
Frontend
   |
   v
FastAPI Backend
   |
   v
Python MySQL Connector
   |
   v
MySQL Database
```

Python communicates with MySQL using a database connector.

## 5.2 Install MySQL Connector

```bash
pip install mysql-connector-python
```

## 5.3 Create a database

Open MySQL and execute:

```sql
CREATE DATABASE college_db;

USE college_db;
```

Create a student table:

```sql
CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    course VARCHAR(50)
);
```

## 5.4 Connect Python to MySQL

```python
import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="college_db"
)

print("Database connected successfully")
```

Do not hardcode real database passwords in source code. Use environment variables or a configuration file excluded from Git.

## 5.5 Execute SQL using Python

Example: Insert a student.

```python
cursor = connection.cursor()

query = """
INSERT INTO students (name, email, course)
VALUES (%s, %s, %s)
"""

values = ("Rahul", "rahul@gmail.com", "MCA")

cursor.execute(query, values)

connection.commit()

print("Student inserted successfully")
```

### Understanding the operations

| Operation | Purpose |
|---|---|
| `cursor()` | Creates an object to execute SQL |
| `execute()` | Executes the SQL query |
| `commit()` | Saves database changes |
| `fetchone()` | Retrieves one row |
| `fetchall()` | Retrieves all returned rows |
| `close()` | Closes the resource |

Always use parameterized queries instead of building SQL using string concatenation. This helps prevent SQL injection.

**Practical Task 4**

1. Create a database named `college_db`.
2. Create a `students` table.
3. Connect Python to MySQL.
4. Insert three students using Python.
5. Retrieve all students.
6. Display the retrieved records.

---

# Stage 6: Building CRUD APIs with FastAPI and MySQL

CRUD represents the four basic operations performed on data.

| Operation | Meaning | HTTP Method |
|---|---|---|
| Create | Add new data | POST |
| Read | Retrieve data | GET |
| Update | Modify existing data | PUT/PATCH |
| Delete | Remove data | DELETE |

### Real-world example: Student Management System

Imagine a college application where an administrator can:

- Add a new student.
- View all students.
- View one student's details.
- Update student information.
- Delete a student.

We will implement these operations using FastAPI and MySQL.

## 6.1 API design

Before writing code, decide which endpoints are required.

| API Endpoint | Method | Purpose |
|---|---|---|
| `/students` | POST | Create a student |
| `/students` | GET | Get all students |
| `/students/{id}` | GET | Get one student |
| `/students/{id}` | PUT | Update a student |
| `/students/{id}` | DELETE | Delete a student |

This process is called API design.

## 6.2 Request models

Use Pydantic to validate incoming student data.

```python
from pydantic import BaseModel, EmailStr

class StudentCreate(BaseModel):
    name: str
    email: EmailStr
    course: str
```

Install the email validation dependency:

```bash
pip install email-validator
```

## 6.3 Create a student API

```python
@app.post("/students", status_code=201)
def create_student(student: StudentCreate):

    cursor = connection.cursor()

    query = """
    INSERT INTO students (name, email, course)
    VALUES (%s, %s, %s)
    """

    values = (student.name, student.email, student.course)

    cursor.execute(query, values)
    connection.commit()

    student_id = cursor.lastrowid
    cursor.close()

    return {
        "message": "Student created successfully",
        "id": student_id
    }
```

The backend receives the data, executes an INSERT query and returns the newly created student's ID.

## 6.4 Read all students

```python
@app.get("/students")
def get_students():

    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    cursor.close()

    return students
```

`dictionary=True` returns records as dictionaries instead of tuples.

## 6.5 Read one student

```python
@app.get("/students/{student_id}")
def get_student(student_id: int):

    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM students WHERE id = %s",
        (student_id,)
    )

    student = cursor.fetchone()
    cursor.close()

    if student is None:
        return {"error": "Student not found"}

    return student
```

## 6.6 Update a student

```python
@app.put("/students/{student_id}")
def update_student(student_id: int, student: StudentCreate):

    cursor = connection.cursor()

    query = """
    UPDATE students
    SET name = %s, email = %s, course = %s
    WHERE id = %s
    """

    values = (
        student.name,
        student.email,
        student.course,
        student_id
    )

    cursor.execute(query, values)
    connection.commit()

    updated_rows = cursor.rowcount
    cursor.close()

    if updated_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student updated successfully"}
```

## 6.7 Delete a student

```python
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = %s",
        (student_id,)
    )

    connection.commit()

    deleted_rows = cursor.rowcount
    cursor.close()

    if deleted_rows == 0:
        return {"error": "Student not found"}

    return {"message": "Student deleted successfully"}
```

**Important implementation note:** These snippets demonstrate the CRUD logic. For a complete application, use proper database connection management, exception handling, transactions, and FastAPI's dependency system instead of sharing one global connection across requests. Return proper HTTP exceptions and status codes for missing records and database conflicts.

## 6.8 Test your CRUD APIs

Use FastAPI `/docs` or Postman.

Test in this order:

1. Create a student.
2. Retrieve all students.
3. Retrieve one student using their ID.
4. Update the student's details.
5. Retrieve the student again to verify the update.
6. Delete the student.
7. Try retrieving the deleted student.

**Practical Task 5: Student Management API**

Build the complete Student Management API independently.

Additional requirements:

- Validate email addresses.
- Do not allow duplicate email addresses.
- Return 404 when a student does not exist.
- Return appropriate status codes.
- Handle database errors.
- Test all APIs using Postman.

**Extension Task:** Build a simple HTML page that displays students in a table and provides Add, Edit and Delete buttons. Connect these operations to your APIs using JavaScript.

---

# Stage 7: Password Hashing with Bcrypt

Now we will start building authentication.

First, understand an important problem.

Imagine a college application storing student login passwords directly in the database.

If someone gets access to the database, they can read every student's password.

This is a serious security risk.

## 7.1 What is password hashing?

Hashing converts a password into a one-way representation.

Example:

```text
Original Password:
rahul123

Hashed Password:
$2b$12$....
```

A hash is not meant to be converted back into the original password.

## 7.2 Why Bcrypt?

Bcrypt is a password-hashing algorithm designed for securely storing passwords.

It also uses a salt, which helps ensure that identical passwords do not produce identical stored hashes.

Install Bcrypt:

```bash
pip install bcrypt
```

## 7.3 Hash a password

```python
import bcrypt

password = "rahul123"

hashed_password = bcrypt.hashpw(
    password.encode("utf-8"),
    bcrypt.gensalt()
)

print(hashed_password)
```

## 7.4 Verify a password

During login, we compare the entered password with the stored hash.

```python
entered_password = "rahul123"

is_valid = bcrypt.checkpw(
    entered_password.encode("utf-8"),
    hashed_password
)

print(is_valid)
```

Output:

```text
True
```

If the password is incorrect, the output will be:

```text
False
```

Notice that we do not decrypt the stored password. We verify it using Bcrypt.

## 7.5 Database design for users

Create a users table:

```sql
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);
```

Never store the original password.

**Practical Task 6**

Create two Python functions:

1. `hash_password(password)` – Returns a password hash.
2. `verify_password(password, hashed_password)` – Returns True or False.

Test with:

- Correct password.
- Incorrect password.
- Two identical passwords hashed separately.

Observe whether the hashes are identical.

---

# Stage 8: Understanding JWT Authentication

Password hashing protects stored passwords, but how does an application remember that a user has successfully logged in?

We need an authentication mechanism.

## 8.1 Real-world analogy: Event entry pass

Imagine attending a college event.

1. You register at the entrance.
2. Your details are verified.
3. You receive an entry pass.
4. Whenever you enter a restricted area, you show your pass.
5. Security verifies the pass before allowing entry.

JWT works in a similar way.

After successful login, the backend generates a token. The frontend sends this token when accessing protected APIs.

## 8.2 What is JWT?

JWT stands for JSON Web Token.

It is a compact token used to transfer information between parties.

A JWT has three parts:

```text
HEADER.PAYLOAD.SIGNATURE
```

| Part | Purpose |
|---|---|
| Header | Contains token type and signing algorithm |
| Payload | Contains claims such as user ID and expiry |
| Signature | Helps verify that the token has not been modified |

Important: JWT payloads are encoded, not encrypted by default. Do not store passwords or sensitive personal information inside them.

## 8.3 JWT authentication flow

```text
User enters email and password
             |
             v
       Login API
             |
             v
    Verify user credentials
             |
             v
      Password correct?
          /       \
        No         Yes
        |           |
        v           v
   Error       Generate JWT
                    |
                    v
             Return token
                    |
                    v
             Frontend stores token
                    |
                    v
       User requests protected API
                    |
                    v
          Sends JWT in header
                    |
                    v
          Backend verifies JWT
                    |
               Valid?
              /     \
            No       Yes
            |         |
            v         v
          401       Allow access
```

## 8.4 Authorization header

When calling a protected API, the frontend sends:

```http
Authorization: Bearer YOUR_JWT_TOKEN
```

`Bearer` indicates that the request contains a bearer token.

## 8.5 Install JWT library

We will use Python's `python-jose` package.

```bash
pip install "python-jose[cryptography]"
```

## 8.6 Generate a JWT token

```python
from jose import jwt
from datetime import datetime, timedelta, timezone

SECRET_KEY = "replace-with-a-secure-secret"
ALGORITHM = "HS256"

def create_access_token(user_id):

    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=30)
    }

    token = jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token
```

The token contains:

- `sub` – Subject, identifying the user.
- `exp` – Expiration time.

The secret key must be stored securely in an environment variable. Never commit it to Git.

## 8.7 Verify a JWT token

```python
from jose import JWTError, jwt

def verify_token(token):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("sub")

        if user_id is None:
            return None

        return user_id

    except JWTError:
        return None
```

If the token is invalid, modified or expired, verification fails.

**Practical Task 7**

1. Create a function to generate JWT tokens.
2. Include a user ID in the token.
3. Set an expiry time of 30 minutes.
4. Create a verification function.
5. Test a valid token.
6. Test an expired token.
7. Modify a token and test it again.

---

# Stage 9: Building a Complete Authentication Module

Now combine everything you have learned.

We will create an authentication module that supports:

1. User registration.
2. User login.
3. Password hashing.
4. JWT generation.
5. Token verification.
6. Protected APIs.

## 9.1 Authentication API design

| Endpoint | Method | Purpose | Access |
|---|---|---|---|
| `/auth/register` | POST | Register a new user | Public |
| `/auth/login` | POST | Verify credentials and generate token | Public |
| `/auth/me` | GET | Return logged-in user details | Protected |

## 9.2 Registration flow

```text
User enters registration details
             |
             v
       Register API
             |
             v
      Validate input
             |
             v
      Check email exists
             |
       /           \
     Yes            No
      |              |
      v              v
 Return error   Hash password
                     |
                     v
              Save user in MySQL
                     |
                     v
              Registration success
```

Registration request:

```json
{
    "name": "Rahul",
    "email": "rahul@gmail.com",
    "password": "rahul123"
}
```

Expected response:

```json
{
    "message": "User registered successfully"
}
```

The database should contain the password hash, never the original password.

## 9.3 Login flow

```text
User enters email and password
             |
             v
          Login API
             |
             v
       Find user in MySQL
             |
             v
       Verify password hash
             |
        /         \
      No           Yes
      |             |
      v             v
 Return error   Generate JWT
                    |
                    v
               Return token
```

Login request:

```json
{
    "email": "rahul@gmail.com",
    "password": "rahul123"
}
```

Expected response:

```json
{
    "access_token": "your_jwt_token",
    "token_type": "bearer"
}
```

## 9.4 Protected API

A protected API is an endpoint that can only be accessed by an authenticated user.

Example:

```text
GET /auth/me
```

Request header:

```http
Authorization: Bearer YOUR_JWT_TOKEN
```

If the token is valid, the backend returns the logged-in user's details.

If the token is missing, invalid or expired, the backend should return HTTP 401.

## 9.5 Understanding FastAPI dependencies

FastAPI provides a feature called dependency injection.

It allows us to reuse common logic across multiple APIs.

For authentication, we can create a dependency that:

1. Extracts the JWT from the request.
2. Verifies the token.
3. Identifies the user.
4. Rejects unauthenticated requests.

Example:

```python
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)

def get_current_user(token: str = Depends(oauth2_scheme)):

    user_id = verify_token(token)

    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"
        )

    return user_id
```

Now use the dependency in a protected endpoint:

```python
@app.get("/auth/me")
def get_profile(user_id: str = Depends(get_current_user)):

    return {
        "message": "Authenticated successfully",
        "user_id": user_id
    }
```

This is a basic illustration of the dependency flow. In a complete application, also retrieve the user from the database and handle deleted or disabled accounts.

**Practical Task 8: Build the Authentication Module**

Implement all three APIs:

### A. Registration API

Requirements:

- Accept name, email and password.
- Validate input.
- Check whether the email already exists.
- Hash the password using Bcrypt.
- Save the user in MySQL.
- Never return the password hash to the frontend.

### B. Login API

Requirements:

- Accept email and password.
- Find the user in MySQL.
- Verify the password using Bcrypt.
- Generate a JWT token.
- Return the token.
- Reject incorrect credentials.

### C. Protected Profile API

Requirements:

- Accept a JWT through the Authorization header.
- Verify the token.
- Identify the logged-in user.
- Retrieve the user's details from MySQL.
- Return the profile.
- Reject missing, invalid and expired tokens.

---

# Stage 10: Integrating Authentication with Frontend

Until now, we have tested APIs using FastAPI documentation and Postman.

Now connect them to a frontend.

Create these pages:

```text
frontend/
│
├── register.html
├── login.html
├── dashboard.html
├── style.css
└── script.js
```

## 10.1 Registration page

The user enters:

- Name
- Email
- Password

JavaScript sends a POST request to:

```text
/auth/register
```

Display the registration response.

## 10.2 Login page

The user enters:

- Email
- Password

JavaScript sends a POST request to:

```text
/auth/login
```

If login succeeds, receive the JWT token.

For this learning exercise, you can store the token in memory or `sessionStorage` to understand the flow. In production, token storage needs a security review; an HttpOnly, Secure, SameSite cookie is often preferable.

## 10.3 Dashboard page

When the dashboard loads:

1. Retrieve the token from the chosen storage mechanism.
2. Send a GET request to `/auth/me`.
3. Include the token in the Authorization header.
4. Display the user's profile if authentication succeeds.
5. Redirect to login if the token is missing or rejected.

Example:

```javascript
async function loadProfile() {

    const token = sessionStorage.getItem("access_token");

    const response = await fetch(
        "http://127.0.0.1:8000/auth/me",
        {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        }
    );

    if (!response.ok) {
        window.location.href = "login.html";
        return;
    }

    const data = await response.json();

    document.getElementById("profile").innerText =
        data.user_id;
}
```

**Practical Task 9**

Build the complete frontend authentication flow:

1. Register a new user.
2. Login using registered credentials.
3. Receive and store the token.
4. Open the dashboard.
5. Call the protected profile API.
6. Display the user details.
7. Logout by clearing the locally stored token.
8. Try opening the dashboard without logging in.

---

# Stage 11: Final Project – Student Management System with Authentication

You have now learned how to create APIs, connect databases, implement CRUD and authenticate users.

Combine everything into one project.

## Project Requirements

Build a Student Management System.

### Module 1: Authentication

- User registration.
- User login.
- Bcrypt password hashing.
- JWT token generation.
- Protected endpoints.
- User profile.
- Logout.

### Module 2: Student Management

- Add student.
- View all students.
- View student by ID.
- Update student.
- Delete student.

### Module 3: Frontend

- Registration page.
- Login page.
- Dashboard.
- Student listing.
- Add student form.
- Edit student form.
- Delete student option.

### Module 4: Security and Validation

- Validate all inputs.
- Prevent duplicate email addresses.
- Never store plain-text passwords.
- Protect student APIs.
- Handle invalid or expired tokens.
- Handle missing records.
- Return meaningful HTTP status codes.
- Keep database credentials and JWT secrets outside source code.

## Suggested Project Structure

```text
student-management-system/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── auth.py
│   ├── security.py
│   └── student.py
│
├── frontend/
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── students.html
│   ├── style.css
│   └── script.js
│
├── .env
├── .gitignore
└── requirements.txt
```

This structure is a suggested starting point. You may organize the application differently as long as the responsibilities are separated clearly.

---

# Important Concepts to Remember

| Concept | What you should remember |
|---|---|
| Frontend | Interface used by the user |
| Backend | Handles application logic |
| API | Communication interface between applications |
| HTTP | Protocol used for client-server communication |
| JSON | Common format for exchanging data |
| FastAPI | Python framework for building APIs |
| Pydantic | Validates request data |
| CORS | Controls cross-origin browser requests |
| MySQL | Stores application data |
| Connector | Allows Python to communicate with MySQL |
| CRUD | Create, Read, Update, Delete |
| Bcrypt | Securely hashes passwords |
| JWT | Token used for authentication |
| Dependency Injection | Reuses common logic in FastAPI |
| Postman | Tool for testing APIs |

---

# Final Self-Assessment

After completing this learning journey, you should be able to answer and perform the following independently.

## Concepts

- [ ] Explain frontend, backend and API communication.
- [ ] Explain HTTP methods and status codes.
- [ ] Explain how JSON is exchanged.
- [ ] Explain how `fetch()`, `async` and `await` work.
- [ ] Explain how Python connects to MySQL.
- [ ] Explain CRUD operations.
- [ ] Explain password hashing and verification.
- [ ] Explain JWT structure and authentication flow.
- [ ] Explain how protected APIs work.

## Practical Skills

- [ ] Create a FastAPI application.
- [ ] Create GET and POST endpoints.
- [ ] Accept and validate JSON input.
- [ ] Connect frontend to backend.
- [ ] Handle API errors.
- [ ] Connect Python to MySQL.
- [ ] Implement complete CRUD APIs.
- [ ] Hash and verify passwords using Bcrypt.
- [ ] Generate and verify JWT tokens.
- [ ] Create registration and login APIs.
- [ ] Create protected APIs using dependencies.
- [ ] Test APIs using Postman.
- [ ] Build a frontend that consumes authenticated APIs.

## Final Challenge

Without copying the previous implementation, create a **Library Management System** with:

1. User registration and login.
2. JWT-based authentication.
3. Add books.
4. View all books.
5. View a particular book.
6. Update book details.
7. Delete books.
8. Protect all book-management APIs.
9. Connect the backend to MySQL.
10. Build a frontend to interact with all APIs.

**The goal is not to memorize code. The goal is to understand the problem, design the API, implement the logic, connect the database, test the application and debug it independently.**
