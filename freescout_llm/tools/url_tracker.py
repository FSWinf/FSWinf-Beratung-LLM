"""
URL tracking system for the RAG pipeline.
Tracks all URLs accessed during a conversation to enable proper source citation.
"""

from typing import List, Set


class URLTracker:
    """
    URL tracker for storing accessed URLs during conversations.
    """

    def __init__(self):
        self._urls: Set[str] = set()

    def add_url(self, url: str, description: str = None) -> None:
        """
        Add a URL to the tracking list.

        Args:
            url: The URL that was accessed
            description: Optional description of what was found at the URL
        """
        # Store URL with optional description
        if description:
            self._urls.add(f"{url} ({description})")
        else:
            self._urls.add(url)

    def get_urls(self) -> List[str]:
        """
        Get all tracked URLs.

        Returns:
            List of tracked URLs
        """
        return sorted(list(self._urls))

    def clear(self) -> None:
        """Clear all tracked URLs (typically called at start of new conversation)."""
        self._urls.clear()

    def has_urls(self) -> bool:
        """Check if any URLs have been tracked."""
        return len(self._urls) > 0
