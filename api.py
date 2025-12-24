from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/like")
def like():
    uid = request.args.get("uid")
    server = request.args.get("server_name")  # bd / sg / ind

    if not uid or not server:
        return jsonify({"status": "error", "message": "uid and server_name required"})

    # Demo response
    return jsonify({
        "status": "success",
        "message": f"✅ LIKE SENT for UID {uid} on server {server.upper()}"
    })

# Required for Vercel
def handler(request, response):
    return app(request, response)