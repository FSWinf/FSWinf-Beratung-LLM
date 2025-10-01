"""
Tool for reporting tracked URLs to ensure proper source citation.
"""

from langchain.tools import tool

from .url_tracker import URLTracker


def create_url_citation_tool(url_tracker: URLTracker):
    """
    Creates a tool that reports all URLs accessed during the conversation.

    Args:
        url_tracker: URLTracker instance that has been tracking URLs

    Returns:
        The URL citation tool function
    """

    @tool
    def list_consulted_sources() -> str:
        """
        Lists all URLs and sources that were consulted during this conversation.
        Call this tool at the end of your response to provide proper source citations.

        Returns:
            String listing all URLs that were accessed, or a message if no URLs were accessed
        """
        urls = url_tracker.get_urls()

        if not urls:
            return "Keine externen Quellen wurden für diese Antwort konsultiert."

        result = "**Konsultierte Quellen:**\n\n"
        for i, url in enumerate(urls, 1):
            # Check if URL has description in parentheses
            if " (" in url and url.endswith(")"):
                # Split URL and description
                url_part, desc_part = url.rsplit(" (", 1)
                description = desc_part[:-1]  # Remove closing parenthesis
                result += f"{i}. {url_part} - {description}\n"
            else:
                result += f"{i}. {url}\n"

        return result.strip()

    return list_consulted_sources
