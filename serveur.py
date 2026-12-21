
import json
import os
import urllib.request
import urllib.error
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

API_KEY = os.environ.get("FOOTBALL_DATA_TOKEN", "")
PORT = int(os.environ.get("PORT", 8000))


class FootzoneHandler(SimpleHTTPRequestHandler):

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/matches":
            self.get_data(parsed.query, "matches")

        elif parsed.path == "/api/standings":
            self.get_data(parsed.query, "standings")

        else:
            super().do_GET()

    def get_data(self, query, endpoint):
        if not API_KEY:
            self.send_json(400, {"error": "Clé API manquante."})
            return

        params = parse_qs(query)
        competition = params.get("competition", ["FL1"])[0]

        allowed = ["FL1", "CL", "PL", "BL1", "PD", "SA"]

        if competition not in allowed:
            self.send_json(400, {"error": "Compétition non autorisée."})
            return

        url = (
            "https://api.football-data.org/v4/competitions/"
            + competition + "/" + endpoint
        )

        request = urllib.request.Request(
            url,
            headers={"X-Auth-Token": API_KEY}
        )

        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                data = json.loads(response.read().decode("utf-8"))

            self.send_json(200, data)

        except urllib.error.HTTPError as error:
            self.send_json(error.code, {
                "error": "Erreur API football-data.org."
            })

        except Exception as error:
            print("Erreur API :", error)
            self.send_json(500, {
                "error": "Impossible de charger les données."
            })

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header(
            "Content-Type",
            "application/json; charset=utf-8"
        )
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


print("FOOTZONE démarre...")
print("Port utilisé :", PORT)

server = ThreadingHTTPServer(("0.0.0.0", PORT), FootzoneHandler)
server.serve_forever()
