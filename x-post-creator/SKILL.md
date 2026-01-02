---
name: x-post-creator
description: Automatically research topics on X/Twitter, analyze trending posts, and create new posts based on findings. Use when the user wants to research a topic on Twitter/X, analyze what people are saying, create content inspired by trending discussions, or automatically post to X/Twitter. Supports web search for X content, content analysis, post generation, and automated posting.
---

# X Post Creator

This skill automates the workflow of researching topics on X (Twitter), analyzing trending content, and creating new posts.

## Workflow Overview

The skill follows a 4-step process:

1. **Search & Research** - Find relevant posts about the topic on X
2. **Analysis** - Analyze trending themes, popular formats, and engagement patterns
3. **Content Creation** - Generate a new post inspired by research findings
4. **Publishing** - Post to X/Twitter (requires user confirmation)

## Step 1: Search & Research

Use web search to find recent posts about the topic on X/Twitter.

**Search Strategy:**
```
Query format: "[topic] site:x.com" OR "[topic] site:twitter.com"
Focus on: Recent posts (last 7 days), high engagement, diverse perspectives
```

**What to collect:**
- Post content and format (text, images, threads)
- Engagement metrics (likes, retweets, replies)
- Common themes and talking points
- Unique angles and perspectives
- Hashtags and keywords being used

## Step 2: Analysis

Analyze the collected posts to identify:

**Content Patterns:**
- What formats are popular? (single tweets, threads, polls, images)
- What tone works? (informative, humorous, controversial, inspirational)
- What length? (concise vs detailed)

**Engagement Drivers:**
- Which posts got the most engagement?
- What made them stand out?
- Common hooks and openings
- Call-to-action patterns

**Trends & Gaps:**
- What perspectives are being repeated?
- What angles are missing?
- Opportunities for unique contributions

Save analysis to `analysis.md` in working directory for reference.

## Step 3: Content Creation

Create a new post based on the analysis.

**Guidelines:**
- **Length**: Respect X's character limits (280 for single post, can suggest threads)
- **Format**: Match successful formats from research
- **Tone**: Align with what's resonating in the conversation
- **Uniqueness**: Add fresh perspective or insight
- **Engagement**: Include hooks, questions, or calls-to-action
- **Hashtags**: Use relevant trending hashtags (2-3 max)

**Post Structure Options:**
1. **Single Tweet** - Concise, punchy (ideal for quick takes)
2. **Thread** - Multi-tweet format (for detailed insights)
3. **Quote Tweet Style** - Reference existing discussion
4. **Poll Format** - Engage audience with questions

Save draft to `post_draft.txt` for review before posting.

## Step 4: Publishing

**IMPORTANT:** Always get user confirmation before posting.

**Posting Options:**

### Option A: Manual Posting (Recommended)
1. Present the draft post to the user
2. User copies and posts manually to X
3. Provides full control and review

### Option B: API Posting (If Configured)
If user has configured X API credentials:

```python
# See scripts/post_to_x.py for implementation
# Requires: tweepy library and API credentials
# User must set up: API_KEY, API_SECRET, ACCESS_TOKEN, ACCESS_SECRET
```

**Security Note:** Never store API credentials in the skill. User must provide them each session or configure environment variables.

## Usage Examples

**Example 1: Simple Topic Research**
```
User: "Research AI safety on Twitter and create a post"
→ Search for AI safety discussions
→ Analyze trending angles
→ Create informed post
→ Present draft for review
```

**Example 2: Trend Analysis**
```
User: "What's trending about [topic] on X? Write a post joining the conversation"
→ Find trending posts
→ Identify hot takes
→ Craft timely response
→ Get approval before posting
```

**Example 3: Thread Creation**
```
User: "Research [topic] and create a thread explaining it"
→ Comprehensive research
→ Identify key points
→ Structure as thread (numbered tweets)
→ Review with user
```

## Best Practices

**Research Phase:**
- Cast a wide net initially
- Focus on quality over quantity
- Note what's NOT being said
- Identify conversation leaders

**Content Creation:**
- Be authentic, not derivative
- Add value to the conversation
- Consider timing and relevance
- Avoid controversial hot takes unless intentional

**Before Posting:**
- Always review for accuracy
- Check for unintended implications
- Verify links and mentions
- Get user approval

## Limitations

**Cannot directly access:**
- Private accounts
- Deleted posts
- Real-time trending data (without API)
- Post analytics after publishing

**Relies on:**
- Web search results (may be delayed)
- Publicly available content
- User's judgment for final approval

## Safety & Ethics

**Content Guidelines:**
- Respect intellectual property (don't copy posts verbatim)
- Fact-check claims before including
- Avoid spreading misinformation
- Respect community guidelines
- Be transparent about inspiration sources when appropriate

**Privacy:**
- Don't include private information
- Respect user privacy settings
- Get consent for mentions if applicable
