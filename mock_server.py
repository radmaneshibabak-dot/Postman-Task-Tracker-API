"""Lokaler, zustandsloser Mock für die vier dokumentierten Testfälle."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json

collection = json.loads(Path(__file__).with_name("Task-Tracker.postman_collection.json").read_text(encoding="utf-8"))
routes = {}
for item in collection["item"]:
    request = item["request"]
    url = request["url"]
    path = "/" + "/".join(url["path"])
    for variable in url.get("variable", []):
        path = path.replace(":" + variable["key"], variable["value"])
    routes[request["method"], path] = item["response"][0]


class Mock(BaseHTTPRequestHandler):
    def respond(self):
        example = routes.get((self.command, self.path))
        if example is None:
            self.send_error(404)
            return
        self.send_response(example["code"])
        if example["code"] == 204:
            self.end_headers()
            return
        body = example["body"].encode("utf-8")
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = do_PUT = do_DELETE = respond


if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 8765), Mock) as server:
        print("Task Tracker Mock auf http://127.0.0.1:8765")
        server.serve_forever()
