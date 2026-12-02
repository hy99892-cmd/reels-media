# usage: python3 render.py <reel_dir> stills|full [t1,t2,...]
import sys, os, json, base64, subprocess, asyncio
from playwright.async_api import async_playwright
d=os.path.abspath(sys.argv[1]); mode=sys.argv[2]
tl=json.load(open(f"{d}/timeline.json")); open(f"{d}/tl.js","w").write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        pg.on("console", lambda m: print("console:", m.text)); pg.on("pageerror", lambda e: print("ERR", e))
        await pg.goto(f"file://{d}/anim.html"); await pg.evaluate("window.ready")
        if mode=="stills":
            ts=[float(x) for x in sys.argv[3].split(",")] if len(sys.argv)>3 else [round(s+min(2.0,(tl['vo'][i])*0.9),2) for i,s in enumerate(tl['starts'])]
            os.makedirs(f"{d}/stills",exist_ok=True)
            for t in ts:
                dd=await pg.evaluate(f"window.frame({t})"); open(f"{d}/stills/t{t:05.2f}.jpg","wb").write(base64.b64decode(dd.split(",")[1]))
            print(ts)
        else:
            fps=30; n=int(tl['total']*fps)
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(fps),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p",f"{d}/silent.mp4"],stdin=subprocess.PIPE)
            for i in range(n):
                dd=await pg.evaluate(f"window.frame({i/fps})"); ff.stdin.write(base64.b64decode(dd.split(",")[1]))
            ff.stdin.close(); ff.wait()
        await b.close()
asyncio.run(main())
