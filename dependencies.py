from fastapi import Header, HTTPException, status,Depends

# Simulated database
fake_todos_db = []

def get_db():
    """Database dependency - will be real SQLite on Day 96"""
    try:
        yield fake_todos_db
    finally:
        pass  # Cleanup logic here

def verify_token(x_token: str = Header(None)):
    """
    Authentication dependency.
    Checks if request has valid token in headers.
    Real auth will use JWT on Day 101.
    """
    if x_token != "secret-token":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid authentication token"
        )
    return x_token

def get_current_user(token: str = Depends(verify_token)):
    """
    Gets current user from token.
    This depends on verify_token (sub-dependency).
    """
    return {"username": "testuser", "token": token}