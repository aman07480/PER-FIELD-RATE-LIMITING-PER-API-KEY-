import secrets
from .models import APIKey

def create_api_key(owner):
    key = secrets.token_hex(20)
    return APIKey.objects.create(key=key, owner=owner)
