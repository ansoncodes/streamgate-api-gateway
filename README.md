# StreamGate API Gateway

Production-ready API gateway with authentication, rate limiting, and analytics.

## Quick Start
```bash
# clone repository
git clone https://github.com/yourusername/streamgate-api-gateway.git
cd streamgate-api-gateway

# setup environment
cp .env.example .env

# start with docker
docker-compose up --build
```

Visit http://localhost:8000/docs for API documentation.

## Development

### Local Setup (without Docker)
```bash
python -m venv venv
source venv/bin/activate  # windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Running Tests
```bash
pytest
pytest --cov=app
```

## API Endpoints

- `POST /auth/register` - Register new user
- `POST /auth/login` - Login and get JWT token
- `GET /auth/me` - Get current user info
- `POST /auth/api-keys` - Create API key
- `GET /auth/api-keys` - List API keys
- `GET /analytics/usage` - Get usage statistics
- `GET /health` - Health check

## Environment Variables

See `.env.example` for configuration options.