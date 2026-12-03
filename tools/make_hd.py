# Kozen Flip banner HD 2560x1440, no text. Kozen's head + coin inside the 1546x423 phone-safe zone.
from PIL import Image, ImageFilter, ImageDraw
import os
D=os.path.dirname(os.path.abspath(__file__))
src=Image.open(os.path.join(D,'..','v2_banner.png')).convert('RGB')
W,H=2560,1440; s=W/src.width; dy=192
big=src.resize((W,int(src.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=60,threshold=2))
ban=Image.new('RGB',(W,H))
# filler above: the top strip of the sky, flipped and blurred, fading into the image
F=260
top=big.crop((0,0,W,F)).resize((W,dy+F),Image.LANCZOS).filter(ImageFilter.GaussianBlur(22))
ban.paste(big.crop((0,0,W,H-dy)),(0,dy))
fade=Image.new('L',(W,dy+F),255); fd=ImageDraw.Draw(fade)
for y in range(dy,dy+F): fd.line([(0,y),(W,y)],fill=int(255*(1-(y-dy)/F)**1.5))
ban.paste(top,(0,0),fade)
ban.save(os.path.join(D,'kozen-flip-banniere-HD-2560x1440.png'))
ban.save(os.path.join(D,'kozen-flip-banniere-HD-2560x1440.jpg'),quality=95)
p=ban.copy(); pd=ImageDraw.Draw(p); sx,sy=(W-1546)//2,(H-423)//2
pd.rectangle((sx,sy,sx+1546,sy+423),outline=(255,0,0),width=6); p.thumbnail((1280,720)); p.save(os.path.join(D,'apercu-zone-sure-HD.jpg'),quality=85)
ban.crop((sx,sy,sx+1546,sy+423)).save(os.path.join(D,'apercu-telephone-HD.jpg'),quality=90)
print('ok',os.path.getsize(os.path.join(D,'kozen-flip-banniere-HD-2560x1440.jpg')))
