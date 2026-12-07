#!/usr/bin/env python3
"""Scout YouTube niche ideas from autocomplete and young-channel proof signals."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import re
import statistics
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any
from urllib.parse import quote_plus, urlencode
from urllib.request import Request, urlopen


SUGGEST_URL = "https://suggestqueries.google.com/complete/search"
YOUTUBE_SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
YOUTUBE_VIDEOS_URL = "https://www.googleapis.com/youtube/v3/videos"
YOUTUBE_CHANNELS_URL = "https://www.googleapis.com/youtube/v3/channels"
YOUTUBE_PLAYLIST_ITEMS_URL = "https://www.googleapis.com/youtube/v3/playlistItems"

AUTHORITY_TERMS = {
    "clinic",
    "hospital",
    "university",
    "official",
    "news",
    "ted",
    "health",
    "medical",
    "doctor",
    "college",
    "institute",
    "foundation",
}

SAFETY_TERMS = {
    "brain",
    "hurt",
    "pain",
    "sick",
    "disease",
    "symptom",
    "depression",
    "anxiety",
    "adhd",
    "money",
    "invest",
    "legal",
    "tax",
}

VERDICT_PRIORITY = {
    "YOUNG ROCKET": 100,
    "MONSTER BREAKOUT": 90,
    "REPEATABLE WINNER": 80,
    "EARLY SIGNAL": 60,
    "ONE-HIT SPIKE": 40,
    "TOO WEAK": 10,
    "TOO ESTABLISHED": 5,
    "AUTHORITY WALL": 0,
}

DEFAULT_ENV_FILE = os.path.expanduser("~/.gemini/antigravity/.env")


@dataclass
class VideoSignal:
    title: str
    video_id: str
    channel_id: str
    channel_title: str
    published_at: str
    views: int | None = None
    subscribers: int | None = None
    channel_video_count: int | None = None
    channel_view_count: int | None = None
    channel_created_at: str = ""
    uploads_playlist_id: str = ""
    exact_title_match: bool = False
    breakout_ratio: float | None = None
    video_age_days: float | None = None
    views_per_day: float | None = None
    is_authority: bool = False
    promising: bool = False
    promising_reason: str = ""


@dataclass
class ChannelProof:
    channel_id: str
    channel_title: str
    channel_url: str
    subscribers: int | None
    total_videos: int | None
    channel_created_at: str
    active_age_days: float | None
    latest_video_age_days: float | None
    recent_video_count: int
    median_recent_views: int | None
    best_recent_views: int | None
    worst_recent_views: int | None
    hit_rate_50k: float
    hit_rate_100k: float
    hit_rate_500k: float
    million_view_count: int
    best_views_per_day: float | None
    median_views_per_subscriber: float | None
    subs_per_video: float | None
    proof_video_title: str
    proof_video_url: str
    proof_video_views: int | None
    proof_video_age_days: float | None
    proof_video_views_per_day: float | None
    proof_video_views_per_subscriber: float | None
    verdict: str
    verdict_reason: str


@dataclass
class TopicScore:
    query: str
    source_seed: str
    autocomplete_rank: int
    top_videos: list[VideoSignal] = field(default_factory=list)
    channel_proofs: list[ChannelProof] = field(default_factory=list)
    score: float = 0.0
    demand_score: float = 0.0
    competition_score: float = 0.0
    breakout_score: float = 0.0
    freshness_score: float = 0.0
    exact_match_count: int = 0
    authority_count: int = 0
    api_error: str = ""
    safety_flags: str = ""
    notes: str = ""


def fetch_json(url: str, timeout: int = 20) -> Any:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 niche-scout/1.0"})
    with urlopen(req, timeout=timeout) as response:
        raw = response.read().decode("utf-8", errors="replace")
    return json.loads(raw)


def fetch_text(url: str, timeout: int = 20) -> str:
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 niche-scout/1.0"})
    with urlopen(req, timeout=timeout) as response:
        return response.read().decode("utf-8", errors="replace")


def parse_suggest_response(raw: str) -> list[str]:
    # Response is usually JSONP: window.google.ac.h([...])
    start = raw.find("(")
    end = raw.rfind(")")
    if start != -1 and end != -1 and end > start:
        raw = raw[start + 1 : end]
    data = json.loads(raw)
    suggestions = []
    for item in data[1]:
        if isinstance(item, list) and item:
            suggestions.append(str(item[0]))
        elif isinstance(item, str):
            suggestions.append(item)
    return suggestions


def get_autocomplete(query: str, lang: str) -> list[str]:
    params = {
        "client": "youtube",
        "ds": "yt",
        "hl": lang,
        "q": query,
    }
    url = f"{SUGGEST_URL}?{urlencode(params)}"
    return parse_suggest_response(fetch_text(url))


def youtube_api_get(url: str, params: dict[str, Any], api_key: str) -> dict[str, Any]:
    payload = dict(params)
    payload["key"] = api_key
    return fetch_json(f"{url}?{urlencode(payload)}")


def search_youtube(query: str, api_key: str, max_results: int, order: str = "relevance") -> list[VideoSignal]:
    search = youtube_api_get(
        YOUTUBE_SEARCH_URL,
        {
            "part": "snippet",
            "q": query,
            "type": "video",
            "maxResults": max_results,
            "order": order,
            "safeSearch": "moderate",
        },
        api_key,
    )

    videos: list[VideoSignal] = []
    for item in search.get("items", []):
        snippet = item.get("snippet", {})
        video_id = item.get("id", {}).get("videoId")
        channel_id = snippet.get("channelId")
        if not video_id or not channel_id:
            continue
        videos.append(
            VideoSignal(
                title=snippet.get("title", ""),
                video_id=video_id,
                channel_id=channel_id,
                channel_title=snippet.get("channelTitle", ""),
                published_at=snippet.get("publishedAt", ""),
                exact_title_match=normalize(query) in normalize(snippet.get("title", "")),
            )
        )

    if not videos:
        return videos

    video_ids = ",".join(v.video_id for v in videos)
    stats = youtube_api_get(
        YOUTUBE_VIDEOS_URL,
        {"part": "statistics", "id": video_ids, "maxResults": max_results},
        api_key,
    )
    view_by_id = {}
    for item in stats.get("items", []):
        view_count = item.get("statistics", {}).get("viewCount")
        if view_count is not None:
            view_by_id[item.get("id")] = int(view_count)

    channel_ids = ",".join(sorted({v.channel_id for v in videos}))
    channels = youtube_api_get(
        YOUTUBE_CHANNELS_URL,
        {"part": "statistics,snippet,contentDetails", "id": channel_ids, "maxResults": max_results},
        api_key,
    )
    subs_by_id: dict[str, int | None] = {}
    title_by_id: dict[str, str] = {}
    video_count_by_id: dict[str, int | None] = {}
    channel_view_count_by_id: dict[str, int | None] = {}
    created_by_id: dict[str, str] = {}
    uploads_by_id: dict[str, str] = {}
    for item in channels.get("items", []):
        cid = item.get("id", "")
        stats = item.get("statistics", {})
        hidden = stats.get("hiddenSubscriberCount", False)
        subs_by_id[cid] = None if hidden or "subscriberCount" not in stats else int(stats["subscriberCount"])
        video_count_by_id[cid] = int(stats["videoCount"]) if "videoCount" in stats else None
        channel_view_count_by_id[cid] = int(stats["viewCount"]) if "viewCount" in stats else None
        title_by_id[cid] = item.get("snippet", {}).get("title", "")
        created_by_id[cid] = item.get("snippet", {}).get("publishedAt", "")
        uploads_by_id[cid] = (
            item.get("contentDetails", {})
            .get("relatedPlaylists", {})
            .get("uploads", "")
        )

    for video in videos:
        video.views = view_by_id.get(video.video_id)
        video.subscribers = subs_by_id.get(video.channel_id)
        video.channel_video_count = video_count_by_id.get(video.channel_id)
        video.channel_view_count = channel_view_count_by_id.get(video.channel_id)
        video.channel_created_at = created_by_id.get(video.channel_id, "")
        video.uploads_playlist_id = uploads_by_id.get(video.channel_id, "")
        if title_by_id.get(video.channel_id):
            video.channel_title = title_by_id[video.channel_id]
        if video.views is not None and video.subscribers and video.subscribers > 0:
            video.breakout_ratio = video.views / video.subscribers
        video.video_age_days = days_old(video.published_at)
        if video.views is not None and video.video_age_days is not None:
            video.views_per_day = video.views / max(1.0, video.video_age_days)
        video.is_authority = is_authority_channel(video.channel_title, video.subscribers)
        video.promising, video.promising_reason = promising_video_verdict(video)

    return videos


def fetch_channel_recent_uploads(proof_video: VideoSignal, api_key: str, limit: int) -> list[VideoSignal]:
    if not proof_video.uploads_playlist_id:
        return []

    playlist = youtube_api_get(
        YOUTUBE_PLAYLIST_ITEMS_URL,
        {
            "part": "snippet,contentDetails",
            "playlistId": proof_video.uploads_playlist_id,
            "maxResults": min(50, limit),
        },
        api_key,
    )
    video_ids = [
        item.get("contentDetails", {}).get("videoId", "")
        for item in playlist.get("items", [])
    ]
    video_ids = [video_id for video_id in video_ids if video_id]
    if not video_ids:
        return []

    stats = youtube_api_get(
        YOUTUBE_VIDEOS_URL,
        {"part": "snippet,statistics", "id": ",".join(video_ids), "maxResults": len(video_ids)},
        api_key,
    )

    recent: list[VideoSignal] = []
    for item in stats.get("items", []):
        snippet = item.get("snippet", {})
        raw_views = item.get("statistics", {}).get("viewCount")
        views = int(raw_views) if raw_views is not None else None
        video = VideoSignal(
            title=snippet.get("title", ""),
            video_id=item.get("id", ""),
            channel_id=proof_video.channel_id,
            channel_title=proof_video.channel_title,
            published_at=snippet.get("publishedAt", ""),
            views=views,
            subscribers=proof_video.subscribers,
            channel_video_count=proof_video.channel_video_count,
            channel_view_count=proof_video.channel_view_count,
            channel_created_at=proof_video.channel_created_at,
            uploads_playlist_id=proof_video.uploads_playlist_id,
        )
        if video.views is not None and video.subscribers and video.subscribers > 0:
            video.breakout_ratio = video.views / video.subscribers
        video.video_age_days = days_old(video.published_at)
        if video.views is not None and video.video_age_days is not None:
            video.views_per_day = video.views / max(1.0, video.video_age_days)
        video.is_authority = proof_video.is_authority
        recent.append(video)

    return recent


def median_int(values: list[int]) -> int | None:
    if not values:
        return None
    return int(statistics.median(values))


def hit_rate(values: list[int], threshold: int) -> float:
    if not values:
        return 0.0
    return round(sum(1 for value in values if value >= threshold) / len(values), 3)


def classify_channel_proof(
    proof_video: VideoSignal,
    recent_videos: list[VideoSignal],
    median_recent_views: int | None,
    best_recent_views: int | None,
    hit_rate_100k: float,
    million_view_count: int,
    active_age_days: float | None,
) -> tuple[str, str]:
    subscribers = proof_video.subscribers or 0
    total_videos = proof_video.channel_video_count
    median_views = median_recent_views or 0
    best_views = best_recent_views or 0

    if proof_video.is_authority:
        return "AUTHORITY WALL", "Filtered because this is an authority or giant channel."
    if subscribers > 500_000 or (total_videos is not None and total_videos > 200):
        return "TOO ESTABLISHED", "Useful for packaging study, weak proof for a new small channel."
    if (
        total_videos is not None
        and total_videos <= 30
        and active_age_days is not None
        and active_age_days <= 180
        and median_views >= 100_000
        and len(recent_videos) >= 3
    ):
        return "YOUNG ROCKET", "Low upload count, young active window, and strong median views."
    if million_view_count >= 1 and subscribers <= 200_000:
        return "MONSTER BREAKOUT", "At least one 1M+ video while the channel is still small enough to learn from."
    if hit_rate_100k >= 0.4 and len(recent_videos) >= 3:
        return "REPEATABLE WINNER", "Several recent videos cleared 100k, so this is not just one lucky upload."
    if best_views >= 500_000 and median_views < 50_000:
        return "ONE-HIT SPIKE", "One video exploded but the recent median is still weak."
    if median_views < 25_000 and best_views < 100_000:
        return "TOO WEAK", "No strong recent ceiling or repeatable floor yet."
    return "EARLY SIGNAL", "Promising, but needs more proof before copying the format."


def build_channel_proof(proof_video: VideoSignal, recent_videos: list[VideoSignal]) -> ChannelProof:
    views = [video.views for video in recent_videos if video.views is not None]
    ages = [video.video_age_days for video in recent_videos if video.video_age_days is not None]
    views_per_day = [video.views_per_day for video in recent_videos if video.views_per_day is not None]

    active_age_days = max(ages) if ages else None
    latest_video_age_days = min(ages) if ages else None
    median_recent_views = median_int(views)
    best_recent_views = max(views) if views else None
    worst_recent_views = min(views) if views else None
    million_view_count = sum(1 for value in views if value >= 1_000_000)
    hit_100k = hit_rate(views, 100_000)
    subscribers = proof_video.subscribers
    median_views_per_subscriber = (
        median_recent_views / subscribers
        if median_recent_views is not None and subscribers and subscribers > 0
        else None
    )
    subs_per_video = (
        subscribers / proof_video.channel_video_count
        if subscribers is not None and proof_video.channel_video_count
        else None
    )
    verdict, verdict_reason = classify_channel_proof(
        proof_video=proof_video,
        recent_videos=recent_videos,
        median_recent_views=median_recent_views,
        best_recent_views=best_recent_views,
        hit_rate_100k=hit_100k,
        million_view_count=million_view_count,
        active_age_days=active_age_days,
    )

    return ChannelProof(
        channel_id=proof_video.channel_id,
        channel_title=proof_video.channel_title,
        channel_url=f"https://www.youtube.com/channel/{proof_video.channel_id}",
        subscribers=subscribers,
        total_videos=proof_video.channel_video_count,
        channel_created_at=proof_video.channel_created_at,
        active_age_days=round(active_age_days, 1) if active_age_days is not None else None,
        latest_video_age_days=round(latest_video_age_days, 1) if latest_video_age_days is not None else None,
        recent_video_count=len(recent_videos),
        median_recent_views=median_recent_views,
        best_recent_views=best_recent_views,
        worst_recent_views=worst_recent_views,
        hit_rate_50k=hit_rate(views, 50_000),
        hit_rate_100k=hit_100k,
        hit_rate_500k=hit_rate(views, 500_000),
        million_view_count=million_view_count,
        best_views_per_day=round(max(views_per_day), 1) if views_per_day else None,
        median_views_per_subscriber=round(median_views_per_subscriber, 2) if median_views_per_subscriber is not None else None,
        subs_per_video=round(subs_per_video, 2) if subs_per_video is not None else None,
        proof_video_title=proof_video.title,
        proof_video_url=f"https://www.youtube.com/watch?v={proof_video.video_id}",
        proof_video_views=proof_video.views,
        proof_video_age_days=round(proof_video.video_age_days, 1) if proof_video.video_age_days is not None else None,
        proof_video_views_per_day=round(proof_video.views_per_day, 1) if proof_video.views_per_day is not None else None,
        proof_video_views_per_subscriber=round(proof_video.breakout_ratio, 2) if proof_video.breakout_ratio is not None else None,
        verdict=verdict,
        verdict_reason=verdict_reason,
    )


def normalize(text: str) -> str:
    return re.sub(r"[^a-z0-9 ]+", "", text.lower()).strip()


def is_authority_channel(channel_title: str, subscribers: int | None) -> bool:
    words = set(normalize(channel_title).split())
    if words & AUTHORITY_TERMS:
        return True
    return subscribers is not None and subscribers >= 1_000_000


def days_old(published_at: str) -> float | None:
    if not published_at:
        return None
    try:
        dt = datetime.fromisoformat(published_at.replace("Z", "+00:00"))
    except ValueError:
        return None
    return max(0.0, (datetime.now(timezone.utc) - dt).total_seconds() / 86400)


def years_old(published_at: str) -> float | None:
    if not published_at:
        return None
    try:
        dt = datetime.fromisoformat(published_at.replace("Z", "+00:00"))
    except ValueError:
        return None
    return max(0.0, (datetime.now(timezone.utc) - dt).days / 365.25)


def promising_video_verdict(video: VideoSignal) -> tuple[bool, str]:
    views = video.views or 0
    subscribers = video.subscribers
    video_count = video.channel_video_count
    views_per_subscriber = video.breakout_ratio or 0
    views_per_day = video.views_per_day or 0

    if video.is_authority:
        return False, "filtered: authority/giant channel"
    if subscribers is None:
        return False, "filtered: hidden subscriber count"
    if subscribers > 500_000:
        return False, "filtered: too established"
    if views < 25_000:
        return False, "filtered: not enough views yet"

    reasons = []
    if views >= 1_000_000 and subscribers <= 200_000:
        reasons.append("monster proof: 1M+ views under 200k subs")
    if subscribers <= 10_000 and views >= 25_000:
        reasons.append("tiny-channel proof")
    if subscribers <= 100_000 and views >= 50_000:
        reasons.append("small-channel proof")
    if views_per_subscriber >= 10:
        reasons.append(f"breakout: {views_per_subscriber:.1f}x views/subs")
    if views_per_day >= 5_000:
        reasons.append(f"velocity: {views_per_day:.0f} views/day")
    if video_count is not None and video_count <= 30 and views >= 100_000:
        reasons.append("low-video-count channel proof")

    if reasons:
        return True, "; ".join(reasons)
    return False, "filtered: no breakout, velocity, or low-video proof"


def safety_flags(query: str) -> str:
    words = set(normalize(query).split())
    flags = sorted(words & SAFETY_TERMS)
    return ",".join(flags)


def load_env_value(path: str, name: str) -> str:
    if not os.path.exists(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                stripped = line.strip()
                if not stripped or stripped.startswith("#") or "=" not in stripped:
                    continue
                key, value = stripped.split("=", 1)
                if key == name:
                    return value.strip().strip("\"'")
    except OSError:
        return ""
    return ""


def resolve_api_key(args: argparse.Namespace) -> str:
    return (
        args.api_key
        or os.environ.get("YOUTUBE_API_KEY", "")
        or load_env_value(args.env_file, "YOUTUBE_API_KEY")
    )


def score_topic(topic: TopicScore, api_enabled: bool) -> TopicScore:
    # Autocomplete rank: top suggestions get a modest demand boost.
    topic.demand_score = max(0.0, 10.0 - topic.autocomplete_rank)

    if not api_enabled:
        topic.score = topic.demand_score
        topic.notes = "Autocomplete only; set YOUTUBE_API_KEY for competition scoring."
        topic.safety_flags = safety_flags(topic.query)
        return topic

    if not topic.top_videos:
        topic.score = topic.demand_score
        topic.safety_flags = safety_flags(topic.query)
        topic.notes = topic.api_error or "No YouTube API video results."
        return topic

    videos = topic.top_videos
    topic.exact_match_count = sum(1 for v in videos if v.exact_title_match)
    topic.authority_count = sum(1 for v in videos if v.is_authority)

    breakout_ratios = [v.breakout_ratio for v in videos if v.breakout_ratio is not None]
    if breakout_ratios:
        best_breakout = max(breakout_ratios)
        topic.breakout_score = min(10.0, math.log10(best_breakout + 1) * 4)

    ages = [years_old(v.published_at) for v in videos if years_old(v.published_at) is not None]
    if ages:
        recent_count = sum(1 for age in ages if age <= 2)
        old_count = sum(1 for age in ages if age >= 5)
        topic.freshness_score = min(10.0, recent_count * 1.5 + max(0, 3 - old_count))

    # Lower exact-target saturation and lower authority dominance are better.
    exact_penalty = min(5.0, topic.exact_match_count * 0.8)
    authority_penalty = min(5.0, topic.authority_count * 0.9)
    topic.competition_score = max(0.0, 10.0 - exact_penalty - authority_penalty)

    topic.safety_flags = safety_flags(topic.query)
    safety_penalty = 1.5 if topic.safety_flags else 0.0

    if topic.channel_proofs:
        best_proof = best_channel_proof(topic)
        topic.score = proof_sort_value(best_proof) if best_proof else 0
        topic.notes = build_notes(topic)
        return topic

    topic.score = round(
        topic.demand_score * 0.25
        + topic.competition_score * 0.25
        + topic.breakout_score * 0.25
        + topic.freshness_score * 0.15
        + (10.0 - safety_penalty) * 0.10,
        2,
    )
    topic.notes = build_notes(topic)
    return topic


def proof_sort_value(proof: ChannelProof | None) -> float:
    if not proof:
        return 0.0
    priority = VERDICT_PRIORITY.get(proof.verdict, 0)
    median_views = proof.median_recent_views or 0
    best_views_per_day = proof.best_views_per_day or 0
    return round(priority + min(20.0, math.log10(median_views + 1) * 2) + min(10.0, math.log10(best_views_per_day + 1) * 2), 2)


def best_channel_proof(topic: TopicScore) -> ChannelProof | None:
    return max(topic.channel_proofs, key=proof_sort_value, default=None)


def build_notes(topic: TopicScore) -> str:
    notes = []
    best_proof = best_channel_proof(topic)
    if best_proof:
        notes.append(f"{best_proof.verdict}: {best_proof.channel_title}")
    if topic.breakout_score >= 5:
        notes.append("breakout signal")
    if topic.authority_count >= 4:
        notes.append("authority-heavy")
    if topic.exact_match_count >= 4:
        notes.append("exact-title crowded")
    if topic.safety_flags:
        notes.append(f"review safety: {topic.safety_flags}")
    return "; ".join(notes) if notes else "balanced opportunity"


def build_queries(seeds: list[str], alphabet: bool, include_seed: bool) -> list[tuple[str, str]]:
    queries = []
    for seed in seeds:
        if include_seed:
            queries.append((seed, seed))
        if alphabet:
            for ch in "abcdefghijklmnopqrstuvwxyz":
                queries.append((f"{seed} {ch}", seed))
    return queries


def parse_search_orders(raw: str) -> list[str]:
    orders = []
    for item in raw.split(","):
        order = item.strip()
        if order in {"date", "rating", "relevance", "title", "videoCount", "viewCount"}:
            orders.append(order)
    return orders or ["relevance"]


def collect_topics(args: argparse.Namespace) -> list[TopicScore]:
    seen: set[str] = set()
    topics: list[TopicScore] = []
    recent_upload_cache: dict[str, list[VideoSignal]] = {}
    api_key = resolve_api_key(args)
    api_enabled = bool(api_key)

    for query, source_seed in build_queries(args.seed, args.alphabet, args.include_seed):
        try:
            suggestions = get_autocomplete(query, args.lang)
        except Exception as exc:
            print(f"autocomplete failed for {query!r}: {exc}", file=sys.stderr)
            continue

        for idx, suggestion in enumerate(suggestions[: args.limit_suggestions], start=1):
            key = normalize(suggestion)
            if not key or key in seen:
                continue
            seen.add(key)
            topic = TopicScore(query=suggestion, source_seed=source_seed, autocomplete_rank=idx)

            if api_enabled:
                try:
                    videos_by_id: dict[str, VideoSignal] = {}
                    for order in parse_search_orders(args.search_orders):
                        for video in search_youtube(suggestion, api_key, args.limit_results, order=order):
                            videos_by_id.setdefault(video.video_id, video)
                        time.sleep(args.sleep)
                    topic.top_videos = list(videos_by_id.values())
                    for video in [v for v in topic.top_videos if v.promising]:
                        if video.channel_id not in recent_upload_cache:
                            recent_upload_cache[video.channel_id] = fetch_channel_recent_uploads(
                                video,
                                api_key,
                                args.deep_channel_results,
                            )
                            time.sleep(args.sleep)
                        recent_videos = recent_upload_cache[video.channel_id]
                        if recent_videos:
                            topic.channel_proofs.append(build_channel_proof(video, recent_videos))
                    time.sleep(args.sleep)
                except Exception as exc:
                    topic.api_error = f"YouTube API failed: {exc}"

            topics.append(score_topic(topic, api_enabled))
            if args.max_topics and len(topics) >= args.max_topics:
                return sorted(topics, key=lambda t: t.score, reverse=True)

        time.sleep(args.sleep)

    return sorted(topics, key=lambda t: t.score, reverse=True)


def topic_to_row(topic: TopicScore) -> dict[str, Any]:
    top = topic.top_videos[0] if topic.top_videos else None
    breakout_video = max(
        topic.top_videos,
        key=lambda v: v.breakout_ratio or 0,
        default=None,
    )
    channel_proof = best_channel_proof(topic)
    best_breakout = max((v.breakout_ratio or 0 for v in topic.top_videos), default=0)
    max_views = max((v.views or 0 for v in topic.top_videos), default=0)
    filtered_reasons = sorted({v.promising_reason for v in topic.top_videos if not v.promising and v.promising_reason})
    return {
        "sort_priority": topic.score,
        "verdict": channel_proof.verdict if channel_proof else "",
        "verdict_reason": channel_proof.verdict_reason if channel_proof else "",
        "query": topic.query,
        "source_seed": topic.source_seed,
        "autocomplete_rank": topic.autocomplete_rank,
        "promising_video_count": sum(1 for v in topic.top_videos if v.promising),
        "filtered_reasons": " | ".join(filtered_reasons[:4]),
        "demand_score": round(topic.demand_score, 2),
        "competition_score": round(topic.competition_score, 2),
        "breakout_score": round(topic.breakout_score, 2),
        "freshness_score": round(topic.freshness_score, 2),
        "exact_match_count": topic.exact_match_count,
        "authority_count": topic.authority_count,
        "best_breakout_ratio": round(best_breakout, 2),
        "max_views": max_views,
        "top_title": top.title if top else "",
        "top_views": top.views if top and top.views is not None else "",
        "top_channel": top.channel_title if top else "",
        "top_channel_subscribers": top.subscribers if top and top.subscribers is not None else "",
        "top_channel_total_videos": top.channel_video_count if top and top.channel_video_count is not None else "",
        "top_video_age_days": round(top.video_age_days, 1) if top and top.video_age_days is not None else "",
        "top_views_per_day": round(top.views_per_day, 1) if top and top.views_per_day is not None else "",
        "top_channel_url": f"https://www.youtube.com/channel/{top.channel_id}" if top else "",
        "top_url": f"https://www.youtube.com/watch?v={top.video_id}" if top else "",
        "proof_title": breakout_video.title if breakout_video else "",
        "proof_views": breakout_video.views if breakout_video and breakout_video.views is not None else "",
        "proof_channel": breakout_video.channel_title if breakout_video else "",
        "proof_channel_subscribers": breakout_video.subscribers if breakout_video and breakout_video.subscribers is not None else "",
        "proof_channel_url": f"https://www.youtube.com/channel/{breakout_video.channel_id}" if breakout_video else "",
        "proof_url": f"https://www.youtube.com/watch?v={breakout_video.video_id}" if breakout_video else "",
        "proof_breakout_ratio": round(breakout_video.breakout_ratio, 2) if breakout_video and breakout_video.breakout_ratio is not None else "",
        "proof_video_reason": breakout_video.promising_reason if breakout_video else "",
        "channel_proof_name": channel_proof.channel_title if channel_proof else "",
        "channel_proof_url": channel_proof.channel_url if channel_proof else "",
        "channel_proof_video_title": channel_proof.proof_video_title if channel_proof else "",
        "channel_proof_video_url": channel_proof.proof_video_url if channel_proof else "",
        "channel_proof_video_views": channel_proof.proof_video_views if channel_proof and channel_proof.proof_video_views is not None else "",
        "channel_proof_video_views_per_day": channel_proof.proof_video_views_per_day if channel_proof and channel_proof.proof_video_views_per_day is not None else "",
        "channel_proof_video_views_per_subscriber": channel_proof.proof_video_views_per_subscriber if channel_proof and channel_proof.proof_video_views_per_subscriber is not None else "",
        "channel_subscribers": channel_proof.subscribers if channel_proof and channel_proof.subscribers is not None else "",
        "channel_total_videos": channel_proof.total_videos if channel_proof and channel_proof.total_videos is not None else "",
        "channel_created_at": channel_proof.channel_created_at if channel_proof else "",
        "active_age_days": channel_proof.active_age_days if channel_proof and channel_proof.active_age_days is not None else "",
        "latest_video_age_days": channel_proof.latest_video_age_days if channel_proof and channel_proof.latest_video_age_days is not None else "",
        "recent_video_count": channel_proof.recent_video_count if channel_proof else "",
        "median_recent_views": channel_proof.median_recent_views if channel_proof and channel_proof.median_recent_views is not None else "",
        "best_recent_views": channel_proof.best_recent_views if channel_proof and channel_proof.best_recent_views is not None else "",
        "worst_recent_views": channel_proof.worst_recent_views if channel_proof and channel_proof.worst_recent_views is not None else "",
        "hit_rate_50k": channel_proof.hit_rate_50k if channel_proof else "",
        "hit_rate_100k": channel_proof.hit_rate_100k if channel_proof else "",
        "hit_rate_500k": channel_proof.hit_rate_500k if channel_proof else "",
        "million_view_count": channel_proof.million_view_count if channel_proof else "",
        "best_views_per_day": channel_proof.best_views_per_day if channel_proof and channel_proof.best_views_per_day is not None else "",
        "median_views_per_subscriber": channel_proof.median_views_per_subscriber if channel_proof and channel_proof.median_views_per_subscriber is not None else "",
        "subs_per_video": channel_proof.subs_per_video if channel_proof and channel_proof.subs_per_video is not None else "",
        "safety_flags": topic.safety_flags,
        "api_error": topic.api_error,
        "notes": topic.notes,
    }


def write_csv(path: str, topics: list[TopicScore]) -> None:
    rows = [topic_to_row(t) for t in topics]
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)


def write_json(path: str, topics: list[TopicScore]) -> None:
    rows = [
        topic_to_row(t)
        | {
            "top_videos": [v.__dict__ for v in t.top_videos],
            "channel_proofs": [proof.__dict__ for proof in t.channel_proofs],
        }
        for t in topics
    ]
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(rows, fh, indent=2, ensure_ascii=False)


def print_table(topics: list[TopicScore], limit: int) -> None:
    rows = [topic_to_row(t) for t in topics[:limit]]
    for idx, row in enumerate(rows, start=1):
        verdict = row["verdict"] or "NO CHANNEL PROOF"
        print(f"{idx:>2}. {verdict:<18} {row['query']}")
        print(f"    seed={row['source_seed']} notes={row['notes']}")
        if row["channel_proof_name"]:
            print(
                "    proof="
                f"{row['channel_proof_name']} | subs={row['channel_subscribers']} | "
                f"videos={row['channel_total_videos']} | median_views={row['median_recent_views']}"
            )
            print(f"    video={row['channel_proof_video_title']} | {row['channel_proof_video_url']}")
        elif row["top_title"]:
            print(f"    top={row['top_title']} | {row['top_channel']} | {row['top_url']}")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scout YouTube niche ideas from autocomplete and optional API signals.")
    parser.add_argument("--seed", action="append", required=True, help="Seed phrase. Repeat for multiple seeds.")
    parser.add_argument("--alphabet", action="store_true", help="Expand each seed with a-z suffixes.")
    parser.add_argument("--include-seed", action="store_true", default=True, help="Query the seed itself before expansions.")
    parser.add_argument("--lang", default="en", help="Autocomplete language, default: en.")
    parser.add_argument("--limit-suggestions", type=int, default=10, help="Autocomplete suggestions per query.")
    parser.add_argument("--limit-results", type=int, default=8, help="YouTube API videos per suggestion.")
    parser.add_argument("--search-orders", default="relevance,date", help="Comma-separated YouTube search orders, default: relevance,date.")
    parser.add_argument("--deep-channel-results", type=int, default=15, help="Recent uploads to inspect for promising channels.")
    parser.add_argument("--max-topics", type=int, default=0, help="Stop after collecting this many unique suggestions.")
    parser.add_argument("--api-key", default="", help="YouTube Data API key. Defaults to YOUTUBE_API_KEY env var.")
    parser.add_argument("--env-file", default=DEFAULT_ENV_FILE, help="Env file to read YOUTUBE_API_KEY from when not exported.")
    parser.add_argument("--sleep", type=float, default=0.15, help="Delay between requests.")
    parser.add_argument("--out", default="", help="CSV output path.")
    parser.add_argument("--json-out", default="", help="JSON output path.")
    parser.add_argument("--print-limit", type=int, default=30, help="Number of ranked rows to print.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    topics = collect_topics(args)
    if args.out:
        write_csv(args.out, topics)
    if args.json_out:
        write_json(args.json_out, topics)
    print_table(topics, args.print_limit)
    if not resolve_api_key(args):
        print("\nSet YOUTUBE_API_KEY to add YouTube result, view, subscriber, and breakout scoring.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
