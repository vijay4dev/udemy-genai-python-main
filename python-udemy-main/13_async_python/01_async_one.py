import asyncio
import aiohttp  # async HTTP requests

async def fetch_url(session, url):
    async with session.get(url) as response:
        return await response.text()

async def main():
    urls = [
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/3",
        "https://httpbin.org/delay/1",
    ]

    async with aiohttp.ClientSession() as session:
        results = await asyncio.gather(*(fetch_url(session, u) for u in urls))
        print("Fetched", len(results), "pages")

asyncio.run(main())
