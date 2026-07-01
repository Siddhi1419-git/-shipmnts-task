from flask import Blueprint

document_bp = Blueprint("documents", __name__, url_prefix="/documents")

@document_bp.route("/", methods=["GET"])
def list_documents():
    return {"documents": [], "message": "list endpoint working"}, 200