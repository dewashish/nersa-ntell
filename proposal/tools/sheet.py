import sys
from PIL import Image
S=sys.argv[1]; ids=sys.argv[2:]
ims=[Image.open(S+'/prev/'+i+'.png').convert('RGB').resize((960,540)) for i in ids]
cols=2; rows=(len(ims)+1)//2
sh=Image.new('RGB',(cols*960+30, rows*540+(rows+1)*10),'#777')
for k,im in enumerate(ims): sh.paste(im,(10+(k%2)*970, 10+(k//2)*550))
sh.save(S+'/prev/sheet.png'); print(sh.size)
