# ED Tech Question Solver Platform

A comprehensive educational platform that allows users to search for solutions to questions through images or text input. Supports multi-language questions (Hindi, English, etc.) and provides solutions from the internet along with YouTube tutorial videos.

## 🏗️ Architecture

```
User Input (Image/Text) 
    ↓
OCR Extraction (EasyOCR)
    ↓
Text Cleaning & Normalization
    ↓
Language Detection & Translation
    ↓
Query Generation (3 variants)
    ↓
Bing/SerpAPI Search
    ↓
Top 5 Results Filtering
    ↓
Web Scraping (BeautifulSoup)
    ↓
Content Parsing & Extraction
    ↓
Confidence Score Calculation
    ↓
YouTube Concept Videos
    ↓
Return Results to Frontend
```

## 📁 Project Structure

```
ED Tech/
├── backend/                    # Django Backend
│   ├── edtech_project/         # Django project settings
│   │   ├── settings.py         # Configuration
│   │   ├── urls.py             # Main URL routing
│   │   └── wsgi.py
│   ├── question_solver/        # Main app
│   │   ├── services/           # Business logic services
│   │   │   ├── ocr_service.py          # OCR extraction
│   │   │   ├── text_processing.py     # Text cleaning & translation
│   │   │   ├── search_service.py      # Bing/SerpAPI integration
│   │   │   ├── web_scraper.py         # Web scraping
│   │   │   ├── confidence_service.py  # Confidence scoring
│   │   │   └── youtube_service.py     # YouTube API
│   │   ├── views.py            # API endpoints
│   │   ├── urls.py             # App URL routing
│   │   └── models.py           # Database models (if needed)
│   ├── media/                  # Uploaded images
│   ├── requirements.txt        # Python dependencies
│   ├── .env                    # Environment variables
│   └── manage.py               # Django management
│
└── frontend/                   # React Frontend
    ├── src/
    │   ├── components/         # React components
    │   │   ├── ImageUpload.js
    │   │   ├── TextInput.js
    │   │   ├── Results.js
    │   │   ├── ConfidenceBar.js
    │   │   └── YouTubeVideos.js
    │   ├── services/
    │   │   └── api.js          # API client
    │   ├── App.js              # Main app component
    │   └── index.js            # Entry point
    ├── package.json            # Node dependencies
    └── .env                    # Frontend environment variables
```

## 🚀 Features

### Backend (Django + Python)
- ✅ **Multi-language OCR** - Supports Hindi, English, and other languages using EasyOCR
- ✅ **Text Processing** - Automatic cleaning, normalization, and translation
- ✅ **Smart Search** - Generates multiple query variants for better results
- ✅ **Bing/SerpAPI Integration** - Fetches top 5 search results
- ✅ **Domain Trust Filtering** - Prioritizes educational and trusted websites
- ✅ **Web Scraping** - Extracts solution content from web pages
- ✅ **Confidence Scoring** - Calculates reliability scores based on:
  - OCR confidence (30%)
  - Search match quality (40%)
  - Domain trust score (30%)
- ✅ **YouTube Integration** - Finds relevant concept tutorial videos
- ✅ **RESTful API** - Clean, well-documented API endpoints

### Frontend (React.js)
- 📷 **Image Upload** - Drag-and-drop or click to upload question images
- ⌨️ **Text Input** - Direct text input for questions
- 🌍 **Multi-language Support** - Handles Hindi, English, and mixed languages
- 📊 **Confidence Visualization** - Visual confidence score bars
- 🔗 **Solution Links** - Top 5 trusted solution links with previews
- 🎥 **YouTube Videos** - Embedded concept explanation videos
- 📱 **Responsive Design** - Works on desktop, tablet, and mobile

## 🛠️ Technology Stack

### Backend
- **Django 5.0** - Web framework
- **Django REST Framework** - API development
- **EasyOCR** - Multi-language OCR
- **Pytesseract** - Fallback OCR
- **langdetect** - Language detection
- **deep-translator** - Translation service
- **BeautifulSoup4** - Web scraping
- **scikit-learn** - Text similarity and confidence scoring
- **requests** - HTTP client

### Frontend
- **React.js** - UI library
- **Axios** - HTTP client
- **TailwindCSS** - Styling (recommended)
- **React Dropzone** - File upload

## 📦 Installation & Setup

### Prerequisites
- Python 3.10+
- Node.js 16+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create and activate virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Configure environment variables:**
```bash
cp .env.example .env
# Edit .env and add your API keys
```

