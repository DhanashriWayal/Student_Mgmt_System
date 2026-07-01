from app.auth.jwt_handler import create_access_token

token = create_access_token(
    {
        "user_id": 1,
        "username": "admin"
    }
)

print(token)