from __future__ import annotations

from datetime import datetime, timezone
from flask import Flask, jsonify, render_template, request


def create_app() -> Flask:
    app = Flask(__name__, template_folder="../templates", static_folder="../static")

    # In-memory board state for the demo; intentionally simple for interview walkthroughs.
    board = {
        "channels": [
            {
                "id": "ops-readiness",
                "name": "Ops Readiness",
                "health": 92,
                "last_updated": datetime.now(timezone.utc).isoformat(),
                "items": [
                    "Deployment rehearsal completed",
                    "Latency alert threshold tuned",
                ],
            },
            {
                "id": "simulation-sync",
                "name": "Simulation Sync",
                "health": 88,
                "last_updated": datetime.now(timezone.utc).isoformat(),
                "items": [
                    "Asset state replication validated",
                    "Scenario playback benchmark captured",
                ],
            },
        ]
    }

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/health")
    def health():
        return jsonify({"status": "ok", "service": "improbable-signal-collab-poc"})

    @app.get("/api/channels")
    def list_channels():
        return jsonify(board)

    @app.post("/api/channels/<channel_id>/items")
    def add_channel_item(channel_id: str):
        payload = request.get_json(silent=True) or {}
        text = (payload.get("text") or "").strip()
        if not text:
            return jsonify({"error": "text is required"}), 400

        channel = next((c for c in board["channels"] if c["id"] == channel_id), None)
        if channel is None:
            return jsonify({"error": "channel not found"}), 404

        channel["items"].append(text)
        channel["last_updated"] = datetime.now(timezone.utc).isoformat()
        return jsonify({"ok": True, "channel": channel})

    return app
