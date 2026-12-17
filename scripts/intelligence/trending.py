"""迁移自 GitScout 8c5291b80ecbc979f55c685e1643c501724f0541 的 trending_collector.py；保留解析逻辑，修正缺失计数和排名。"""
from __future__ import annotations
import re
from dataclasses import dataclass
from datetime import datetime, timezone, timedelta
from typing import Any
from bs4 import BeautifulSoup
PERIODS = {"daily", "weekly", "monthly"}
DEFAULT_TRENDING_URL = "https://github.com/trending"
class TrendingCollectionError(RuntimeError):
    pass

@dataclass(frozen=True)
class TrendingRepository:
    rank: int
    full_name: str
    owner: str
    name: str
    description: str | None
    html_url: str
    language: str | None
    stars_count: int | None
    stars_delta: int | None
    forks_count: int | None
    topics: tuple[str, ...]


@dataclass(frozen=True)
class ParsedTrending:
    items: tuple[TrendingRepository, ...]
    duplicate_count: int
    skipped_count: int
    card_count: int


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def validate_period(period_type: str) -> str:
    normalized = period_type.strip().lower()
    if normalized not in PERIODS:
        raise ValueError("period_type must be daily, weekly, or monthly")
    return normalized


def period_key(period_type: str, at: datetime | None = None) -> str:
    period_type = validate_period(period_type)
    value = at or datetime.now(timezone.utc)
    value = value.astimezone(timezone(timedelta(hours=8)))
    if period_type == "daily":
        return value.strftime("%Y-%m-%d")
    if period_type == "weekly":
        iso = value.isocalendar()
        return f"{iso.year}-W{iso.week:02d}"
    return value.strftime("%Y-%m")


def build_trending_url(period_type: str) -> str:
    period_type = validate_period(period_type)
    base_url = DEFAULT_TRENDING_URL
    return f"{base_url}?since={period_type}"


def parse_count(value: str | None) -> int | None:
    if not value:
        return None
    normalized = value.strip().replace(",", "").replace(" ", "")
    match = re.fullmatch(r"(\d+(?:\.\d+)?)([kKmMbB]?)", normalized)
    if not match:
        return None
    number = float(match.group(1))
    suffix = match.group(2).lower()
    multiplier = {"k": 1_000, "m": 1_000_000, "b": 1_000_000_000}.get(suffix, 1)
    return int(number * multiplier)


def _anchor_count(card: Any, suffixes: tuple[str, ...]) -> int | None:
    for anchor in card.select("a[href]"):
        href = anchor.get("href", "").rstrip("/")
        if any(href.endswith(suffix) for suffix in suffixes):
            count = parse_count(anchor.get_text(" ", strip=True))
            if count is not None:
                return count
    return None


def parse_trending_html(html: str, period_type: str) -> ParsedTrending:
    """Parse GitHub Trending repository cards without relying on fixed CSS hashes."""
    period_type = validate_period(period_type)
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.select("article.Box-row")
    if not cards:
        cards = soup.select("article")

    parsed: list[TrendingRepository] = []
    seen: set[str] = set()
    duplicate_count = 0
    skipped_count = 0

    for rank, card in enumerate(cards, start=1):
        heading_link = card.select_one("h2 a[href]")
        if heading_link is None:
            skipped_count += 1
            continue

        href = heading_link.get("href", "").strip()
        parts = [part for part in href.split("/") if part]
        if not re.fullmatch(r'/[A-Za-z0-9-]+/[A-Za-z0-9_.-]+/?', href) or len(parts) != 2:
            skipped_count += 1
            continue

        owner, name = parts[0], parts[1]
        if owner.lower() in {"topics", "collections", "sponsors"}:
            skipped_count += 1
            continue

        full_name = f"{owner}/{name}"
        normalized_name = full_name.casefold()
        if normalized_name in seen:
            duplicate_count += 1
            continue

        description_node = card.select_one("p")
        description = (
            description_node.get_text(" ", strip=True)
            if description_node is not None
            else None
        )
        language_node = card.select_one('[itemprop="programmingLanguage"]')
        language = (
            language_node.get_text(" ", strip=True)
            if language_node is not None
            else None
        )

        star_anchor = next(
            (
                anchor for anchor in card.select("a[href]")
                if anchor.get("href", "").rstrip("/").endswith("/stargazers")
            ),
            None,
        )
        if star_anchor is None:
            skipped_count += 1
            continue

        seen.add(normalized_name)
        card_text = card.get_text(" ", strip=True)
        period_phrase = {
            "daily": r"stars?\s+today",
            "weekly": r"stars?\s+this\s+week",
            "monthly": r"stars?\s+this\s+month",
        }[period_type]
        delta_match = re.search(
            rf"(\d[\d,.]*\s*[kKmMbB]?)\s+{period_phrase}",
            card_text,
            flags=re.IGNORECASE,
        )
        stars_delta = parse_count(delta_match.group(1)) if delta_match else None

        topics = tuple(
            dict.fromkeys(
                node.get_text(" ", strip=True)
                for node in card.select("a.topic-tag")
                if node.get_text(" ", strip=True)
            )
        )
        if not topics:
            topics = tuple(
                dict.fromkeys(
                    node.get_text(" ", strip=True)
                    for node in card.select('a[href*="/topics/"]')
                    if node.get_text(" ", strip=True)
                )
            )

        parsed.append(
            TrendingRepository(
                rank=rank,
                full_name=full_name,
                owner=owner,
                name=name,
                description=description or None,
                html_url=f"https://github.com/{owner}/{name}",
                language=language or None,
                stars_count=parse_count(star_anchor.get_text(" ", strip=True)),
                stars_delta=stars_delta,
                forks_count=_anchor_count(card, ("/forks", "/network/members")),
                topics=topics,
            )
        )

    if not parsed:
        raise TrendingCollectionError(
            "No GitHub repository cards could be parsed. The page may have changed or returned a challenge page."
        )

    return ParsedTrending(
        items=tuple(parsed),
        duplicate_count=duplicate_count,
        skipped_count=skipped_count,
        card_count=len(cards),
    )


