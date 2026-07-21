import httpx
import trafilatura
from bs4 import BeautifulSoup

from backend.schemas.product import Product
from backend.services.llm_factory import get_llm


class PageExtractor:
    def __init__(self):
        self.llm = get_llm()

    def _download_text(self, url: str):
        try:
            response = httpx.get(
                url,
                timeout=15,
                follow_redirects=True,
                headers={
                    "User-Agent": "Mozilla/5.0"
                },
            )

            html = response.text

            extracted = trafilatura.extract(html)

            if extracted:
                return extracted

            soup = BeautifulSoup(html, "html.parser")
            return soup.get_text(" ", strip=True)

        except Exception as e:
            print(f"[Extractor Error] {url} -> {e}")
            return None

    def extract(self, urls):
        products = []

        for url in urls:
            print(f"[Extract] {url}")

            text = self._download_text(url)

            if not text:
                continue

            prompt = f"""
You are extracting information for an AI procurement system.

Extract information ONLY if the page describes ONE laptop product.

Return ONLY:

NOT_A_PRODUCT

if the page is:

- a search results page
- a category page
- a buying guide
- a blog/article
- a YouTube page
- a forum
- a comparison page
- or is not about a single laptop.

Otherwise return EXACTLY:

Name:
Seller:
Price:
Availability:
CPU:
RAM:
GPU:

Page:

{text[:12000]}
"""

            try:
                response = self.llm.invoke(prompt)

                answer = response.content

                if isinstance(answer, list):
                    answer = answer[0]["text"]

                print("=" * 80)
                print(answer)
                print("=" * 80)

                if "NOT_A_PRODUCT" in answer:
                    continue

                data = {}

                for line in answer.splitlines():
                    if ":" not in line:
                        continue

                    key, value = line.split(":", 1)
                    data[key.strip()] = value.strip()

                price_str = (
                    data.get("Price", "0")
                    .replace("₹", "")
                    .replace("$", "")
                    .replace(",", "")
                    .strip()
                )

                try:
                    price = float(price_str)
                except ValueError:
                    price = 0.0

                products.append(
                    Product(
                        name=data.get("Name", "Unknown Product"),
                        seller=data.get("Seller", "Unknown"),
                        price=price,
                        availability=data.get(
                            "Availability",
                            "Unknown",
                        ),
                        specifications={
                            "CPU": data.get("CPU", ""),
                            "RAM": data.get("RAM", ""),
                            "GPU": data.get("GPU", ""),
                        },
                        product_url=url,
                        image_url=None,
                        source="Web",
                    )
                )

            except Exception as e:
                print(f"[LLM Extract Error] {url} -> {e}")

        return products