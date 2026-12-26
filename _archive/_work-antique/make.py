from PIL import Image
import numpy as np, json
names={
'30':'exterior-roof-garden','31':'carved-entrance-terrace','28':'front-terrace-daybed','27':'garden-daybed-roof',
'29':'terrace-daybed-garden','34':'carved-teak-wall-window','33':'cabin-among-trees','35':'roof-eaves-sky',
'36':'tropical-garden-path','04':'terrace-outdoor-dining','03':'daybed-blue-cushions','01':'living-carved-doors-daybed',
'02':'carved-doors-king-bed','07':'king-bed-teak','08':'bedroom-daybed-bamboo-ceiling','09':'bedroom-desk',
'10':'bedroom-sitting-area','11':'bedroom-king-bed-view','12':'freestanding-bath','13':'bathroom-tub-glass-shower',
'14':'bathroom-vanity-rain-shower','15':'bath-carved-window','16':'bathtub-antique-window','17':'bathtub-teak-window',
'18':'bathroom-tub-vanity','19':'bathroom-vanity-flowers','20':'bright-bathroom-tub-shower','21':'toilet-wardrobe',
'22':'glass-rain-shower','23':'bathroom-wide-teak-door','24':'bathroom-vanity-shower','05':'coffee-tea-station',
'06':'tea-station-fridge','25':'desk-garden-window','26':'teak-desk-corner','32':'car-park'}
def trim(a):
    h,w,_=a.shape
    def dark(line): return np.percentile(line.max(axis=1),97)<45
    t=b=l=r=0
    while t<h//4 and dark(a[t]): t+=1
    while b<h//4 and dark(a[h-1-b]): b+=1
    while l<w//4 and dark(a[:,l]): l+=1
    while r<w//4 and dark(a[:,w-1-r]): r+=1
    return t,b,l,r
out={}
for k,slug in names.items():
    im=Image.open('_work-antique/%s.png'%k).convert('RGB'); a=np.asarray(im)
    t,b,l,r=trim(a); m=6
    box=(l+m,t+m,im.width-r-m,im.height-b-m)
    c=im.crop(box); w,h=c.size
    ar=3/2 if w>=h else 2/3
    if w/h>ar: nw=round(h*ar); x=(w-nw)//2; c=c.crop((x,0,x+nw,h))
    else: nh=round(w/ar); y=(h-nh)//2; c=c.crop((0,y,w,y+nh))
    land=ar>1
    big=(1600,1067) if land else (790,1185)
    small=(800,533) if land else (480,720)
    base='balinese-villa-%s-tresna-bali-ubud'%slug
    res=[]
    for (W,H),q in ((big,82),(small,80)):
        W=min(W,c.width); H=round(W/ar)
        o=c.resize((W,H),Image.LANCZOS)
        fn='images/antique-cabin/%s-%dw.webp'%(base,W)
        o.save(fn,'WEBP',quality=q,method=6); res.append((fn.split('/')[-1],W,H))
    out[k]={'trim':(t,b,l,r),'src':im.size,'crop':c.size,'files':res}
    print(k,im.size,(t,b,l,r),'->',res[0][1:],res[1][1:])
json.dump(out,open('_work-antique/out.json','w'))
