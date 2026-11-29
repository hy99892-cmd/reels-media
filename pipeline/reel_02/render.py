import sys, base64, subprocess, asyncio
from playwright.async_api import async_playwright
mode=sys.argv[1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"])
        pg=await b.new_page(viewport={"width":1080,"height":1920})
        await pg.goto("file:///home/claude/reel02/anim.html"); await pg.evaluate("window.ready")
        if mode=="stills":
            for t in [1.8,4.8,9.5,13.5,17.5,21.5,24.5,27.0,31.5,35.5,38.5,42.0,45.5,48.5,50.5,53.0]:
                d=await pg.evaluate(f"window.frame({t})"); open(f"stills/t{t}.jpg","wb").write(base64.b64decode(d.split(",")[1]))
        else:
            fps=30; n=int(54.63*fps)
            ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","image2pipe","-framerate",str(fps),"-c:v","mjpeg","-i","-","-c:v","libx264","-preset","veryfast","-crf","18","-pix_fmt","yuv420p","silent.mp4"],stdin=subprocess.PIPE)
            for i in range(n):
                d=await pg.evaluate(f"window.frame({i/fps})"); ff.stdin.write(base64.b64decode(d.split(",")[1]))
            ff.stdin.close(); ff.wait()
        await b.close()
asyncio.run(main())
