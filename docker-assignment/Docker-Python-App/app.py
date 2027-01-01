from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        html = """
        <html>
            <head>
                <title>My Docker Application</title>
            </head>
            <body>
                <h1>Hello from Docker!</h1>
                <p>This is my first custom Docker application.</p>
                <p>Created using Python and Docker.</p>
            </body>
        </html>
        """

        self.wfile.write(html.encode())


server = HTTPServer(("0.0.0.0", 8000), MyHandler)

print("Server running on port 8000...")

server.serve_forever()