5. **Run migrations:**
```bash
python manage.py migrate
```

6. **Create superuser (optional):**
```bash
python manage.py createsuperuser
```

7. **Run development server:**
```bash
python manage.py runserver
```

Backend will be available at: `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Configure environment:**
```bash
# Create .env file
echo "REACT_APP_API_URL=http://localhost:8000/api" > .env
```

4. **Run development server:**
```bash
npm start
```

Frontend will be available at: `http://localhost:3000`

## 🔑 API Keys Required

### Bing Search API (Microsoft Azure)
1. Go to [Azure Portal](https://portal.azure.com/)
2. Create a "Bing Search v7" resource
3. Copy the API key

### SerpAPI (Google Search)
1. Sign up at [SerpAPI](https://serpapi.com/)
2. Get your API key from dashboard

### YouTube Data API v3
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a project
3. Enable "YouTube Data API v3"
4. Create credentials (API Key)

### Firecrawl (Optional)
1. Sign up at [Firecrawl](https://firecrawl.dev/)
2. Get API key

## 📡 API Endpoints

### POST `/api/solve/`
Process question from image or text

**Request (Image Upload):**
```bash
curl -X POST http://localhost:8000/api/solve/ \
  -F "image=@question.jpg" \
  -F "max_results=5"
```

**Request (Text Input):**
```bash
curl -X POST http://localhost:8000/api/solve/ \
  -H "Content-Type: application/json" \
  -d '{
    "text": "What is the derivative of x^2?",
    "max_results": 5
  }'
```

**Response:**
```json
{
  "success": true,
  "pipeline": "image",
  "extracted_text": {
    "original": "...",
    "cleaned": "...",
    "translated": "...",
    "language": "hindi"
  },
  "ocr_confidence": 87.5,
  "search_queries": ["...", "...", "..."],
  "search_results": {
    "total": 10,
    "trusted_count": 7,
    "results": [...]
  },
  "web_content": [...],
  "confidence": {
    "overall_confidence": 82.5,
    "components": {
      "ocr_confidence": 26.25,
      "match_quality": 33.0,
      "domain_trust": 23.25
    },
    "grade": "B",
    "reliability": "high"
  },
  "youtube_videos": [...],
  "metadata": {
    "processing_steps": 8,
    "image_processed": true,
    "queries_generated": 3
  }
}
```

### GET `/api/health/`
Health check endpoint

### GET `/api/status/`
Check status of all services

## 🎯 Usage Examples

### Example 1: Upload Image
```python
import requests

url = "http://localhost:8000/api/solve/"
files = {'image': open('math_question.jpg', 'rb')}
data = {'max_results': 5}

response = requests.post(url, files=files, data=data)
print(response.json())
```

### Example 2: Text Query
```python
import requests

url = "http://localhost:8000/api/solve/"
data = {
    "text": "Solve: 2x + 5 = 15",
    "max_results": 5
}

response = requests.post(url, json=data)
print(response.json())
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

## 🌟 Key Features Explained

### Confidence Scoring Algorithm
The system calculates confidence based on three factors:

1. **OCR Confidence (30%)** - How accurately the text was extracted
2. **Search Match Quality (40%)** - How well results match the query
3. **Domain Trust (30%)** - Reputation of the source websites

### Trusted Educational Domains
- Stack Overflow
- GeeksforGeeks
- Khan Academy
- Toppr, Byjus, Vedantu, Unacademy (for Indian exams)
- Math/Physics/Chemistry Stack Exchange
- And more...

## 📝 Configuration

### Backend (.env)
```env
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

BING_SEARCH_API_KEY=your-bing-key
SERP_API_KEY=your-serpapi-key
YOUTUBE_API_KEY=your-youtube-key
```

### Frontend (.env)
```env
REACT_APP_API_URL=http://localhost:8000/api
```

## 🚀 Deployment

### Backend (Django)
- Deploy to: Heroku, AWS, DigitalOcean, Railway, or Render
- Use gunicorn as WSGI server
- Set up PostgreSQL for production

### Frontend (React)
- Deploy to: Vercel, Netlify, or AWS S3 + CloudFront
- Build: `npm run build`
- Serve build folder

## 🤝 Contributing

Contributions are welcome! Please follow these steps:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

MIT License

## 👥 Authors

- Your Name

## 🙏 Acknowledgments

- EasyOCR for multi-language OCR
- Django REST Framework
- React.js community
- All open-source contributors

---

**Note:** This is an educational project. Make sure to respect API rate limits and terms of service for all third-party services used.
