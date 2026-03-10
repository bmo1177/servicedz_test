import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        page.on("console", lambda msg: print(f"PAGE LOG: {msg.type} {msg.text}"))
        page.on("pageerror", lambda err: print(f"PAGE ERROR: {err}"))
        try:
            await page.goto("http://localhost:5175/services")
            await page.wait_for_timeout(2000)
        except Exception as e:
            print("Nav error:", e)
        await browser.close()

asyncio.run(run())
