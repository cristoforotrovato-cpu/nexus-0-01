import sys, numpy as np, onnxruntime as ort
from PIL import Image, ImageFilter
from rembg import remove, new_session
from scipy import ndimage
U='/root/.claude/uploads/2fd1b3f4-72b1-535b-a3a0-6a22e15e2f9c/'
M=[('e717fe6e','filo'),('da7b09a4','cassius'),('ebfc284b','ambrose'),('606cea98','lucien'),('60e9dfd9','vesper'),('30a49689','pascal'),('7ac3d9c3','zephyr')]
OUT=sys.argv[1]
ses=new_session('isnet-anime'); md=ort.InferenceSession('midas-small.onnx')
inp=md.get_inputs()[0]; print('midas input',inp.shape)
W,H=512,1024
for f,n in M:
    im=Image.open(U+f+'-image.jpg').convert('RGB')
    cut=remove(im,session=ses)            # RGBA
    a=np.asarray(cut.split()[-1]).astype(np.float32)/255
    h,w=a.shape; a[:int(h*.085),:int(w*.42)]=0   # via l'etichetta del nome
    lab,nl=ndimage.label(a>.5); 
    if nl>1:
        sz=ndimage.sum(np.ones_like(a),lab,range(1,nl+1)); keep=1+int(np.argmax(sz)); a=a*((lab==keep)|(ndimage.binary_dilation(lab==keep,iterations=6)))
    x=np.asarray(im.resize((256,256),Image.BICUBIC)).astype(np.float32)/255
    x=(x-[.485,.456,.406])/[.229,.224,.225]; x=x.transpose(2,0,1)[None].astype(np.float32)
    d=md.run(None,{inp.name:x})[0].squeeze()
    d=np.asarray(Image.fromarray(d.astype(np.float32)).resize((w,h),Image.BICUBIC))
    m=a>.5; lo,hi=np.percentile(d[m],2),np.percentile(d[m],98); dn=np.clip((d-lo)/(hi-lo+1e-6),0,1)
    dt=ndimage.distance_transform_edt(m); dt=np.sqrt(dt/ (dt.max()+1e-6))
    D=(.45*dn+.55*dt)*m; D=ndimage.gaussian_filter(D,6)
    col=im.resize((W,H),Image.LANCZOS)
    A=Image.fromarray((a*255).astype(np.uint8)).resize((W,H),Image.LANCZOS)
    Dd=Image.fromarray((np.clip(D,0,1)*255).astype(np.uint8)).resize((W,H),Image.LANCZOS)
    col.save(f'{OUT}/{n}-c.jpg',quality=82,optimize=True)
    Image.merge('RGB',(Dd,A,Image.new('L',(W,H),0))).save(f'{OUT}/{n}-d.png',optimize=True)
    # anteprima
    pv=Image.new('RGB',(W*2,H)); bg=Image.new('RGB',(W,H),(10,20,30)); pv.paste(Image.composite(col,bg,A),(0,0)); pv.paste(Dd.convert('RGB'),(W,0)); pv.resize((W,H//2)).save(f'{OUT}/../pv-{n}.jpg')
    print(n,'ok')
