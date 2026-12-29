from flask import Blueprint, jsonify, session

logout_blueprint = Blueprint("logout", __name__)

@logout_blueprint.route("/logout", methods=["POST"])
def logout():
    session.clear()

    return jsonify({"success": True})