from backend.schemas.product import Product


class MarketplaceConnector:

    def search(self, products: list[Product]) -> list[Product]:

        for product in products:
            print(f"[Marketplace] {product.name}")

        return products