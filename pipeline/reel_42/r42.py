# usage: python3 r42.py stills t1,t2,... | full | events
import sys, os, json, base64, subprocess, asyncio
from playwright.async_api import async_playwright
d=os.path.dirname(os.path.abspath(__file__)); mode=sys.argv[1]
tl=json.load(open(f"{d}/timeline.json"))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        pg.on("console", lambda m: print("console:", m.text)); pg.on("pageerror", lambda e: print("ERR", e))
        await pg.goto(f"file://{d}/anim.html"); await pg.evaluate("window.ready")
        if mode=="events":
            ev=await pg.evaluate("JSON.stringify(window.EV)"); open(f"{d}/events.json","w").write(ev); print(ev)
        elif mode=="stills":
            ts=[float(x) for x in sys.argv[2].split(",")]
            os.makedirs(f"{d}/stills",exist_ok=True)
            for t in ts:
                dd=await pg.evaluate(f"window.frame({t})"); open(f"{d}/stills/t{t:05.2f}.jpg","wb").write(base64.b64decode(dd.split(",")[1]))
        else:
            fps=30; n=int(tl['total']*fps)
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(fps),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","medium","-crf","28","-tune","grain","-pix_fmt","yuv420p",f"{d}/silent.mp4"],stdin=subprocess.PIPE)
            for i in range(n):
                dd=await pg.evaluate(f"window.frame({i/fps})"); ff.stdin.write(base64.b64decode(dd.split(",")[1]))
                if i%150==0: print(i,n,flush=True)
            ff.stdin.close(); ff.wait()
        await b.close()
asyncio.run(main())
