import requests
import os

# API Configuration
BASE_URL = "https://lifescience.studio"
USERNAME = "zhuanli_user"
PASSWORD = "hen*DFT8rkg*atv1aum"

# Flow endpoint
FLOW_URL = f"{BASE_URL}/api/v1/run/4ac9de9d-a47c-4c36-b75e-5e9dd0b4fc5c"

# Step 1: Login and get access token
login_url = f"{BASE_URL}/api/v1/login"
login_payload = {
    "username": USERNAME,
    "password": PASSWORD
}

headers = {
    "Content-Type": "application/json"
}

try:
    # Send login request
    print("Starting login process...")
    print(f"Login URL: {login_url}")
    print(f"Username: {USERNAME}")
    
    # Use form data instead of JSON for login
    login_data = {
        "username": USERNAME,
        "password": PASSWORD
    }
    
    headers_form = {
        "Content-Type": "application/x-www-form-urlencoded"
    }
    
    login_response = requests.post(login_url, data=login_data, headers=headers_form)
    print(f"Login response status: {login_response.status_code}")
    print(f"Login response: {login_response.text}")
    
    login_response.raise_for_status()
    
    # Extract token from response
    login_data_response = login_response.json()
    print(f"Login data: {login_data_response}")
    
    access_token = login_data_response.get("access_token")
    
    if not access_token:
        raise ValueError("No access token in login response")
    
    print(f"Login successful. Token: {access_token[:20]}...")
    
    # Step 2: Use API key to access the flow
    api_key = "sk-ZANlhsEMYpIxGbOMhJjI0qn6DjjEu8rZSPHksecgO5M"
    
    flow_payload = {
        "output_type": "chat",
        "input_type": "chat",
        "input_value": "发明名称 建立病毒性肝炎小鼠模型的方法 [57] 摘要\n\n本发明公开了一种建立病毒性肝炎小鼠模型的 方法。 该方法选择 100~1000pFu 量的鼠肝炎 3型 病毒(MHV-3),通过注射感染不同种系近亲繁殖 的 BALB/CJ、C3H/HEJ 和 A/J 纯系小鼠, 并观察 受感染后的小鼠的存活率和肝脏组织学变化, 从而 建立了曝发性肝炎、慢性肝炎和无症状小鼠这三种 严重程度不一、类似人类疾病过程的病毒性肝炎小 鼠模型。 该模型的建立为系统研究病毒性肝炎的 遗传调控、分子机理和防治措施提供了有力的工 具。"
    }
    
    # Use the provided API key
    flow_headers = {
        "Content-Type": "application/json",
        "x-api-key": api_key
    }
    
    # Send API request to flow
    print("Calling flow...")
    print(f"Flow URL: {FLOW_URL}")
    print(f"Using API key: {api_key[:20]}...")
    
    flow_response = requests.request("POST", FLOW_URL, json=flow_payload, headers=flow_headers)
    print(f"Flow response status: {flow_response.status_code}")
    print(f"Flow response: {flow_response.text}")
    
    flow_response.raise_for_status()
    
    # Print response
    print("Flow response:")
    print(flow_response.text)

except requests.exceptions.RequestException as e:
    print(f"RequestException - Error making API request: {e}")
    import traceback
    traceback.print_exc()
except ValueError as e:
    print(f"ValueError - Error: {e}")
    import traceback
    traceback.print_exc()
except Exception as e:
    print(f"Unexpected error: {e}")
    import traceback
    traceback.print_exc()