from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    decode_access_token,
)

password = "TestPassword123!"

# Test password hashing
hashed = hash_password(password)

assert hashed != password
assert verify_password(password, hashed)
assert not verify_password("WrongPassword", hashed)

print("Password hashing: SUCCESS")

# Test JWT
token = create_access_token({"sub": "test@example.com"})

payload = decode_access_token(token)

assert payload["sub"] == "test@example.com"

print("JWT generation and verification: SUCCESS")
