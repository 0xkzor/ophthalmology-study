import cv2,sys
n=int(sys.argv[1]);pdf=n+3
im=cv2.imread(f'raw/jpg/{pdf:03d}.jpg');c=im[330:3950,100:2800];c=cv2.resize(c,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)
cv2.imwrite('C:/Users/ppriy/AppData/Local/Temp/claude/s/141855224592/scratchpad/book2/crops/ip.jpg',c,[cv2.IMWRITE_JPEG_QUALITY,90])
