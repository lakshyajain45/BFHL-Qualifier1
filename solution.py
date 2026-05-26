import requests

# ── Your Details ──
payload = {
    "name": "Lakshya Jain",
    "regNo": "0827CI231072",
    "email": "lakshyajain230473@acropolis.in"
}

# STEP 1: Generate Webhook
print("[Step 1] Generating webhook...")

gen_response = requests.post(
    "https://bfhldevapigw.healthrx.co.in/hiring/generateWebhook/PYTHON",
    json=payload
)

gen_data = gen_response.json()

print("✅ Webhook generated successfully!")
print(f"Response: {gen_data}")

webhook_url = gen_data["webhook"]
access_token = gen_data["accessToken"]

print(f"Webhook URL: {webhook_url}")
print(f"Access Token: {access_token[:30]}...")

# --------------------------------------------------
# Registration Number: 0827CI231072
# Last Digit = 2 (Even)
# Therefore → Question 2
# --------------------------------------------------

final_query = """
SELECT
    P.AMOUNT AS SALARY,
    CONCAT(E.FIRST_NAME, ' ', E.LAST_NAME) AS NAME,
    FLOOR(DATEDIFF(CURDATE(), E.DOB) / 365) AS AGE,
    D.DEPARTMENT_NAME
FROM PAYMENTS P
JOIN EMPLOYEE E
    ON P.EMP_ID = E.EMP_ID
JOIN DEPARTMENT D
    ON E.DEPARTMENT = D.DEPARTMENT_ID
WHERE DAY(P.PAYMENT_TIME) != 1
AND P.AMOUNT = (
    SELECT MAX(AMOUNT)
    FROM PAYMENTS
    WHERE DAY(PAYMENT_TIME) != 1
);
"""

# STEP 2: Submit Final SQL Query
print("\n[Step 2] Submitting SQL Query...")

submit_response = requests.post(
    webhook_url,
    headers={
        "Authorization": access_token,
        "Content-Type": "application/json"
    },
    json={
        "finalQuery": final_query
    }
)

print(f"Status Code: {submit_response.status_code}")
print(f"Response: {submit_response.text}")

if submit_response.status_code == 200:
    print("\n✅ SUCCESS! Solution submitted successfully!")
else:
    print("\n❌ Submission failed. Check details and try again.")

print("\n" + "=" * 50)
print("Done! Good Luck Lakshya Jain 🎉")
print("=" * 50)