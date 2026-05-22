# AuraFit System Design & Architecture

AuraFit is structured as a modern monolithic web service serving REST APIs, GraphQL endpoints, WebSocket relays, and static web pages directly.

```mermaid
graph TD
    Client[Web Browser Client] -->|HTTP / WS| FastAPI[FastAPI Server Gateway]
    FastAPI -->|Static Files| Static[src/static/index.html]
    FastAPI -->|REST Routers| Routers[src/api/v1/auth, users, settings, ai]
    FastAPI -->|WebSockets| WS[src/api/websocket_router]
    FastAPI -->|GraphQL| GQL[src/api/graphql_router]
    Routers -->|ORM Session| SQL[SQLAlchemy + SQLite Database]
    Routers -->|AI Services| AI[Gemini API / Mock Fallback]
```

## Technology Stack & Rationale

1. **Framework**: FastAPI (Python)
   - Offers asynchronous request loops with `asyncio` for high performance.
   - Built-in automatic OpenAPI document compilation (`/docs`).
   - Clean DI system (`Depends`).

2. **Database Engine**: SQLAlchemy with SQLite
   - In-memory database compatibility for tests (`sqlite+aiosqlite:///:memory:`).
   - Fast filesystem persistence for local/development workflows (`ecommerce.db`).
   - Async connection layers (`aiosqlite`) to avoid blocking request loops.

3. **Frontend Client**: Vanilla JavaScript, Tailwind CSS & Chart.js
   - Glassmorphic design with CSS custom filters.
   - Single port serving model (`8000`) for both API endpoints and dashboard client.
   - Micro-interaction buttons binding directly to database settings switches.

4. **GraphQL & WebSockets**:
   - WebSockets for continuous bi-directional notification channels.
   - Strawberry GraphQL interface for structured declarative telemetry searches.
