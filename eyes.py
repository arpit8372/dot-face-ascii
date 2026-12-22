from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageEnhance
import random, subprocess
random.seed(3)
p='workspace/user/media_library/image/1d/1d6d77fcaac954e04c4ae8bc87816900262020d7cedd668df19bd656a5062e38.jpg'
im=Image.open(p).convert('RGB'); w,h=im.size
im=im.crop((int(w*.25),int(h*.12),w,int(h*.58)))
cols,rows=150,68
small=im.resize((cols,rows))
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',13)
ramp=' .:-=+*#%@'
pts=[]
for y in range(rows):
 for x in range(cols):
  r,g,b=small.getpixel((x,y)); lum=(r+g+b)/765
  lum=min(1,max(0,(lum-.08)*1.35))
  pts.append((x*7+10,y*15+330,lum,(r,g,b),random.random()*1080,random.random()*1920,random.random()*.7))
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-crf','19','-pix_fmt','yuv420p','-movflags','+faststart','workspace/your_files/dot-face/eyes-realistic.mp4'],stdin=subprocess.PIPE)
for f in range(240):
 t=f/30; img=Image.new('RGB',(1080,1920),(5,5,8)); d=ImageDraw.Draw(img)
 blink=1 if t<3.2 else max(0,1-(t-3.2)/1.4)
 if 6<t<6.7: blink=max(blink,__import__('math').sin((t-6)/.7*3.1416))
 for x,y,lum,col,sx,sy,delay in pts:
  a=min(1,max(0,(t-delay)/2.4)); a=1-(1-a)**3
  px=sx+(x-sx)*a; py=sy+(y-sy)*a
  if blink>0: py=840+(py-840)*(1-blink*.94)
  ch=ramp[min(9,int((lum+random.uniform(-.05,.05))*10))]
  if ch!=' ': d.text((px,py),ch,font=font,fill=col)
 ff.stdin.write(img.tobytes())
ff.stdin.close(); ff.wait()
print('done')
