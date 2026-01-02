# X (Twitter) API Reference

## Getting API Credentials

To use the posting functionality, you need X API credentials.

### Steps to Get Credentials:

1. **Apply for Developer Account**
   - Go to https://developer.twitter.com/
   - Sign up for a developer account
   - Complete the application process

2. **Create an App**
   - Navigate to the Developer Portal
   - Create a new App
   - Note down the following:
     - API Key (Consumer Key)
     - API Secret (Consumer Secret)

3. **Generate Access Tokens**
   - In your App settings
   - Generate Access Token and Secret
   - Note down:
     - Access Token
     - Access Secret

### Setting Up Credentials

**Option 1: Environment Variables (Recommended)**
```bash
export X_API_KEY="your_api_key_here"
export X_API_SECRET="your_api_secret_here"
export X_ACCESS_TOKEN="your_access_token_here"
export X_ACCESS_SECRET="your_access_secret_here"
```

**Option 2: Pass as Arguments**
```python
from scripts.post_to_x import post_to_x

result = post_to_x(
    content="Your tweet content",
    api_key="your_api_key",
    api_secret="your_api_secret",
    access_token="your_access_token",
    access_secret="your_access_secret"
)
```

## API Limitations

### Rate Limits (Free Tier)
- **Posts per day:** ~50 tweets
- **Posts per 3 hours:** ~15 tweets
- **Character limit:** 280 characters (single tweet)
- **Thread tweets:** No strict limit, but rate limits apply

### Elevated Access Benefits
- Higher rate limits
- Access to more endpoints
- Real-time data access

## Using the Post Script

### Single Tweet
```bash
# Create post file
echo "Just discovered an amazing insight about AI! 🤖 #ArtificialIntelligence" > post.txt

# Post to X
python scripts/post_to_x.py post.txt
```

### Thread
```bash
# Create thread file (separate tweets with ---)
cat > thread.txt << EOF
1/ Let me share some insights about AI safety I learned today 🧵

---

2/ The key challenge isn't making AI powerful, but making it aligned with human values.

---

3/ This requires both technical solutions and thoughtful governance frameworks.

---

4/ What are your thoughts on this? Let's discuss! 💬
EOF

# Post thread
python scripts/post_to_x.py thread.txt
```

## Tweepy Library Reference

This skill uses the `tweepy` library for X API interaction.

### Installation
```bash
pip install tweepy --break-system-packages
```

### Basic Usage
```python
import tweepy

# Authentication
auth = tweepy.OAuthHandler(api_key, api_secret)
auth.set_access_token(access_token, access_secret)
api = tweepy.API(auth)

# Post a tweet
tweet = api.update_status("Hello, X!")

# Post a reply (for threads)
reply = api.update_status(
    status="This is a reply",
    in_reply_to_status_id=tweet.id,
    auto_populate_reply_metadata=True
)
```

## Troubleshooting

### Error: "Read-only application cannot POST"
**Solution:** In your App settings, change permissions to "Read and Write"

### Error: "401 Unauthorized"
**Solution:** Check your credentials are correct and have the right permissions

### Error: "403 Forbidden"
**Solution:** Your app may not have elevated access. Apply for elevated access in Developer Portal

### Error: "429 Too Many Requests"
**Solution:** You've hit rate limits. Wait before trying again

## Best Practices

### Security
- Never commit credentials to version control
- Use environment variables
- Rotate credentials periodically
- Monitor API usage

### Content
- Respect X's terms of service
- Don't spam or automate excessively
- Add value to conversations
- Be transparent about automation when appropriate

### Rate Management
- Track your daily post count
- Space out automated posts
- Implement exponential backoff on errors
- Cache results to minimize API calls
