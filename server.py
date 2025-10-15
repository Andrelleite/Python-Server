import http.server
import socketserver
import json
from urllib.parse import urlparse, parse_qs

# --- Configuration ---
PORT = 8000
SERVER_IP = '0.0.0.0' # Listen on all available interfaces (needed for WSL)

class CustomHTTPHandler(http.server.SimpleHTTPRequestHandler):
    
    def do_POST(self):
        """Handle POST requests and log the body/payload."""
        
        # 1. Get the content length header (tells us how big the body is)
        content_length = int(self.headers['Content-Length'])
        
        # 2. Read the body data from the request stream
        post_data = self.rfile.read(content_length)
        
        # 3. Decode the data (assuming standard UTF-8 text or form data)
        try:
            request_body = post_data.decode('utf-8')
        except UnicodeDecodeError:
            request_body = "Error decoding body data."

        # --- LOGGING THE REQUEST BODY ---
        print("\n" + "="*40)
        print(f"✅ RECEIVED POST REQUEST from {self.client_address[0]}")
        print(f"Content-Length: {content_length}")
        print("-" * 40)
        print("REQUEST BODY:")
        print(request_body) # <--- THIS IS THE REQUEST BODY
        print("="*40)
        
        # 4. Send a minimal response back to the client (Arduino)
        self.send_response(200) # Send HTTP Status 200 OK
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b"OK received payload.")

    def do_GET(self):
        """Handle GET requests (No body expected, just logging)."""
        
        # Log the request details
        print("\n" + "="*40)
        print(f"✅ RECEIVED GET REQUEST from {self.client_address[0]}")
        print(f"Path: {self.path}")
        print("-" * 40)
        print("GET requests do not contain a body.")
        print("="*40)
        
        # Send a minimal response back to the client (Arduino)
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"<html><body><h1>GET Request OK</h1></body></html>")


# --- Server Execution ---
if __name__ == "__main__":
    # Use socketserver.TCPServer to bind to the specified IP/Port
    with socketserver.TCPServer((SERVER_IP, PORT), CustomHTTPHandler) as httpd:
        print(f"Serving HTTP on {SERVER_IP} port {PORT}...")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
            httpd.server_close()
