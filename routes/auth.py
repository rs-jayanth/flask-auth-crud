import logging
import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from dotenv import load_dotenv
from flask import Blueprint, jsonify, request

from utils.storage import load_json, save_json

logger = logging.getLogger(__name__)

load_dotenv()
SECRET = os.environ.get("JWT_SECRET", "dev_secret")
USERS_FILE = "data/users.json"
SESSION_FILE = "data/sessions.json"

auth_bp = Blueprint("auth_bp", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json
    username = data["username"]
    user_pwd = data["password"]

    if not username or not user_pwd:
        return jsonify({"error": "Username and password are required"}), 400

    users = load_json(USERS_FILE)
    if any(user["username"] == username for user in users):
        logger.error("User already exists")
        return jsonify({"error": "User Exists"}), 400

    hashed = bcrypt.hashpw(user_pwd.encode(), bcrypt.gensalt())
    new_user = {"id": len(users) + 1, "username": username, "password": hashed.decode()}
    users.append(new_user)
    save_json(USERS_FILE, users)

    return jsonify({"message": "User registered"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json
    users = load_json(USERS_FILE)
    user = next((usr for usr in users if usr["username"] == data["username"]), None)
    if not user or not bcrypt.checkpw(
        data["password"].encode(), user["password"].encode()
    ):
        logger.error("Invalid credentials")
        return jsonify({"error": "Invalid credentials"}), 401
    token = jwt.encode(
        {"user_id": user["id"], "exp": datetime.now(timezone.utc) + timedelta(hours=2)},
        SECRET,
        algorithm="HS256",
    )

    sessions = load_json(SESSION_FILE)
    sessions = [session for session in sessions if session["user_id"] != user["id"]]
    sessions.append({"user_id": user["id"], "token": token})
    save_json(SESSION_FILE, sessions)

    return jsonify({"token": token})


@auth_bp.route("/logout", methods=["POST"])
def logout():
    auth_header = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return jsonify({"error": "Authorization token missing"}), 401

    token = auth_header.split()[-1]
    sessions = load_json(SESSION_FILE)

    session_to_delete = next(
        (session for session in sessions if session["token"] == token), None
    )
    if not session_to_delete:
        return jsonify({"Message": "User not logged in"}), 400

    sessions = [session for session in sessions if session != session_to_delete]
    save_json(SESSION_FILE, sessions)

    return jsonify({"message": "Logged out"})
