
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import quote
import json
import urllib.request

class YouTubeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/recherche"):
            url = "https://www.youtube.com/results?search_query=" + quote("football live officiel")

            data = {
                "message": "Recherche YouTube",
                "url": url
            }

            resultat = json.dumps(data).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(resultat)))
            self.end_headers()
            self.wfile.write(resultat)
        else:
            self.send_response(404)
            self.end_headers()

print("FOOTZONE LIVE est prêt !")
HTTPServer(("localhost", 8001), YouTubeHandler).serve_forever()
