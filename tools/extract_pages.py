"""Step 1a: save every page's original JPEG + the hidden (vFlat) text with word boxes in JPEG pixels. Resumable."""
import pymupdf,json,os,sys
PDF="C:/Users/ppriy/Downloads/parthiv study book 1.pdf"
d=pymupdf.open(PDF)
for i in range(len(d)):
    n=i+1;jp=f"raw/jpg/{n:03d}.jpg";js=f"raw/vflat/{n:03d}.json"
    if os.path.exists(jp) and os.path.exists(js):continue
    pg=d[i];im=pg.get_images(full=True)
    xref=im[0][0];info=d.extract_image(xref);open(jp,'wb').write(info['image'])
    W,H=info['width'],info['height'];sx=W/pg.rect.width;sy=H/pg.rect.height
    # PDF page may be rotated/cropped; check the image's rect on the page
    r=pg.get_image_rects(xref)[0]
    ws=[]
    for b in pg.get_text('words'):
        x0=(b[0]-r.x0)/r.width*W;y0=(b[1]-r.y0)/r.height*H;x1=(b[2]-r.x0)/r.width*W;y1=(b[3]-r.y0)/r.height*H
        ws.append([b[4],round(x0),round(y0),round(x1-x0),round(y1-y0),b[5],b[6],b[7]])
    json.dump({"pdf_page":n,"w":W,"h":H,"rect":[r.x0,r.y0,r.x1,r.y1],"rot":pg.rotation,"words":ws},open(js,'w',encoding='utf8'),ensure_ascii=False)
    if n%50==0:print(n,flush=True)
print('done')
