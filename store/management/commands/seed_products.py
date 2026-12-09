from django.core.management.base import BaseCommand
from store.models import Product

SAMPLES = [
    {
        "name": "Orbit Wireless Headphones",
        "slug": "orbit-wireless-headphones",
        "description": "Immersive everyday audio with a clean silhouette, soft-touch finish and long-lasting comfort. A focused sound companion for work, travel and everything between.",
        "price": "3499.00", "category": "tech", "stock": 18, "featured": True,
        "image_url": "https://images.unsplash.com/photo-150 wireless?auto=format&fit=crop&w=900&q=85".replace("photo-150 wireless", "photo-1505740420928-5e560c06d30e"),
    },
    {
        "name": "Mono Everyday Backpack",
        "slug": "mono-everyday-backpack",
        "description": "A versatile carry-all with considered storage, durable materials and a minimal profile. Designed to move from weekday commutes to spontaneous weekends.",
        "price": "2299.00", "category": "style", "stock": 24, "featured": True,
        "image_url": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&w=900&q=85",
    },
    {
        "name": "Arc Desk Lamp",
        "slug": "arc-desk-lamp",
        "description": "Sculptural lighting for a calmer workspace. Its timeless shape and warm glow make late-night ideas feel a little brighter.",
        "price": "1899.00", "category": "home", "stock": 12, "featured": True,
        "image_url": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?auto=format&fit=crop&w=900&q=85",
    },
    {
        "name": "Studio Ceramic Bottle",
        "slug": "studio-ceramic-bottle",
        "description": "A tactile reusable bottle with a refined matte finish. A small upgrade to the everyday ritual of staying hydrated.",
        "price": "899.00", "category": "life", "stock": 30, "featured": False,
        "image_url": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?auto=format&fit=crop&w=900&q=85",
    },
    {
        "name": "Pulse Smart Watch",
        "slug": "pulse-smart-watch",
        "description": "Keep your day in rhythm with a crisp display, useful activity insights and a comfortable strap made for all-day wear.",
        "price": "4999.00", "category": "tech", "stock": 9, "featured": False,
        "image_url": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=85",
    },
    {
        "name": "Forma Minimal Sneakers",
        "slug": "forma-minimal-sneakers",
        "description": "An understated everyday sneaker built around clean lines and easy styling. A versatile essential for your rotation.",
        "price": "2799.00", "category": "style", "stock": 16, "featured": False,
        "image_url": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=900&q=85",
    },
]

class Command(BaseCommand):
    help = "Add demo products to NOVA CART."

    def handle(self, *args, **options):
        if Product.objects.exists():
            self.stdout.write(self.style.WARNING("Products already exist. No demo products were added."))
            return
        for item in SAMPLES:
            Product.objects.create(**item)
        self.stdout.write(self.style.SUCCESS(f"Added {len(SAMPLES)} demo products."))
