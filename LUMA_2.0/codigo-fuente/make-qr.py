from pathlib import Path
import qrcode,qrcode.image.svg,io,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw,ImageFont
out=Path(__file__).resolve().parent.parent/'QR';out.mkdir(parents=True,exist_ok=True)
fontpath=Path('C:/Windows/Fonts/segoeui.ttf')
def font(n):return ImageFont.truetype(str(fontpath),n)
for role,label in [('usuario','LUMA Control'),('programador','LUMA Studio')]:
 url='http://4.3.2.1/'+role
 payload='WIFI:T:nopass;S:LUMA;;' if role=='usuario' else url
 lines=['Escanea y pulsa Conectar','Si aparece, toca Iniciar sesión',url] if role=='usuario' else ['1. Conéctate a la red abierta LUMA','2. Escanea este código QR',url]
 qr=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_H,box_size=24,border=4);qr.add_data(payload);qr.make(fit=True)
 square=qr.make_image(fill_color='#132f48',back_color='white').convert('RGB');square=square.resize((990,990),Image.Resampling.NEAREST)
 image=Image.new('RGB',(1200,1430),'white');d=ImageDraw.Draw(image);d.rounded_rectangle((475,35,725,118),25,fill='#132f48');d.text((600,74),'LUMA',font=font(46),fill='white',anchor='mm');d.text((600,178),label,font=font(54),fill='#132f48',anchor='mm');image.paste(square,(105,220));d.text((600,1250),lines[0],font=font(35),fill='#132f48',anchor='mm');d.text((600,1303),lines[1],font=font(35),fill='#132f48',anchor='mm');d.text((600,1365),lines[2],font=font(32),fill='#132f48',anchor='mm');image.save(out/(label.replace(' ','-')+'.png'))
 buffer=io.BytesIO();qr.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(buffer);inner=ET.fromstring(buffer.getvalue());vb=inner.attrib['viewBox'];paths=''.join(ET.tostring(e,encoding='unicode') for e in inner)
 svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1430" viewBox="0 0 1200 1430"><rect width="1200" height="1430" fill="white"/><rect x="475" y="35" width="250" height="83" rx="25" fill="#132f48"/><g font-family="Arial,sans-serif" text-anchor="middle"><text x="600" y="91" font-size="46" fill="white">LUMA</text><text x="600" y="196" font-size="54" fill="#132f48">{label}</text></g><svg x="105" y="220" width="990" height="990" viewBox="{vb}">{paths}</svg><g font-family="Arial,sans-serif" text-anchor="middle" fill="#132f48"><text x="600" y="1262" font-size="35">{lines[0]}</text><text x="600" y="1315" font-size="35">{lines[1]}</text><text x="600" y="1377" font-size="32">{lines[2]}</text></g></svg>'''
 (out/(label.replace(' ','-')+'.svg')).write_text(svg,encoding='utf-8')
print('Generados exactamente dos destinos QR, en PNG y SVG.')
