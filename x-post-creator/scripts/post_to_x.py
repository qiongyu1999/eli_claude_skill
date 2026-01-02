#!/usr/bin/env python3
"""
Post to X (Twitter) using the API
Requires tweepy library and API credentials
"""

import os
import sys

def post_to_x(content, api_key=None, api_secret=None, access_token=None, access_secret=None):
    """
    Post content to X/Twitter
    
    Args:
        content: String or list of strings (for threads)
        api_key: X API key (or set X_API_KEY env var)
        api_secret: X API secret (or set X_API_SECRET env var)
        access_token: X access token (or set X_ACCESS_TOKEN env var)
        access_secret: X access secret (or set X_ACCESS_SECRET env var)
    
    Returns:
        dict: Response with post URL and status
    """
    try:
        import tweepy
    except ImportError:
        return {
            "success": False,
            "error": "tweepy not installed. Run: pip install tweepy --break-system-packages"
        }
    
    # Get credentials from arguments or environment
    api_key = api_key or os.getenv('X_API_KEY')
    api_secret = api_secret or os.getenv('X_API_SECRET')
    access_token = access_token or os.getenv('X_ACCESS_TOKEN')
    access_secret = access_secret or os.getenv('X_ACCESS_SECRET')
    
    if not all([api_key, api_secret, access_token, access_secret]):
        return {
            "success": False,
            "error": "Missing API credentials. Provide as arguments or set environment variables:\n"
                    "X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET"
        }
    
    try:
        # Authenticate
        auth = tweepy.OAuthHandler(api_key, api_secret)
        auth.set_access_token(access_token, access_secret)
        api = tweepy.API(auth)
        
        # Verify credentials
        api.verify_credentials()
        
        # Post content
        if isinstance(content, list):
            # Thread posting
            tweets = []
            previous_tweet = None
            
            for i, tweet_text in enumerate(content):
                if previous_tweet:
                    tweet = api.update_status(
                        status=tweet_text,
                        in_reply_to_status_id=previous_tweet.id,
                        auto_populate_reply_metadata=True
                    )
                else:
                    tweet = api.update_status(status=tweet_text)
                
                tweets.append(tweet)
                previous_tweet = tweet
            
            return {
                "success": True,
                "type": "thread",
                "tweet_count": len(tweets),
                "first_tweet_url": f"https://x.com/{tweets[0].user.screen_name}/status/{tweets[0].id}",
                "tweet_ids": [t.id for t in tweets]
            }
        else:
            # Single post
            tweet = api.update_status(status=content)
            
            return {
                "success": True,
                "type": "single",
                "tweet_url": f"https://x.com/{tweet.user.screen_name}/status/{tweet.id}",
                "tweet_id": tweet.id
            }
            
    except tweepy.TweepyException as e:
        return {
            "success": False,
            "error": f"Twitter API error: {str(e)}"
        }
    except Exception as e:
        return {
            "success": False,
            "error": f"Unexpected error: {str(e)}"
        }


def main():
    """Command line interface"""
    if len(sys.argv) < 2:
        print("Usage: python post_to_x.py <content_file>")
        print("\nContent file should contain:")
        print("  - Single line for a single tweet")
        print("  - Multiple lines (separated by ---) for a thread")
        print("\nAPI credentials from environment variables or provide as arguments")
        sys.exit(1)
    
    # Read content from file
    content_file = sys.argv[1]
    with open(content_file, 'r', encoding='utf-8') as f:
        content_text = f.read().strip()
    
    # Check if it's a thread (contains ---)
    if '---' in content_text:
        content = [t.strip() for t in content_text.split('---') if t.strip()]
    else:
        content = content_text
    
    # Post
    result = post_to_x(content)
    
    if result['success']:
        print("✅ Posted successfully!")
        if result['type'] == 'thread':
            print(f"📝 Thread with {result['tweet_count']} tweets")
            print(f"🔗 First tweet: {result['first_tweet_url']}")
        else:
            print(f"🔗 Tweet URL: {result['tweet_url']}")
    else:
        print(f"❌ Error: {result['error']}")
        sys.exit(1)


if __name__ == '__main__':
    main()
