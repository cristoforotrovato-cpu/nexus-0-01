import sys, numpy as np, onnxruntime as ort
from PIL import Image
from rembg import remove, new_session
from scipy import ndimage
# Uso: python3 prep-foto.py FOTO AGENTE CARTELLA_OLO midas-small.onnx
# Come prep.py, ma per le foto: scontorno isnet-general-use, nessuna etichetta da togliere.
src,n,OUT,MD=sys.argv[1:5]
ses=new_session('isnet-general-use'); md=ort.InferenceSession(MD); inp=md.get_inputs()[0]
W,H=512,1024
im=Image.open(src).convert('RGB').resize((W*2,H*2),Image.LANCZOS)
a=np.asarray(remove(im,session=ses).split()[-1]).astype(np.float32)/255
lab,nl=ndimage.label(a>.5)
if nl>1:
    sz=ndimage.sum(np.ones_like(a),lab,range(1,nl+1)); k=1+int(np.argmax(sz)); a=a*((lab==k)|ndimage.binary_dilation(lab==k,iterations=6))
h,w=a.shape
x=np.asarray(im.resize((256,256),Image.BICUBIC)).astype(np.float32)/255
x=((x-[.485,.456,.406])/[.229,.224,.225]).transpose(2,0,1)[None].astype(np.float32)
d=md.run(None,{inp.name:x})[0].squeeze()
d=np.asarray(Image.fromarray(d.astype(np.float32)).resize((w,h),Image.BICUBIC))
m=a>.5; lo,hi=np.percentile(d[m],2),np.percentile(d[m],98); dn=np.clip((d-lo)/(hi-lo+1e-6),0,1)
dt=ndimage.distance_transform_edt(m); dt=np.sqrt(dt/(dt.max()+1e-6))
D=ndimage.gaussian_filter((.45*dn+.55*dt)*m,6)
col=im.resize((W,H),Image.LANCZOS)
A=Image.fromarray((a*255).astype(np.uint8)).resize((W,H),Image.LANCZOS)
Dd=Image.fromarray((np.clip(D,0,1)*255).astype(np.uint8)).resize((W,H),Image.LANCZOS)
col.save(f'{OUT}/{n}-c.jpg',quality=82,optimize=True)
Image.merge('RGB',(Dd,A,Image.new('L',(W,H),0))).save(f'{OUT}/{n}-d.png',optimize=True)
print('ok')
