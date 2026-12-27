# usage: python3 rp.py a b out.mp4  (frames a..b-1)
import sys, os, json, base64, subprocess, asyncio
from playwright.async_api import async_playwright
d=os.path.dirname(os.path.abspath(__file__)); a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await br.new_page(viewport={"width":1080,"height":1920}); pg.on("pageerror", lambda e: print("ERR", e))
        await pg.goto(f"file://{d}/anim.html"); await pg.evaluate("window.ready")
        ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate","30","-c:v","mjpeg","-i","-","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
        for i in range(a,b):
            dd=await pg.evaluate(f"window.frame({i/30})"); ff.stdin.write(base64.b64decode(dd.split(",")[1]))
            if i%150==0: print(out,i,flush=True)
        ff.stdin.close(); ff.wait(); await br.close()
asyncio.run(main())
