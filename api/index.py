import os
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
BACKEND_DIR = os.path.join(ROOT_DIR, "Backend")

if BACKEND_DIR not in sys.path:
    sys.path.insert(0, BACKEND_DIR)

from app.main import app


@app.middleware("http")
async def strip_vercel_api_prefix(request, call_next):
    path = request.scope.get("path", "")

    for prefix in ("/backend-api", "/api"):
        if path == prefix:
            request.scope["path"] = "/"
            request.scope["raw_path"] = b"/"
            break
        if path.startswith(prefix + "/"):
            stripped_path = path[len(prefix):]
            request.scope["path"] = stripped_path
            request.scope["raw_path"] = stripped_path.encode("utf-8")
            break

    return await call_next(request)
