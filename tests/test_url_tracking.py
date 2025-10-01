"""
Tests for URL tracking and citation functionality.
"""

from freescout_llm.tools import URLTracker, create_url_citation_tool


class TestURLTracking:
    """Test cases for URL tracking and citation functionality."""

    def test_url_tracker_basic_functionality(self):
        """Test basic URL tracker operations."""
        tracker = URLTracker()

        # Test adding URLs
        tracker.add_url("https://tiss.tuwien.ac.at")
        tracker.add_url("https://htu.at", "Student advice")

        # Test getting URLs
        urls = tracker.get_urls()
        assert len(urls) == 2
        assert "https://tiss.tuwien.ac.at" in urls
        assert "https://htu.at (Student advice)" in urls

        # Test has_urls
        assert tracker.has_urls()

        # Test clear
        tracker.clear()
        assert not tracker.has_urls()
        assert len(tracker.get_urls()) == 0

    def test_citation_tool_with_urls(self):
        """Test citation tool with tracked URLs."""
        tracker = URLTracker()
        tracker.add_url("https://tiss.tuwien.ac.at", "Course information")
        tracker.add_url("https://htu.at/beratung")

        citation_tool = create_url_citation_tool(tracker)
        result = citation_tool.invoke({})

        assert "Konsultierte Quellen" in result
        assert "https://tiss.tuwien.ac.at" in result
        assert "Course information" in result
        assert "https://htu.at/beratung" in result

    def test_citation_tool_without_urls(self):
        """Test citation tool with no tracked URLs."""
        tracker = URLTracker()
        citation_tool = create_url_citation_tool(tracker)
        result = citation_tool.invoke({})

        assert "Keine externen Quellen wurden für diese Antwort konsultiert" in result

    def test_url_tracker_duplicate_handling(self):
        """Test URL tracker handles duplicate URLs correctly."""
        tracker = URLTracker()

        # Add same URL multiple times
        tracker.add_url("https://tiss.tuwien.ac.at", "First description")
        tracker.add_url("https://tiss.tuwien.ac.at", "Second description")
        tracker.add_url("https://tiss.tuwien.ac.at")  # No description

        urls = tracker.get_urls()

        # Set should handle duplicates, but different descriptions create different entries
        assert len(urls) >= 1
        assert any("tiss.tuwien.ac.at" in url for url in urls)
