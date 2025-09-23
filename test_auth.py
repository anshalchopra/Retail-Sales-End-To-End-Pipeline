import asyncio
import httpx
import random
import uuid
import time
from faker import Faker

API_URL = "http://127.0.0.1:8000/signup"
MAX_REQUESTS = 10  # reduce to 10 for demo or keep 100

faker = Faker()

def generate_customer():
    uid = str(uuid.uuid4())[:8]
    return {
        "first_name": faker.first_name(),
        "last_name": faker.last_name(),
        "province": faker.state(),
        "email": f"{uid}@example.com",
        "phone": faker.msisdn()[:10],
        "password": "Password123!"
    }

async def send_customer(i, client, start_time):
    # record random delay
    delay = random.uniform(0, 3)
    await asyncio.sleep(delay)

    # generate customer
    customer = generate_customer()

    # measure HTTP request time
    req_start = time.perf_counter()
    try:
        response = await client.post(API_URL, json=customer)
        req_time = time.perf_counter() - req_start
        status = response.status_code
    except Exception as e:
        req_time = time.perf_counter() - req_start
        status = f"Error: {e}"

    finish_time = time.perf_counter() - start_time
    print(
        f"Task {i+1}: Delay={delay:.2f}s | ReqTime={req_time:.2f}s | "
        f"FinishesAt={finish_time:.2f}s | Status={status}"
    )
 
async def main():
    start_time = time.perf_counter()
    async with httpx.AsyncClient(timeout=10) as client:
        tasks = [send_customer(i, client, start_time) for i in range(MAX_REQUESTS)]
        await asyncio.gather(*tasks)

if __name__ == "__main__":
    asyncio.run(main())