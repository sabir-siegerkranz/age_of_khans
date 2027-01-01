import sys; from PIL import Image   # лист серых проб: list_ser.py out.png id…
L=sys.argv[2:]; im=Image.new('RGB',(288*len(L),360))
for i,x in enumerate(L): im.paste(Image.open(f'ws/out/{x}_ser.png'),(288*i,0))
im.save(sys.argv[1])
