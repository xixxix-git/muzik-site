from flask import Flask, request, render_template_string, send_file
import yt_dlp
import os

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>MP3 İndirici</title>
</head>
<body style="text-align:center; font-family: Arial;">
    <h2>🎵 Telifsiz Müzik İndirici</h2>
    <form method="POST">
        <input type="text" name="url" placeholder="YouTube linki gir" size="50" required>
        <button type="submit">İndir</button>
    </form>
    {% if filename %}
        <p><a href="/download/{{ filename }}">📥 Buraya tıkla, indir</a></p>
    {% endif %}
</body>
</html>
"""

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    filename = None
    if request.method == "POST":
        url = request.form.get("url")
        if url:
            ydl_opts = {
                'format': 'bestaudio/best',
                'outtmpl': f'{DOWNLOAD_DIR}/%(title)s.%(ext)s',
                'postprocessors': [{
                    'key': 'FFmpegExtractAudio',
                    'preferredcodec': 'mp3',
                    'preferredquality': '192',
                }],
            }
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                filename = f"{info['title']}.mp3"
    return render_template_string(HTML, filename=filename)

@app.route("/download/<path:filename>")
def download(filename):
    path = os.path.join(DOWNLOAD_DIR, filename)
    return send_file(path, as_attachment=True)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
