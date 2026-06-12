import yt_dlp
import os
import sys

# Función para mostrar progreso de descarga (GitHub Copilot)
def progress_hook(d):
    
    # Solo mostrar progreso durante la descarga
    if d['status'] == 'downloading':
        total = d.get('total_bytes') or d.get('total_bytes_estimate')
        downloaded = d.get('downloaded_bytes', 0)

        if total:
            percent = downloaded / total
            bar_length = 30
            filled = int(bar_length * percent)
            bar = "█" * filled + "-" * (bar_length - filled)

            sys.stdout.write(f"\r[{bar}] {percent*100:.1f}%")
            sys.stdout.flush()
            
    # Mostrar mensaje de finalización al terminar la descarga
    elif d['status'] == 'finished':
        sys.stdout.write("\r[██████████████████████████████] 100%\n")


# Función para generar un nombre de archivo único, si ya existe
def get_unique_filename(path):
    if not os.path.exists(path):
        return path

    # Si el archivo ya existe, agregar un número al final del nombre
    base, ext = os.path.splitext(path)
    counter = 1

    # Continuar incrementando el número hasta encontrar un nombre único
    while True:
        new_path = f"{base} ({counter}){ext}"
        if not os.path.exists(new_path):
            return new_path
        counter += 1


# Solicitar URL del video
url = input("Video URL: ").strip()

# Crear carpeta de descargas si no existe
os.makedirs("downloads", exist_ok=True)

# Configurar opciones de yt-dlp (GitHub Copilot)
ydl_opts = {
    "noplaylist": True,
    "outtmpl": "downloads/%(title)s.%(ext)s",
    "ffmpeg_location": "./ffmpeg",
    "quiet": True,
    "no_warnings": True,
    "progress_hooks": [progress_hook]
}

# Validar URL y obtener información del video
try:
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        title = info["title"]
except Exception:
    print("\nThe URL is not valid or the video does not exist.")
    exit()

# Mostrar opciones de formato
print("\nSelect format:")
print("1 - Video (mp4)")
print("2 - Audio (mp3)")

# Validar opción elegida
while True:
    choice = input("Option: ").strip()
    if choice in ["1", "2"]:
        break
    print("Invalid option. Please try again.")

# Si elige video, permitir elegir calidad
video_quality = None

if choice == "1":
    print("\nSelect quality:")
    print("1 - 1080p")
    print("2 - 720p")
    print("3 - 480p")
    print("4 - 360p")

    quality_choice = input("Option: ")

    qualities = {
        "1": 1080,
        "2": 720,
        "3": 480,
        "4": 360
    }

    if quality_choice not in qualities:
        print("Invalid quality.")
        exit()

    video_quality = qualities[quality_choice]

# Agregar calidad al nombre del archivo, si es video
if choice == "1":
    filename = f"{title} [{video_quality}p].mp4"
else:
    filename = f"{title}"

# Generar nombre único si ya existe
filepath = get_unique_filename(os.path.join("downloads", filename))
ydl_opts["outtmpl"] = filepath

# Preguntar al usuario si desea continuar con la descarga
print(f"\nThe following file will be downloaded:\n{filename}\n")
confirm = input("Continue? (y/n): ")

if confirm.lower() != "y":
    print("Download cancelled.")
    exit()

if choice == "1":
    # ydl_opts["format"] = "bestvideo+bestaudio/best"
    ydl_opts["format"] = f"bestvideo[ext=mp4][height<={video_quality}]+bestaudio[ext=m4a]/mp4"

elif choice == "2":
    ydl_opts["format"] = "bestaudio/best"
    ydl_opts["postprocessors"] = [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": "mp3",
        "preferredquality": "192",
    }]

print("\nStarting download...\n")

# Descargar el video/audio
with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

# Mostrar mensaje de finalización
print("\nDownload completed.")