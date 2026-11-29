import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        page = await b.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append(str(e)))
        page.on("console", lambda m: errs.append("console:"+m.text) if m.type == "error" else None)
        await page.route("**/huggingface.co/**", lambda r: r.abort())
        await page.goto("https://topazredmoon-lgtm.github.io/darija-arabizi-stt/", wait_until="domcontentloaded")
        await page.wait_for_timeout(2500)
        print("TITLE", await page.title())
        print("BUTTON", await page.locator("#start").inner_text())
        print("STATUS", await page.locator("#status").inner_text())
        print("LINES", await page.locator("#lines").inner_text())
        print("ERRORS", errs[:5])
        await b.close()

asyncio.run(main())
