# AuraFit Enterprise Backend API Guide

This guide describes the core REST and WebSocket endpoints exposed by the AuraFit platform.

## Authentication
All endpoints under `/api/v1/users`, `/api/v1/settings`, `/api/v1/ai`, and `/api/v1/analytics` require Bearer Token authorization.

To authenticate:
1. **Register User**: `POST /api/v1/auth/register`
   - Request body:
     ```json
     {
       "email": "user@example.com",
       "password": "strongpassword123",
       "full_name": "John Doe",
       "role": "user"
     }
     ```
2. **Retrieve Auth Token**: `POST /api/v1/auth/login` (application/x-www-form-urlencoded)
   - Form parameters: `username` (email), `password`
   - Returns:
     ```json
     {
       "access_token": "JWT_STRING",
       "refresh_token": "REFRESH_JWT_STRING",
       "token_type": "bearer"
     }
     ```

---

## Core API Router (`/api/v1`)

### 1. Users Router (`/users`)
* **GET `/me`**: Fetch current user information based on token.
* **GET `/`**: List all database user records.
* **POST `/`**: Add/invite a new member.
  - Body: `{ "email", "full_name", "role", "password" }`

### 2. Telemetry Settings Router (`/settings`)
* **GET `/`**: Read active settings from database (merged with default presets).
* **POST `/`**: Update / toggle setting switches.
  - Body: `{ "key": "twoFactor", "value": false }`

### 3. AI Copilot Router (`/ai`)
* **POST `/chat`**: Converse with the AI Gemini chatbot model (uses fallback mock if API key isn't provided).
* **GET `/recommendations`**: Fetch dynamic health, yoga, and nutrition recommendations tailored to user telemetry.
* **GET `/predictions`**: Multi-day calorie expenditure versus ML predictive telemetry targets for data charting.

### 4. System Analytics Router (`/analytics`)
* **GET `/dashboard`**: High-level telemetry aggregation. Admin access required.
  - Returns:
    ```json
    {
      "total_users": 3,
      "total_workouts": 5,
      "total_calories_burned": 245300.0,
      "workouts_today": 12
    }
    ```

---

## WebSockets
* **WS Connection**: `/ws/notifications/{user_id}`
  Establishes a persistent bi-directional channel for real-time notification feeds.
