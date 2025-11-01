import asyncio
import aiohttp
import boto3

# 1. Asyncio task not saved to variable (should trigger)
async def fire_and_forget():
    asyncio.create_task(asyncio.sleep(1))  # Not assigned

# 2. Asynchronous function with timeout parameter (should trigger)
async def fetch_data(url, timeout=5):
    await asyncio.sleep(1)
    return 'done'

# 3. S3 client with insecure HTTP configuration (should trigger)
s3 = boto3.client('s3', use_ssl=False)

# 4. Synchronous context manager used for async resource (should trigger)
async def bad_context():
    with aiohttp.ClientSession() as session:  # Should be async with
        async with session.get('https://example.com') as resp:
            return await resp.text()

if __name__ == "__main__":
    import asyncio
    asyncio.run(fire_and_forget())
    asyncio.run(bad_context())
