# usage: rchunk.py <dir> <fps> <from> <to>  -> writes <dir>/frames/fNNNNN.jpg
import asyncio,sys,base64,os,json
from playwright.async_api import async_playwright
d,fps,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
tl=json.load(open(f"{d}/timeline.json")); open(f"{d}/tl.js","w").write("const TL="+json.dumps(tl,ensure_ascii=False)+";")
os.makedirs(f"{d}/frames",exist_ok=True)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"])
        pg=await br.new_page(viewport={"width":1080,"height":1920}); await pg.goto(f"file://{d}/anim.html"); await pg.evaluate("window.ready")
        for i in range(a,b):
            fn=f"{d}/frames/f{i:05d}.jpg"
            if os.path.exists(fn): continue
            dd=await pg.evaluate(f"window.frame({i/fps})"); open(fn+".tmp","wb").write(base64.b64decode(dd.split(",")[1])); os.rename(fn+".tmp",fn)
        await br.close()
asyncio.run(main())
