# usage: python3 rf.py a b  -> frames/f%05d.jpg for frame indices [a,b), skipping existing
import sys, os, json, base64, asyncio
from playwright.async_api import async_playwright
d=os.path.dirname(os.path.abspath(__file__)); a,b=int(sys.argv[1]),int(sys.argv[2]); fps=30
os.makedirs(f"{d}/frames",exist_ok=True)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(args=["--allow-file-access-from-files"])
        pg=await br.new_page(viewport={"width":1080,"height":1920})
        pg.on("pageerror", lambda e: print("ERR", e))
        await pg.goto(f"file://{d}/anim.html"); await pg.evaluate("window.ready")
        for i in range(a,b):
            fn=f"{d}/frames/f{i:05d}.jpg"
            if os.path.exists(fn): continue
            dd=await asyncio.wait_for(pg.evaluate(f"window.frame({i/fps})"),40); open(fn,"wb").write(base64.b64decode(dd.split(",")[1]))
            if i%100==0: print(i,flush=True)
        await br.close()
asyncio.run(main())
