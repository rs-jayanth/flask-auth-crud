import logging
import os
from functools import wraps

import jwt
from dotenv import load_dotenv
from flask import jsonify, request

from utils.storage import load_json

logger = logging.getLogger(__name__)

load_dotenv()
SECRET = os.environ.get("JWT_SECRET", "dev_secret")

USERS_FILE = "data/users.json"
SESSION_FILE = "data/sessions.json"


def auth_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        auth_header = request.headers.get("Authorization", "")
        if not auth_header.startswith("Bearer "):
            return jsonify({"error": "Authorization token missing"}), 401

        token = auth_header.split()[-1]
        try:
            payload = jwt.decode(token, SECRET, algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "Authorization token Expired"}), 401
        except jwt.InvalidTokenError:
            logger.error("Provided token is invalid")
            return jsonify({"error": "Invalid token"}), 401

        sessions = load_json(SESSION_FILE)
        if not any(
            session["token"] == token and session["user_id"] == payload["user_id"]
            for session in sessions
        ):
            return jsonify({"error": "Token not active"}), 401

        request.user_id = payload["user_id"]

        return f(*args, **kwargs)

    return wrapper
