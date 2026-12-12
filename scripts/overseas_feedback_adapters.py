"""Read known public/authorized export schemas; no network or account access."""
from html.parser import HTMLParser
import re


class PostText(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip_tag = None
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth += 1
            return
        classes = dict(attrs).get("class") or ""
        if tag in {"blockquote", "script", "style"} or (tag == "aside" and "quote" in classes.split()):
            self.skip_tag = tag
            self.skip_depth = 1
        if tag in {"p", "br", "div", "li"} and not self.skip_tag:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if self.skip_tag:
            if tag == self.skip_tag:
                self.skip_depth -= 1
                if self.skip_depth == 0:
                    self.skip_tag = None
                    self.parts.append("\n")
            return
        if tag in {"p", "div", "li"}:
            self.parts.append("\n")

    def handle_data(self, text):
        if not self.skip_tag:
            self.parts.append(text)


def strip_post_html(text):
    parser = PostText()
    parser.feed(text or "")
    return "\n".join(line.strip() for line in "".join(parser.parts).splitlines() if line.strip())


def strip_text_quotes(text):
    # Discourse raw exports can use nested BBCode; Reddit uses Markdown quotes.
    # Match balanced [quote]...[/quote] spans so an unclosed [quote] never swallows the rest of a post.
    stack = []
    spans = []
    for token in re.finditer(r"\[(/?)quote(?:=[^\]]*)?\]", text, re.IGNORECASE):
        if token.group(1):
            if stack:
                start = stack.pop()
                if not stack:
                    spans.append((start, token.end()))
        else:
            stack.append(token.start())
    parts = []
    cursor = 0
    for start, end in spans:
        parts.append(text[cursor:start])
        parts.append("\n")
        cursor = end
    parts.append(text[cursor:])
    cleaned = "".join(parts)
    if stack:
        cleaned = re.sub(r"\[quote(?:=[^\]]*)?\]", "", cleaned, flags=re.IGNORECASE)
    return "\n".join(line for line in cleaned.splitlines() if not re.match(r"^\s*>", line)).strip()


def adapt_known_record(value, inherited):
    """Return normalized records, [] for a non-record, or None for generic parsing."""
    if not isinstance(value, dict):
        return []
    kind = value.get("kind")
    if kind == "youtube#commentThread":
        snippet = value.get("snippet") or {}
        video = snippet.get("videoId") or inherited.get("content_id")
        parent = snippet.get("topLevelComment") or {}
        context = {**inherited, "content_id": video}
        records = adapt_known_record({**parent, "kind": "youtube#comment"}, context) if parent else []
        for reply in (value.get("replies") or {}).get("comments", []):
            records.extend(adapt_known_record({**reply, "kind": "youtube#comment"}, {**context, "parent_comment_id": parent.get("id")}))
        return records
    if kind == "youtube#comment":
        snippet = value.get("snippet") or {}
        text = snippet.get("textOriginal")
        if text is None:
            text = strip_post_html(snippet.get("textDisplay"))
        video = snippet.get("videoId") or inherited.get("content_id")
        comment_id = value.get("id")
        return [{**inherited,
                 "marketplace": "YouTube", "feedback_type": "social_comment", "channel_family": "social",
                 "content_id": video, "review_id": comment_id,
                 "parent_comment_id": snippet.get("parentId") or inherited.get("parent_comment_id"),
                 "review_text_original": text, "review_date": snippet.get("publishedAt"),
                 "helpful_votes": snippet.get("likeCount"), "review_rating": None,
                 "review_permalink": f"https://www.youtube.com/watch?v={video}&lc={comment_id}" if video and comment_id else None,
                 "source_provider": "YouTube Data API"}]
    if kind == "t1":
        data = value.get("data") or {}
        raw_text = data.get("body")
        text = strip_text_quotes(raw_text) if isinstance(raw_text, str) else None
        result = []
        if text and text not in {"[deleted]", "[removed]"}:
            link = data.get("link_id") or inherited.get("content_id")
            permalink = data.get("permalink")
            result.append({**inherited, "marketplace": "Reddit", "feedback_type": "social_comment", "channel_family": "forum",
                           "content_id": link, "review_id": data.get("name") or data.get("id"),
                           "parent_comment_id": data.get("parent_id"), "review_text_original": text,
                           "quote_handling": "markdown_quote_blocks_removed",
                           "review_date": data.get("created_utc"), "review_rating": None,
                           "review_permalink": "https://www.reddit.com" + permalink if isinstance(permalink, str) and permalink.startswith("/") else permalink,
                           "source_provider": inherited.get("source_provider") or "Reddit export"})
        replies = data.get("replies")
        if isinstance(replies, dict):
            result.extend(adapt_known_record(replies, inherited) or [])
        return result
    if kind == "more":
        return []
    if kind == "Listing" and isinstance(value.get("data"), dict):
        records = []
        for child in value["data"].get("children", []):
            records.extend(adapt_known_record(child, inherited) or [])
        return records
    if kind == "t3":
        # The thread root is context, not automatically a firsthand experience.
        return []
    stream = value.get("post_stream")
    if isinstance(stream, dict) and isinstance(stream.get("posts"), list):
        topic_id = value.get("id") or inherited.get("content_id")
        records = []
        for post in stream["posts"]:
            if not isinstance(post, dict):
                continue
            cooked = post.get("cooked")
            text = strip_post_html(cooked) if cooked is not None else strip_text_quotes(post.get("raw") or "")
            if not text:
                continue
            records.append({**inherited,
                            "marketplace": inherited.get("marketplace"),
                            "feedback_type": "social_comment", "channel_family": "forum",
                            "content_id": topic_id, "review_id": post.get("id"),
                            "parent_comment_id": post.get("reply_to_post_number"),
                            "parent_id_kind": "post_number" if post.get("reply_to_post_number") else None,
                            "review_text_original": text, "review_date": post.get("created_at"), "review_rating": None,
                            "quote_handling": "html_quote_blocks_removed" if cooked is not None else "raw_quote_blocks_removed",
                            "source_provider": inherited.get("source_provider") or "Discourse export"})
        return records
    return None
