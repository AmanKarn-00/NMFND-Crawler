import time
import random
import shutil
from datetime import datetime
from pathlib import Path
from datasets import load_dataset
from database.database import Database

def get_random_real_image(real_img_dir):
    """Picks a random .jpg from the real images folder to use as a synthesized fake news image."""
    try:
        images = list(Path(real_img_dir).glob("*.jpg"))
        if not images:
            return None
        return random.choice(images)
    except Exception as e:
        print(f"[!] Error reading real images: {e}")
        return None

def synthesize_fake_news():
    print("=" * 60)
    print("SYNTHESIZING MULTIMODAL FAKE NEWS DATASET (SELF-SAMPLING)")
    print("=" * 60)

    print("[*] Loading HuggingFace Dataset: chhatramani/nepali-fake-news-dataset-v1...")
    ds = load_dataset("chhatramani/nepali-fake-news-dataset-v1", split="train")
    
    # Filter only FAKE news
    fake_items = [row for row in ds if row['label'] == 'FAKE']
    print(f"[*] Found {len(fake_items)} Fake News items in dataset.")

    db = Database()
    
    real_img_dir = Path("data/images/real")
    fake_img_dir = Path("data/images/fake")
    fake_img_dir.mkdir(parents=True, exist_ok=True)
    
    success_count = 0

    for i, item in enumerate(fake_items):
        headline = item.get('headline', '').strip()
        body = item.get('body', '').strip()
        
        if not headline or not body:
            continue

        fake_url = f"https://huggingface.co/datasets/chhatramani/fake-news/{i}"

        if db.article_exists(fake_url):
            # Print silently skipped to avoid spamming the console
            continue

        # 1. Get random real image
        real_img_path = get_random_real_image(real_img_dir)
        
        image_name = ""
        image_url = ""
        
        if real_img_path:
            article_number = db.total_articles() + 1
            image_name = f"{article_number:06}.jpg"
            fake_img_path = fake_img_dir / image_name
            
            try:
                # Copy the real image into the fake folder
                shutil.copy2(real_img_path, fake_img_path)
                image_url = "synthesized_from_real"
            except Exception as e:
                print(f"[!] Error copying image: {e}")
                image_name = ""
        
        # 2. Insert into DB
        success = db.insert_news(
            source="HF: chhatramani/nepali-fake-news",
            url=fake_url,
            title=headline,
            article=body,
            image_name=image_name,
            image_url=image_url,
            publish_date=datetime.now().isoformat(),
            category="Fake News",
            label="Fake"
        )

        if success:
            success_count += 1
            # Print progress every 100 items to avoid charmap crashes and console spam
            if success_count % 100 == 0:
                print(f"  -> [OK] Synthesized {success_count} fake news multimodal pairs...")
        else:
            print(f"  -> [X] Failed to save DB at item {i}.")

    db.close()
    print("=" * 60)
    print(f"Synthesis Complete! Successfully added {success_count} fake news items.")

if __name__ == "__main__":
    synthesize_fake_news()
