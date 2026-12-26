import cv2,os,sys
sys.path.insert(0,'tools');from pagemap import printed
for n in range(1,661):
    p=printed(n);name=f"p{p:03d}" if p else f"pdf{n:03d}";o=f"pages/{name}.jpg"
    if os.path.exists(o):continue
    im=cv2.imread(f"raw/jpg/{n:03d}.jpg");s=1250/im.shape[1];im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);cv2.imwrite(o,im,[cv2.IMWRITE_JPEG_QUALITY,72])
print('ok')
