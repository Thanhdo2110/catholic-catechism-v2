import sys
import os
import json
from pathlib import Path

# Ensure backend root is on Python path when running from scripts/
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))

from app import create_app
from models import db, BibleBook, BibleVerse

def import_dir(path):
    app = create_app()
    with app.app_context():
        created = 0
        files_scanned = 0
        for root_dir, _, files in os.walk(path):
            for fname in sorted(files):
                if not fname.lower().endswith('.json'):
                    continue
                files_scanned += 1
                fpath = os.path.join(root_dir, fname)
                with open(fpath, 'r', encoding='utf-8') as f:
                    try:
                        data = json.load(f)
                    except json.JSONDecodeError:
                        continue
                books = data.get('books') or []
                if not books:
                    continue
                for book in books:
                    name_vi = book.get('name_vi')
                    name_en = book.get('name_en')
                    testament = book.get('testament')
                    order = book.get('book_order') or book.get('order')
                    b = BibleBook(name_vi=name_vi, name_en=name_en, testament=testament, book_order=order)
                    db.session.add(b)
                    db.session.flush()
                    for v in book.get('verses', []):
                        bv = BibleVerse(
                            book_id=b.id,
                            chapter=v.get('chapter'),
                            verse=v.get('verse'),
                            text_vi=v.get('text_vi'),
                            text_en=v.get('text_en'),
                        )
                        db.session.add(bv)
                        created += 1
        db.session.commit()
    print(f'Scanned {files_scanned} JSON files and imported {created} Bible verses from {path}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python import_bible_dir.py path/to/bible/json/dir')
        sys.exit(1)
    import_dir(sys.argv[1])
