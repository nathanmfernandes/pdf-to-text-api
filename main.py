from fastapi import FastAPI, UploadFile, HTTPException, Response
import fitz

app = FastAPI()


@app.post("/extract")
async def extract(file: UploadFile) -> Response:
    data = await file.read()
    if not data:
        raise HTTPException(status_code=400, detail="Empty file upload")

    try:
        doc = fitz.open(stream=data, filetype="pdf")
    except Exception as exc:  # PyMuPDF raises generic exceptions on malformed PDFs
        raise HTTPException(status_code=400, detail="Invalid PDF file") from exc

    try:
        pages = []
        for page in doc:
            pages.append(page.get_text("text"))
        text_output = "\n\n".join(pages)
    finally:
        doc.close()

    return Response(content=text_output, media_type="text/plain; charset=utf-8")
