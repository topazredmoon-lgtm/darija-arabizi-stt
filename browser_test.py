import asyncio, pathlib
from playwright.async_api import async_playwright

BASE = pathlib.Path(r"E:\darija-work\arabizi-model")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        page = await b.new_page()
        errs = []
        page.on("pageerror", lambda e: errs.append("pageerror:" + str(e)))
        page.on("console", lambda m: errs.append("console:" + m.text) if m.type == "error" else None)

        async def serve(name, content_type):
            data = (BASE / name).read_bytes()
            async def handler(route):
                await route.fulfill(status=200, body=data, headers={"content-type": content_type, "access-control-allow-origin": "*"})
            return handler

        await page.route("**/wav2vec2-darija-arabizi-int8/resolve/main/model-int8.onnx", await serve("model-int8.onnx", "application/octet-stream"))
        await page.route("**/wav2vec2-darija-arabizi-int8/resolve/main/model-int8.onnx.data", await serve("model-int8.onnx.data", "application/octet-stream"))

        await page.goto("https://topazredmoon-lgtm.github.io/darija-arabizi-stt/?test=1", wait_until="domcontentloaded")
        await page.wait_for_function("() => !document.getElementById('start').disabled || document.getElementById('start').textContent.includes('Retry')", timeout=180000)
        print("BUTTON", await page.locator("#start").inner_text())
        print("STATUS", await page.locator("#status").inner_text())
        info = await page.evaluate("() => ({inputs: window.__darija.session.inputNames, outputs: window.__darija.session.outputNames})")
        print("SESSION", info)
        ar = await page.evaluate("() => window.__darija.toArabizi('هنا ماكاينش الخوت، غادي نمشيو لشي بلاصة تكون فازكة. عفوا، 9هوة و3افak.')")
        print("ARABIZI", ar)
        await b.close()
        print("ERRORS", errs[:6])

asyncio.run(main())
