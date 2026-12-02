# ============================================================================
# Day 23: Seed Products Data & In-Memory Storage
# ============================================================================

from typing import List, Dict, Optional

# Initial catalog representing realistic developer and office gear
INITIAL_PRODUCTS: List[Dict] = [
    {
        "id": 1,
        "sku": "PRD-101",
        "title": "Ergonomic Mechanical Keyboard",
        "description": "Hot-swappable tactile switches with custom RGB and sound dampening foam.",
        "price": 149.99,
        "category": "Hardware",
        "in_stock": True,
        "stock_quantity": 35,
        "tags": ["peripherals", "keyboard", "ergonomic"],
        "created_at": "2026-11-20T10:00:00Z"
    },
    {
        "id": 2,
        "sku": "PRD-102",
        "title": "Ultra-Wide 4K IPS Monitor 34\"",
        "description": "144Hz refresh rate, USB-C 90W power delivery, 99% sRGB color accuracy.",
        "price": 649.00,
        "category": "Displays",
        "in_stock": True,
        "stock_quantity": 12,
        "tags": ["monitor", "4k", "workspace"],
        "created_at": "2026-11-21T11:30:00Z"
    },
    {
        "id": 3,
        "sku": "PRD-103",
        "title": "Wireless Noise Cancelling Headphones",
        "description": "Active noise cancellation with 40-hour battery life and multi-point Bluetooth.",
        "price": 279.50,
        "category": "Audio",
        "in_stock": True,
        "stock_quantity": 48,
        "tags": ["audio", "wireless", "anc"],
        "created_at": "2026-11-22T09:15:00Z"
    },
    {
        "id": 4,
        "sku": "PRD-104",
        "title": "Motorized Standing Desk Frame",
        "description": "Dual-motor height adjustable sit-stand desk with 4 memory presets and collision detection.",
        "price": 389.00,
        "category": "Furniture",
        "in_stock": False,
        "stock_quantity": 0,
        "tags": ["desk", "ergonomics", "furniture"],
        "created_at": "2026-11-23T14:45:00Z"
    },
    {
        "id": 5,
        "sku": "PRD-105",
        "title": "Thunderbolt 4 Quad-Display Dock",
        "description": "40Gbps bandwidth, 100W laptop charging, dual HDMI, dual DisplayPort, and 2.5GbE LAN.",
        "price": 219.99,
        "category": "Hardware",
        "in_stock": True,
        "stock_quantity": 20,
        "tags": ["dock", "thunderbolt", "hardware"],
        "created_at": "2026-11-24T16:20:00Z"
    }
]


class ProductRepository:
    """In-memory data store for product records."""

    def __init__(self):
        self._products: List[Dict] = [p.copy() for p in INITIAL_PRODUCTS]
        self._next_id = max(p["id"] for p in self._products) + 1

    def list_all(self) -> List[Dict]:
        return self._products

    def get_by_id(self, product_id: int) -> Optional[Dict]:
        for p in self._products:
            if p["id"] == product_id:
                return p
        return None

    def create(self, product_dict: Dict) -> Dict:
        product_dict["id"] = self._next_id
        product_dict["sku"] = f"PRD-{100 + self._next_id}"
        self._next_id += 1
        self._products.append(product_dict)
        return product_dict

    def reset_defaults(self):
        self._products = [p.copy() for p in INITIAL_PRODUCTS]
        self._next_id = max(p["id"] for p in self._products) + 1


db = ProductRepository()
