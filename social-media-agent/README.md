# Social Media Agent

An AI-powered reactive agent for creating and posting content across social media platforms with an integrated AI chatbot.

## Features

- **Multi-Platform Support**: LinkedIn, X (Twitter), Facebook, Instagram
- **AI Content Generation**: Powered by Anthropic Claude
- **Platform-Specific Optimization**: Content tailored for each platform
- **AI Chatbot**: Get content strategy advice and tips
- **REST API**: Easy integration with any frontend
- **Bulk Posting**: Post to multiple platforms simultaneously

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure environment:
```bash
cp .env.example .env
# Edit .env with your API keys
```

3. Run the server:
```bash
uvicorn app.main:app --reload --port 8000
```

4. Open `http://localhost:8000/docs` for API documentation

## API Endpoints

### Content Generation
- `POST /api/v1/content/generate` - Generate content for multiple platforms
- `POST /api/v1/content/generate/single` - Generate for a single platform

### Posting
- `POST /api/v1/post/single` - Post to a single platform
- `POST /api/v1/post/bulk` - Post to multiple platforms

### Chatbot
- `POST /api/v1/chat/` - Chat with the AI assistant
- `GET /api/v1/chat/suggestions` - Get conversation suggestions

## Example Usage

### Generate Content
```bash
curl -X POST http://localhost:8000/api/v1/content/generate \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "The future of AI in healthcare",
    "tone": "professional",
    "platforms": ["linkedin", "twitter", "facebook"],
    "target_audience": "healthcare professionals",
    "include_hashtags": true
  }'
```

### Chat with AI
```bash
curl -X POST http://localhost:8000/api/v1/chat/ \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is the best time to post on LinkedIn?"
  }'
```

## Getting API Keys

- **Anthropic**: https://console.anthropic.com
- **LinkedIn**: https://developer.linkedin.com
- **Twitter/X**: https://developer.twitter.com
- **Facebook**: https://developers.facebook.com
- **Instagram**: https://developers.facebook.com/docs/instagram-api
