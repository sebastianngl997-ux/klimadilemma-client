# Bringt die Rohbilder in Spielform: 768x64, Länge entlang der Kante, Zeile 0 = Plateaukante.
import sys
from PIL import Image
raw,kind,out=sys.argv[1],sys.argv[2],sys.argv[3]
im=Image.open(raw).convert('RGBA')
if kind=='s':pass                                       # oben Kante, unten Fuß
elif kind=='n':pass                                    # oben Kante, unten Plateau
elif kind=='e':im=im.transpose(Image.ROTATE_270)         # links Plateau -> Zeile 0
else:im=im.transpose(Image.ROTATE_90)                    # rechts Plateau -> Zeile 0
im.resize((768,64),Image.LANCZOS).save(out)
