from tavily import TavilyClient

from backend.config.settings import settings


class SearchConnector:

    def __init__(self):
        self.client = TavilyClient(
            api_key=settings.TAVILY_API_KEY.get_secret_value()
        )

    def _is_valid_product_url(self, url: str) -> bool:
        """
        Filter out search pages, category pages,
        videos, forums, etc.
        """

        if not url:
            return False

        url = url.lower()

        bad_patterns = [
            "youtube.com",
            "youtu.be",
            "reddit.com",
            "quora.com",
            "/search",
            "/browse",
            "/stores/",
            "/collections/",
            "/category/",
            "/categories/",
            "/q/",
            "/s?",
            "?k=",
            "&k=",
            "/list",
            "/best-",
            "/top-",
        ]

        for pattern in bad_patterns:
            if pattern in url:
                return False

        return True

    def search(self, research_plan):

        urls = []

        for task in research_plan.search_tasks:

            print(f"[Search] {task.query}")

            query = task.query

            # Improve Amazon searches
            if "amazon" in query.lower():
                query = (
                    query.replace("on Amazon", "")
                    + " site:amazon.in"
                )

            # Improve Flipkart searches
            elif "flipkart" in query.lower():
                query = (
                    query.replace("on Flipkart", "")
                    + " site:flipkart.com"
                )

            # Manufacturer search
            elif "manufacturer" in query.lower():
                query = (
                    query.replace("on Manufacturer Website", "")
                    + " site:asus.com OR site:lenovo.com "
                      "OR site:hp.com OR site:acer.com "
                      "OR site:msi.com OR site:dell.com"
                )

            response = self.client.search(
                query=query,
                search_depth="advanced",
                max_results=10,
                include_raw_content=False,
            )

            for result in response.get("results", []):

                url = result.get("url")

                if not self._is_valid_product_url(url):
                    continue

                if url not in urls:
                    print(f"   ✓ {url}")
                    urls.append(url)

        return urls