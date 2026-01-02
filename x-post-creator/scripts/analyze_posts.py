#!/usr/bin/env python3
"""
Analyze Twitter/X posts from search results
Extracts patterns, themes, and engagement insights
"""

import json
import re
from collections import Counter
from typing import List, Dict

def extract_hashtags(text: str) -> List[str]:
    """Extract hashtags from text"""
    return re.findall(r'#\w+', text)

def extract_mentions(text: str) -> List[str]:
    """Extract @mentions from text"""
    return re.findall(r'@\w+', text)

def analyze_posts(posts_data: List[Dict]) -> Dict:
    """
    Analyze a collection of posts
    
    Args:
        posts_data: List of dicts with keys: text, likes, retweets, replies
    
    Returns:
        Dict with analysis results
    """
    analysis = {
        'total_posts': len(posts_data),
        'hashtags': Counter(),
        'mentions': Counter(),
        'avg_length': 0,
        'length_distribution': {'short': 0, 'medium': 0, 'long': 0},
        'tone_indicators': {
            'questions': 0,
            'exclamations': 0,
            'urls': 0,
            'emojis': 0
        },
        'top_posts': [],
        'common_phrases': []
    }
    
    if not posts_data:
        return analysis
    
    total_length = 0
    all_words = []
    
    for post in posts_data:
        text = post.get('text', '')
        
        # Hashtags and mentions
        analysis['hashtags'].update(extract_hashtags(text))
        analysis['mentions'].update(extract_mentions(text))
        
        # Length analysis
        length = len(text)
        total_length += length
        
        if length < 100:
            analysis['length_distribution']['short'] += 1
        elif length < 200:
            analysis['length_distribution']['medium'] += 1
        else:
            analysis['length_distribution']['long'] += 1
        
        # Tone indicators
        if '?' in text:
            analysis['tone_indicators']['questions'] += 1
        if '!' in text:
            analysis['tone_indicators']['exclamations'] += 1
        if 'http' in text:
            analysis['tone_indicators']['urls'] += 1
        if any(ord(c) > 127 for c in text):  # Simple emoji detection
            analysis['tone_indicators']['emojis'] += 1
        
        # Word collection for common phrases
        words = text.lower().split()
        all_words.extend(words)
        
        # Track engagement
        engagement = post.get('likes', 0) + post.get('retweets', 0) * 2
        analysis['top_posts'].append({
            'text': text[:100] + '...' if len(text) > 100 else text,
            'engagement': engagement,
            'likes': post.get('likes', 0),
            'retweets': post.get('retweets', 0)
        })
    
    # Calculate averages
    analysis['avg_length'] = total_length // len(posts_data)
    
    # Sort top posts by engagement
    analysis['top_posts'].sort(key=lambda x: x['engagement'], reverse=True)
    analysis['top_posts'] = analysis['top_posts'][:5]
    
    # Find common words (excluding common stop words)
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 'of', 'is', 'are', 'was', 'were'}
    word_freq = Counter([w for w in all_words if len(w) > 3 and w not in stop_words])
    analysis['common_phrases'] = word_freq.most_common(10)
    
    return analysis

def format_analysis_report(analysis: Dict) -> str:
    """Format analysis as a readable report"""
    report = []
    report.append("# X/Twitter Post Analysis Report\n")
    
    report.append(f"## Overview")
    report.append(f"- Total posts analyzed: {analysis['total_posts']}")
    report.append(f"- Average post length: {analysis['avg_length']} characters\n")
    
    report.append("## Length Distribution")
    for length_type, count in analysis['length_distribution'].items():
        percentage = (count / analysis['total_posts'] * 100) if analysis['total_posts'] > 0 else 0
        report.append(f"- {length_type.capitalize()}: {count} ({percentage:.1f}%)")
    report.append("")
    
    report.append("## Tone & Style")
    report.append(f"- Posts with questions: {analysis['tone_indicators']['questions']}")
    report.append(f"- Posts with exclamations: {analysis['tone_indicators']['exclamations']}")
    report.append(f"- Posts with URLs: {analysis['tone_indicators']['urls']}")
    report.append(f"- Posts with emojis: {analysis['tone_indicators']['emojis']}\n")
    
    if analysis['hashtags']:
        report.append("## Top Hashtags")
        for hashtag, count in analysis['hashtags'].most_common(5):
            report.append(f"- {hashtag}: {count} times")
        report.append("")
    
    if analysis['common_phrases']:
        report.append("## Common Keywords")
        for word, count in analysis['common_phrases'][:10]:
            report.append(f"- {word}: {count} times")
        report.append("")
    
    if analysis['top_posts']:
        report.append("## Top Engaging Posts")
        for i, post in enumerate(analysis['top_posts'], 1):
            report.append(f"\n### Post {i}")
            report.append(f"**Engagement:** {post['engagement']} (👍 {post['likes']} | 🔄 {post['retweets']})")
            report.append(f"**Content:** {post['text']}")
    
    return '\n'.join(report)

def main():
    """Example usage"""
    # Example data
    example_posts = [
        {
            'text': 'Just launched our new AI feature! Check it out 🚀 #AI #ProductLaunch',
            'likes': 150,
            'retweets': 45
        },
        {
            'text': 'What do you think about the latest AI developments? Drop your thoughts below 👇',
            'likes': 89,
            'retweets': 12
        }
    ]
    
    analysis = analyze_posts(example_posts)
    report = format_analysis_report(analysis)
    print(report)

if __name__ == '__main__':
    main()
