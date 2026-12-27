"""Isola 'pop' con la corona dal logo di Norberto e crea icona, livelli Android e icona notifica."""
import numpy as np, cv2, sys
from scipy import ndimage as nd
L=cv2.imread("/mnt/user-data/uploads/OroscoPop/Logo_oroscopop_4k.png")[:,:,::-1]
L=cv2.resize(L[:, int(8192*.56):],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).astype(int)
r,g,b=L[...,0],L[...,1],L[...,2]
def grande(m,k):
    l,n=nd.label(m); s=nd.sum(m,l,range(1,n+1)); return np.isin(l,1+np.argsort(s)[::-1][:k])
rosa=grande((r>170)&(g<110)&(b>60),3)
gial=grande((r>170)&(g>130)&(b<130),1)
corona=nd.binary_fill_holes(nd.binary_closing(gial,iterations=3))
base=nd.binary_fill_holes(rosa)|corona
R=70
dist=nd.distance_transform_edt(~np.pad(base,120)); fuori=dist<R
col=np.zeros((*fuori.shape,4),np.uint8); col[fuori]=(0,0,0,255)
P=lambda m:np.pad(m,120)
col[P(rosa)]=(255,0,132,255); col[P(corona)]=(255,208,0,255)
bi=corona&(r>225)&(g>225)&(b>200); col[P(bi)]=(255,255,255,255)
ys,xs=np.where(fuori); col=col[ys.min():ys.max()+1,xs.min():xs.max()+1]
from PIL import Image
a=col.astype(np.float32); al=a[...,3:]/255; a[...,:3]*=al
pre=Image.fromarray(col,"RGBA"); pre.save("pop.png")
print(pre.size)
def tela(n,larg,sfondo):
    w=int(n*larg); h=int(w*pre.height/pre.width); p=pre.resize((w,h),Image.LANCZOS)
    t=Image.new("RGBA",(n,n),sfondo); t.alpha_composite(p,((n-w)//2,(n-h)//2)); return t
for nome,s in (("crema","#FFF6E6"),("ciano","#35D3D8"),("giallo","#FFD21F"),("bianco","#FFFFFF")): tela(512,.80,s).convert("RGB").save(f"prova-{nome}.png")
f=Image.new("RGB",(1100,360),"#888")
from PIL import ImageDraw
for i,n in enumerate(("crema","ciano","giallo","bianco")):
    q=Image.open(f"prova-{n}.png").resize((200,200),Image.LANCZOS); m=Image.new("L",(200,200),0); ImageDraw.Draw(m).ellipse((0,0,199,199),fill=255)
    f.paste(q,(30+i*265,20),m); q=q.resize((64,64),Image.LANCZOS); f.paste(q,(98+i*265,260),m.resize((64,64)))
f.save("/tmp/icone.png")
# --- risorse definitive
from pathlib import Path
RES=Path("../android/app/src/main/res"); C="#35D3D8"
tela(512,.80,C).convert("RGB").save("icona-512.png")
D={"mdpi":1,"hdpi":1.5,"xhdpi":2,"xxhdpi":3,"xxxhdpi":4}
sil=np.zeros((*fuori.shape,4),np.uint8); sil[...,:3]=255; m2=P(rosa)|P(corona); sil[...,3]=m2*255
sil=sil[ys.min():ys.max()+1,xs.min():xs.max()+1]; colore=pre
cor=P(corona&~bi); y2,x2=np.where(P(corona)); c2=np.zeros((*fuori.shape,4),np.uint8); c2[...,:3]=255; c2[...,3]=P(corona)*255
c2=Image.fromarray(c2[y2.min():y2.max()+1,x2.min():x2.max()+1],"RGBA")
for k,d in D.items():
    mm=RES/f"mipmap-{k}"; mm.mkdir(exist_ok=True); n=int(48*d)
    pre=colore; q=tela(n*4,.80,C)
    for nome,ragg in (("ic_launcher",.22),("ic_launcher_round",.5)):
        ma=Image.new("L",(n*4,n*4),0); ImageDraw.Draw(ma).rounded_rectangle((0,0,n*4-1,n*4-1),radius=int(n*4*ragg),fill=255)
        o=q.copy(); o.putalpha(ma); o.resize((n,n),Image.LANCZOS).save(mm/f"{nome}.png")
    tela(int(108*d),.56,(0,0,0,0)).save(mm/"ic_launcher_foreground.png")
    dr=RES/f"drawable-{k}"; dr.mkdir(exist_ok=True); tela(int(288*d),.52,(0,0,0,0)).save(dr/"avvio.png")
    pre=Image.fromarray(sil,"RGBA"); tela(int(108*d),.52,(0,0,0,0)).save(mm/"ic_launcher_monochrome.png")
    s=int(24*d); w=int(s*.92); h=int(w*c2.height/c2.width); t=Image.new("RGBA",(s,s),(0,0,0,0)); t.alpha_composite(c2.resize((w,h),Image.LANCZOS),((s-w)//2,(s-h)//2)); t.save(dr/"ic_notifica.png")
