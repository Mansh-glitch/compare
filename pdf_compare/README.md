# Pdf_Compare

A professional PDF document comparison tool built with Flask and React.

## Features

- Compare two PDF documents
- Identify added, deleted, and moved content
- Generate downloadable comparison reports
- Dark mode support
- Mobile-responsive design

## Quick Start

### Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

### Frontend Setup
```bash
cd frontend
# Open index.html in browser or use live server
python -m http.server 3000
```

## API Endpoints

- `GET /` - API status
- `POST /api/compare` - Compare two PDF files
- `GET /api/health` - Health check
- `GET /api/version` - API version

## Project Structure

```
pdf_compare/
├── backend/           # Flask API
│   ├── app/          # Application code
│   ├── config.py     # Configuration
│   └── run.py        # Entry point
└── frontend/         # React UI
    ├── src/          # Source code
    └── index.html    # Main HTML file
```

## Next Steps

1. Copy your `compare.py` to `backend/app/core/comparator.py`
2. Copy the React code from the artifact to `frontend/src/App.js`
3. Copy the CSS styles to `frontend/src/styles/main.css`
4. Test the complete application

## Deployment

- Backend: Deploy to Heroku, Railway, or DigitalOcean
- Frontend: Deploy to Netlify, Vercel, or GitHub Pages

## License

MIT License
