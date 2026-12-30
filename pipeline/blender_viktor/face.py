from PIL import Image, ImageDraw, ImageFilter
W=1024; im=Image.new('RGBA',(W,W),(0,0,0,0)); d=ImageDraw.Draw(im)
cx=W//2; ey=430; ex=210
glow=Image.new('RGBA',(W,W),(0,0,0,0)); g=ImageDraw.Draw(glow)
for s in (-1,1):
    px=cx+s*ex
    # sclera almond, half-lidded
    d.polygon([(px-95,ey+8),(px-40,ey-6),(px+40,ey-8),(px+95,ey+2),(px+50,ey+42),(px-50,ey+44)],fill=(238,244,255,255))
    # iris
    d.ellipse([px-40,ey-20,px+40,ey+60],fill=(70,140,230,255))
    d.ellipse([px-26,ey-6,px+26,ey+46],fill=(160,215,255,255))
    d.ellipse([px-12,ey+8,px+12,ey+32],fill=(20,40,80,255)); d.ellipse([px+8,ey+4,px+18,ey+14],fill=(255,255,255,255))
    g.ellipse([px-90,ey-50,px+90,ey+90],fill=(120,190,255,90))
    # mask top of iris with heavy upper lid (half-lidded look)
    d.polygon([(px-110,ey-60),(px+110,ey-60),(px+105,ey+4),(px-105,ey+12)],fill=(0,0,0,0))
    d.line([(px-105,ey+12),(px+105,ey+2)],fill=(12,12,16,255),width=22)
    d.line([(px-80,ey+44),(px-20,ey+52),(px+60,ey+38)],fill=(40,28,28,170),width=6)
    # straight cool brows
    d.polygon([(px-100,ey-70+s*4),(px+100,ey-80-s*4),(px+100,ey-58-s*4),(px-100,ey-50+s*4)],fill=(14,14,18,255))
# re-clear: the lid mask erased sclera top -> fine (half lid)
# scar through left brow (viewer right)
d.line([(cx+ex+40,ey-140),(cx+ex-10,ey-30)],fill=(175,95,85,255),width=12)
# smirk
d.line([(cx-60,ey+300),(cx+10,ey+308),(cx+70,ey+290),(cx+86,ey+276)],fill=(70,30,24,255),width=13,joint='curve')
glow=glow.filter(ImageFilter.GaussianBlur(30))
out=Image.alpha_composite(glow,im); out.save('face.png')
