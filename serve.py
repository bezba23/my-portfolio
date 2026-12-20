"""Небольшой тестовый сервер для проверки лабораторной работы по htmx.

Отдаёт статические файлы проекта и корректно принимает POST-запросы,
возвращая содержимое соответствующих HTML-заглушек из папки fragments/
(как это делал бы настоящий серверный эндпоинт).
"""

import os
import http.server
import socketserver

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = 8778

# Какие фрагменты отдавать в ответ на POST (форма → файл-заглушка)
POST_ROUTES = {
    "/fragments/new-comment.html": "fragments/new-comment.html",
    "/fragments/new-message.html": "fragments/new-message.html",
}


class HtmxHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def do_POST(self):
        path = self.path.split("?")[0]
        length = int(self.headers.get("Content-Length", 0))
        if length:
            self.rfile.read(length)  # читаем тело запроса

        target = POST_ROUTES.get(path)
        if target is None:
            self.send_error(404, "No POST route")
            return

        full = os.path.join(ROOT, target)
        try:
            with open(full, "rb") as f:
                body = f.read()
        except OSError:
            self.send_error(500, "Fragment not found")
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with socketserver.TCPServer(("127.0.0.1", PORT), HtmxHandler) as httpd:
        print(f"Serving at http://127.0.0.1:{PORT}")
        httpd.serve_forever()
