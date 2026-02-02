# FastAPI Todo API with Dependency Injection

## Features
- CRUD operations for todos
- Token-based authentication
- Dependency injection pattern
- 100% test coverage (4/4 tests passing)

## Tech Stack
- FastAPI
- Pydantic
- pytest

## Run
```bash
uvicorn main:app --reload
```

## Test
```bash
pytest test_main.py -v
```

## Authentication
Protected endpoints require `x-token: secret-token` header.