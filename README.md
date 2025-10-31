# PDF to Text API

Minimal FastAPI service that extracts plain text from PDF files using PyMuPDF.

## Quick Start

```bash
# Build and run with Docker
docker build -t pdf-to-text-server .
docker run -d -p 8000:8000 pdf-to-text-server
```

## API Reference

### Extract Text from PDF

**Endpoint:** `POST /extract`

**Request:**
- Content-Type: `multipart/form-data`
- Field name: `file`
- File type: PDF

**Response:**
- Content-Type: `text/plain; charset=utf-8`
- Body: Plain text extracted from PDF, pages separated by `\n\n`

**Example:**

```bash
curl -X POST http://localhost:8000/extract \
  -F "file=@document.pdf"
```

**Success Response (200):**
```
Page 1 content here


Page 2 content here


Page 3 content here
```

**Error Responses:**
- `400` - Empty file: `{"detail":"Empty file upload"}`
- `400` - Invalid PDF: `{"detail":"Invalid PDF file"}`

## Specifications

- **Port:** 8000
- **Image Size:** ~294MB
- **Memory Usage:** ~46MB idle
- **Startup Time:** <150ms
- **Base Image:** python:3.12-slim
