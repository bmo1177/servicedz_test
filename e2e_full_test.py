import requests
import uuid

BASE_URL = 'http://localhost:8000/api'
email_c = f"customer_{uuid.uuid4().hex[:6]}@example.com"
email_p = f"provider_{uuid.uuid4().hex[:6]}@example.com"
password = "Password123!"

def print_result(step, res):
    print(f"\n{step}")
    print(f"Status: {res.status_code}")
    try:
        if res.status_code >= 400:
            print("Response:", res.text[:200])
        else:
            print("Response:", list(res.json().keys())[:10] if isinstance(res.json(), dict) else res.json()[:2])
    except:
        pass

def main():
    print("=== STARTING END-TO-END API TEST ===")

    # 1. Register Customer
    res = requests.post(f'{BASE_URL}/auth/register/', json={
        "email": email_c, "password": password, "nom": "A", "prenom": "B", 
        "telephone": "05" + str(uuid.uuid4().int % 100000000).zfill(8), "role": "customer"
    })
    print_result("[Auth] Register Customer", res)

    # 1.b Register Provider
    res = requests.post(f'{BASE_URL}/prestataire/register/', json={
        "email": email_p, "password": password, "nom": "C", "prenom": "D", 
        "telephone": "06" + str(uuid.uuid4().int % 100000000).zfill(8),
        "nom_entreprise": "TechServices", "numero_rc": "RC1234",
        "role": "contractor"
    })
    # if this fails, fallback to standard register
    if res.status_code != 201:
        res = requests.post(f'{BASE_URL}/auth/register/', json={
            "email": email_p, "password": password, "nom": "C", "prenom": "D", 
            "telephone": "06" + str(uuid.uuid4().int % 100000000).zfill(8), "role": "contractor"
        })
    print_result("[Auth] Register Provider", res)

    # 2. Login Customer
    res = requests.post(f'{BASE_URL}/auth/login/', json={"email": email_c, "password": password})
    print_result("[Auth] Login Customer", res)
    token_c = res.json().get('access', '')
    headers_c = {'Authorization': f'Bearer {token_c}'} if token_c else {}

    # 3. Fetch Provider Categories (Public)
    res = requests.get(f'{BASE_URL}/prestataire/categories/')
    print_result("[Prestataire] Fetch Categories", res)

    # 4. Search Services
    res = requests.get(f'{BASE_URL}/search/services/?q=test&page=1')
    print_result("[Search] Search Services", res)

    # 5. Dashboard Stats
    res = requests.get(f'{BASE_URL}/dashboard/demandeur/overview/', headers=headers_c)
    print_result("[Dashboard] Demandeur Overview", res)
    
    # 6. Whatsapp
    res = requests.get(f'{BASE_URL}/whatsapp/templates/', headers=headers_c)
    print_result("[WhatsApp] Templates", res)

    # 7. AI Recommendations
    res = requests.get(f'{BASE_URL}/ai/trending/', headers=headers_c)
    print_result("[AI] Trending Recommendations", res)

if __name__ == '__main__':
    try:
        main()
    except Exception as e:
        print("Script failed:", str(e))
