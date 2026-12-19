from PIL import Image,ImageDraw,ImageFont
import numpy as np, math,sys
name=sys.argv[1] if len(sys.argv)>1 else "Ajay Kumar"
y,x=np.mgrid[:320,:1200]
g=np.exp(-((x-983)**2+(y-160)**2)/47000)
bg=Image.fromarray(np.stack([7+10*g,15+30*g,33+68*g],2).astype('uint8'))
d=ImageDraw.Draw(bg)
for a in range(30,1200,24):
 for b in range(16,320,24):
  if a>720:d.point((a,b),'#4571a2')
mono='/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
def font(n):return ImageFont.truetype(mono,n)
def bold(n):return ImageFont.truetype('/usr/share/fonts/truetype/artifacts/inter/Inter_700Bold.ttf',n)
d.text((55,49),'</>  FULL STACK DEVELOPER',font=font(21),fill='#64e5ff')
n=76
while bold(n).getlength(name)>730:n-=1
d.text((51,91),name,font=bold(n),fill='#f5faff')
d.text((56,238),'RAJASTHAN, INDIA   /   BCA STUDENT',font=font(17),fill='#9eafcb')
frames=[]
for i in range(96):
 im=bg.copy();d=ImageDraw.Draw(im)
 t=i*math.tau/96
 for j in range(48):
  h=j*math.tau/48
  p=np.linspace(0,math.tau,240)
  r=92+33*np.cos(3*p+h+t)
  u=r*np.cos(p);v=r*np.sin(p);w=38*np.sin(3*p+h+t)
  a=v*.63+w*.78
  d.line(list(zip(986+u*.78-a*.62,160+u*.62+a*.78)),fill=(int(90+45*math.sin(h)),int(160+70*math.cos(h)),255),width=1)
 s=['Building Study Library ERP','Learning React and Node.js'][i//48]
 k=i%48
 line='> '+s[:min(k+1,max(0,(48-k)*3))]
 d.text((55,181),line,font=font(27),fill='#75dfff')
 if k<27 or k%10<6:
  l=56+font(27).getlength(line);d.rectangle((l,187,l+3,211),'#75dfff')
 if i==0: palette=im.quantize(256)
 frames.append(im.quantize(palette=palette,dither=0))
frames[30].save('preview.png')
frames[0].save('assets/banner.gif',save_all=True,append_images=frames[1:],duration=90,loop=0)
