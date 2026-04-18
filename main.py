from PIL import Image, ImageDraw

import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers.pil import CircleModuleDrawer, RoundedModuleDrawer
from qrcode.image.styles.colormasks import SolidFillColorMask


BRANDING_COLORS = {
    "blue": "#002035",
    "light-blue": "#327480",
    "lighter-blue": "#719c95",
    "orange": "#fb5e1b",
    "sand": "#f1ddb8",
}
LOGO_PATH = "assets/logo.png"
LOGO_WHITE_BG_PATH = "assets/logo_white_bg.png"


def _hex_to_rgb(hex_color):
    """Return (red, green, blue) for the color given as #rrggbb."""
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def main():
    qr = qrcode.QRCode(
        version=None,  # controls size - combine with qr.make(fit=True) to generate automatically
        error_correction=qrcode.ERROR_CORRECT_H,
        box_size=64,
        border=0,
    )
    qr.add_data("https://dotkine.com")
    qr.make(fit=True)

    img_qr = qr.make_image(
        image_factory=StyledPilImage,
        embedded_image_path=LOGO_WHITE_BG_PATH,
        module_drawer=CircleModuleDrawer(),
        eye_drawer=RoundedModuleDrawer(),
    )
    # qr_w, qr_h = img_qr.size

    # img_qr.convert("RGBA")

    # logo_size = qr_w // 5
    # img_logo = Image.open(LOGO_PATH).convert("RGBA")
    # img_logo = img_logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

    # position = ((qr_w - logo_size) // 2, (qr_height - logo_size) // 2)

    # img_qr.paste(img_logo, position, img_logo)

    img_qr.convert("RGBA")

    newData = []
    for item in img_qr.getdata():
        if (
            item[0] == 255
            and item[1] == 255 
            and item[2] == 255
        ):
            newData.append((255,255,255,0))
        else:
            newData.append(item)

    img_qr.putdata(newData)

    img_qr.save("qr_codes/qr.png", format="png")
    

if __name__ == "__main__":
    main()
