#import spotipy
#from spotipy.oauth2 import SpotifyClientCredentials
import qrcode
import os
import shutil
from PIL import Image, ImageDraw, ImageFont
import os
from spotipy import Spotify
from spotipy.oauth2 import SpotifyOAuth
from fpdf import FPDF
from data import analyze_playlist# Deine Liste mit Spotify-Links (oder anderen Links)
# links = {
#     "https://open.spotify.com/intl-de/track/2wBnZdVWa5jVpvYRfGU7rP?si=0021c2775cb044f3":"Marry on a cross",
#     "https://open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "hbttps://open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "htctps://open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "httdps://open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "httpes://open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "httpsf://open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https:g//open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https:/h/open.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://iopen.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://ojpen.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://opken.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://opeln.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://openm.spotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://open.nspotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://open.sopotify.com/intl-de/track/3I10tZ5MgEMo4WryCNJkZQ?si=455c54d438284293": "Major Tom",
#     "https://open.spotify.com/intl-de/track/6vJ4egoPoiPKUyohVOfVHC?si=f508ccfa9b134171": "MF"
# }

LINK = "https://open.spotify.com/playlist/2uQHYq5i6ATzaCRSuTPyEw?si=WPZxx0bDTpuEicDBuRWZ0A"

qrcode_dir = "qr_codes"
data_dir = "data_pictures"
#FORMAT /pictures_{i+1}.png" f"/qrcode_{i+1}.png"

def prepare_folder(folder_path):
    # Wenn der Ordner existiert, lösche ihn komplett
    if os.path.exists(folder_path):
        shutil.rmtree(folder_path)
        print(f"Ordner '{folder_path}' wurde geleert.")
    
    # Erstelle den Ordner frisch
    os.makedirs(folder_path)



def create_fitted_text_image(lis, i):
    file_path = f"{data_dir}/pictures_{i+1}.png"
    size = 800
    padding = 40  # Rand, damit der Text nicht direkt am Kante klebt
    img = Image.new('RGB', (size, size), color='white')
    draw = ImageDraw.Draw(img)
    
    # 1. Start-Schriftgröße (sehr groß)
    current_font_size = 150 
    font_path = "/System/Library/Fonts/Helvetica.ttc" # Windows: "arial.ttf" | macOS: "/System/Library/Fonts/Helvetica.ttc"
    text = str(lis[1])+"\n"+str(lis[2])+"\n"+str(lis[3])
    # 2. Die Schrumpf-Schleife
    while current_font_size > 10:
        try:
            font = ImageFont.truetype(font_path, current_font_size)
        except:
            font = ImageFont.load_default()
            break
            
        # Text messen
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Wenn der Text schmaler als das Bild (minus Rand) ist, aufhören
        if text_width <= (size - padding):
            break
            
        # Ansonsten Schriftgröße verringern
        current_font_size -= 5

    # 3. Zentrierung berechnen
    x = (size - text_width) / 2
    y = (size - text_height) / 2

    # 4. Zeichnen und Speichern
    draw.text((x, y), text, fill="black", font=font,align="center", spacing=10)
    img.save(file_path)
    print(f"Gespeichert: {file_path} (Schriftgröße: {current_font_size})")



def generate_qr_codes(link_list):
    prepare_folder(qrcode_dir)
    prepare_folder(data_dir)

    
    for i, link in enumerate(link_list):
        create_fitted_text_image(link,i)
        links = link[0].split('?')[0]
        qr = qrcode.QRCode(
            version=4,
            error_correction=qrcode.constants.ERROR_CORRECT_M, # Mittelstark für gute Scanbarkeit
            box_size=8,
            border=4,
        )
        qr.add_data(links)
        qr.make(fit=True)

        img = qr.make_image(fill_color="black", back_color="white")
        
        file_name = f"qrcode_{i+1}.png"
        file_path = os.path.join(qrcode_dir, file_name)
        img.save(file_path)
        print(f"Generiert: {file_path}")
        
def create_pdf(list):
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    for i in range(0, len(list), 12):
        addtemplate(pdf,i,min(i+11,len(list)-1))
    pdf.output("finalpdf.pdf")

def addtemplate(pdf,fro,to): # fro inclusive to inclusive
    z = fro
    box_size = 60
    cols = 3
    rows = 4
    margin_left = (210 - (cols * box_size)) / 2  # Ergibt 15mm
    margin_top = (297 - (rows * box_size)) / 2   # Ergibt 28.5mm
    pdf.set_draw_color(150, 150, 150)

    pdf.add_page()
    for row in range(rows):
        for col in range(cols):
            # Berechne die x und y Position für jedes Kästchen
            x_pos = margin_left + (col * box_size)
            y_pos = margin_top + (row * box_size)
            if (fro<=to):
                pdf.image(f"{data_dir}/pictures_{fro+1}.png", x=x_pos, y=y_pos, w=box_size, h=box_size)
                fro+=1
            # Zeichne das Quadrat
            pdf.rect(x_pos, y_pos, box_size, box_size)

    pdf.add_page()
    for row in range(rows):
        for col in range(cols):
            # Berechne die x und y Position für jedes Kästchen
            x_pos = margin_left + ((cols-col-1) * box_size)
            y_pos = margin_top + (row * box_size)
            if (z<=to):
                pdf.image(f"{qrcode_dir}/qrcode_{z+1}.png", x=x_pos+box_size/4, y=y_pos+box_size/4, w=box_size/2, h=box_size/2)
                z+=1
            # Zeichne das Quadrat
            pdf.rect(x_pos, y_pos, box_size, box_size)

def main():
    try:
        list = analyze_playlist(LINK,10)
        generate_qr_codes(list)
        create_pdf(list)
    except Exception:
        print("error")
    

if __name__ == "__main__":
    main()

   # generate_qr_codes(links)
