import requests
import json
import uuid

BASE_URL = 'http://localhost:8000/api'
email = f"testuser_{uuid.uuid4().hex[:6]}@example.com"
password = "Password123!"

def test_flow():
    print("1. Registering new user...")
    res = requests.post(f'{BASE_URL}/auth/register/', json={
        "email": email,
        "password": password,
        "nom": "Test",
        "prenom": "User",
        "telephone": "055500" + str(uuid.uuid4().int % 10000).zfill(4),
        "role": "customer"
    })
    print(res.status_code, res.text)
    if res.status_code != 201: return

    print("\n2. Logging in...")
    res = requests.post(f'{BASE_URL}/auth/login/', json={
        "email": email,
        "password": password
    })
    print(res.status_code, res.text)
    if res.status_code != 200: return
    token = res.json()['access']
    headers = {'Authorization': f'Bearer {token}'}

    print("\n3. Fetching profile...")
    me = requests.get(f'{BASE_URL}/auth/me/', headers=headers)
    print(me.status_code, me.text)

    print("\n4. Searching for something...") # if /recherche endpoints exist
    # Just try /recherche/ if we don't know the exact endpoint
    # But let's check what endpoints are available. We can fetch swagger or try generic GET.

if __name__ == '__main__':
    test_flow()
