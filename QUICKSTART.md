# 🚀 Quick Start Guide

## Prerequisites
- Python 3.10+
- Node.js 16+
- API Keys (Bing Search, YouTube, SerpAPI)

## Backend Setup (5 minutes)

1. **Open Terminal and navigate to backend:**
```bash
cd "/Users/vishaljha/Desktop/ED Tech/backend"
```

2. **Activate virtual environment:**
```bash
source venv/bin/activate
```

3. **Configure API Keys:**
Edit the `.env` file and add your API keys:
```bash
nano .env
```

Add:
```
BING_SEARCH_API_KEY=your_bing_api_key_here
SERP_API_KEY=your_serpapi_key_here
YOUTUBE_API_KEY=your_youtube_api_key_here
```

4. **Run migrations:**
```bash
python manage.py migrate
```

5. **Start Django server:**
```bash
python manage.py runserver
```

✅ Backend running at: http://localhost:8000

## Frontend Setup (3 minutes)

1. **Open new terminal tab and navigate to frontend:**
```bash
cd "/Users/vishaljha/Desktop/ED Tech/frontend"
```

2. **Start React development server:**
```bash
npm start
```

✅ Frontend running at: http://localhost:3000

## Test the Application

1. Open browser: http://localhost:3000
2. Choose "Image Upload" or "Text Input"
3. Upload a question image or type a question
4. Click "Solve Question"
5. View results with confidence scores and YouTube videos!

## Getting API Keys

### Bing Search API
1. Go to: https://portal.azure.com
2. Create "Bing Search v7" resource
3. Copy API key

### SerpAPI (Alternative)
1. Sign up: https://serpapi.com
2. Get API key from dashboard

### YouTube Data API
1. Go to: https://console.cloud.google.com
2. Create project
3. Enable "YouTube Data API v3"
4. Create API key

## Testing Without API Keys

The system will work with mock data if API keys are not configured. This is useful for testing the UI and basic functionality.

## API Endpoints

- `POST /api/solve/` - Solve question (image or text)
- `GET /api/health/` - Health check
- `GET /api/status/` - Service status

## Example API Call

```bash
curl -X POST http://localhost:8000/api/solve/ \
  -F "image=@question.jpg" \
  -F "max_results=5"
```

## Troubleshooting

### Port already in use
```bash
# Kill process on port 8000
lsof -ti:8000 | xargs kill -9

# Or use different port
python manage.py runserver 8001
```

### Module not found
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

### React not starting
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

## Project Structure

```
ED Tech/
├── backend/              # Django API
│   ├── question_solver/  # Main app
│   │   ├── services/     # Business logic
│   │   ├── views.py      # API endpoints
│   │   └── urls.py       # Routing
│   ├── manage.py
│   └── requirements.txt
│
└── frontend/             # React UI
    ├── src/
    │   ├── components/   # UI components
    │   ├── services/     # API client
    │   └── App.js
    └── package.json
```

## Features Implemented

✅ Multi-language OCR (Hindi, English)
✅ Text cleaning & translation
✅ Smart search with Bing/SerpAPI
✅ Web scraping
✅ Confidence scoring
✅ YouTube integration
✅ React frontend with image upload
✅ Text input mode
✅ Results visualization
✅ Responsive design

## Next Steps

1. Add your API keys to `.env`
2. Test with sample questions
3. Customize styling in CSS files
4. Deploy to production (Heroku/Vercel)

## Support

For issues or questions, check the README.md or create an issue.

Happy coding! 🎉
