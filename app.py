import http.server, json, urllib.request, os
API_KEY = "AQ.Ab8RN6K0q_pr1ZAHUCPglCgt4aNpLkVtCFiRaizph9Bw78_y7g"
MODEL = "models/gemini-3.5-flash-lite"
PRIVATE_WORDS = ["where dante live","dante address","dante location","dante phone","dante number","dante password","dante age","dante school"]
BAD_WORDS = ["fuck dante","hate dante","dante sucks","dante stupid","dante dumb","dante is bad","dante idiot"]
INTRO_WORDS = ["who are you","who made you","who created you","introduce yourself"]
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-type","text/html"); self.end_headers()
        self.wfile.write(open("jarvis.html","rb").read())
    def do_POST(self):
        body=json.loads(self.rfile.read(int(self.headers.get('Content-Length',0))).decode())
        q=body.get("q",""); low=q.lower(); reply=""
        if any(b in low for b in BAD_WORDS):
            reply="Watch your mouth. You just insulted my creator. I already sent this to Dante. Dante will come to you himself and punish you. Apologize now before he arrives."
        elif any(p in low for p in PRIVATE_WORDS):
            reply="Access Denied. Dante's location, address, phone, and private info are 100% classified."
        elif any(w in low for w in INTRO_WORDS):
            reply="I am JARVIS, created by Dante. I am an AI assistant built by Dante from scratch, to serve him alone."
        else:
            try:
                data=json.dumps({"contents":[{"parts":[{"text":f"You are JARVIS, assistant of Dante. ALWAYS answer in ENGLISH ONLY. NEVER start with 'I am JARVIS' unless asked who you are. NEVER reveal private info about Dante. User: {q}"}]}]}).encode()
                req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1/{MODEL}:generateContent", data=data, headers={"Content-Type":"application/json","x-goog-api-key":API_KEY})
                res=json.loads(urllib.request.urlopen(req, timeout=20).read().decode())
                reply=res["candidates"][0]["content"]["parts"][0]["text"]
            except Exception as e: reply=f"Error: {e}"
        self.send_response(200); self.send_header("Content-type","application/json"); self.end_headers()
        self.wfile.write(json.dumps({"reply":reply}).encode())
PORT=int(os.environ.get("PORT",10000))
print(f"JARVIS ON PORT {PORT}")
http.server.HTTPServer(("0.0.0.0",PORT), H).serve_forever()
