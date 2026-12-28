import json, os, uuid
from pathlib import Path
from datetime import datetime, timezone
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

DATA = Path(os.getenv("INDITUBE_DATA", "/data"))
DATA.mkdir(parents=True, exist_ok=True)
MAX_BYTES = int(os.getenv("MAX_UPLOAD_BYTES", str(1024 * 1024 * 1024)))
ALLOWED = {".mp4", ".mov", ".m4v", ".webm", ".mkv", ".3gp"}

app = FastAPI(title="Inditube API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["GET", "POST"], allow_headers=["*"])

def metadata(video_id):
    return DATA / f"{video_id}.json"

@app.get("/health")
def health():
    return {"status": "ok", "service": "Inditube"}

@app.get("/api/videos")
def list_videos():
    result = []
    for meta in DATA.glob("*.json"):
        try:
            item = json.loads(meta.read_text("utf-8"))
            path = DATA / item["stored_name"]
            if path.exists():
                item["size"] = path.stat().st_size
                result.append(item)
        except Exception:
            continue
    return sorted(result, key=lambda x: x.get("created_at", ""), reverse=True)

@app.post("/api/upload")
async def upload(file: UploadFile = File(...)):
    original = Path(file.filename or "video.mp4").name
    suffix = Path(original).suffix.lower()
    if suffix not in ALLOWED:
        raise HTTPException(415, "Unsupported video format. Use MP4, MOV, M4V, WEBM, MKV or 3GP.")
    video_id = uuid.uuid4().hex
    stored = f"{video_id}{suffix}"
    target = DATA / stored
    size = 0
    try:
        with target.open("wb") as out:
            while True:
                chunk = await file.read(1024 * 1024)
                if not chunk:
                    break
                size += len(chunk)
                if size > MAX_BYTES:
                    raise HTTPException(413, "Upload exceeds configured size limit.")
                out.write(chunk)
    except Exception:
        target.unlink(missing_ok=True)
        raise
    finally:
        await file.close()
    item = {
        "id": video_id, "title": Path(original).stem[:120] or "Untitled",
        "filename": original[:255], "stored_name": stored,
        "created_at": datetime.now(timezone.utc).isoformat(), "size": size
    }
    metadata(video_id).write_text(json.dumps(item, ensure_ascii=False), "utf-8")
    return item

@app.get("/media/{video_id}")
def stream(video_id: str):
    meta = metadata(video_id)
    if not meta.exists():
        raise HTTPException(404, "Video not found")
    item = json.loads(meta.read_text("utf-8"))
    path = DATA / item["stored_name"]
    if not path.exists():
        raise HTTPException(404, "Video file missing")
    suffix = path.suffix.lower()
    mime = {".mp4":"video/mp4", ".mov":"video/quicktime", ".webm":"video/webm", ".mkv":"video/x-matroska", ".3gp":"video/3gpp"}.get(suffix, "application/octet-stream")
    return FileResponse(path, media_type=mime, filename=item["filename"])

@app.get("/api/videos/{video_id}/download")
def download(video_id: str):
    meta = metadata(video_id)
    if not meta.exists():
        raise HTTPException(404, "Video not found")
    item = json.loads(meta.read_text("utf-8"))
    path = DATA / item["stored_name"]
    if not path.exists():
        raise HTTPException(404, "Video file missing")
    return FileResponse(path, media_type="application/octet-stream", filename=item["filename"])
