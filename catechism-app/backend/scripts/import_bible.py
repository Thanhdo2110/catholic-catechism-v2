import sys
import json
from app import create_app
from models import db, BibleBook, BibleVerse

def import_bible(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    app = create_app()
    with app.app_context():
        created = 0
        for book in data.get('books', []):
            name_vi = book.get('name_vi')
            name_en = book.get('name_en')
            testament = book.get('testament')
            order = book.get('book_order')
            b = BibleBook(name_vi=name_vi, name_en=name_en, testament=testament, book_order=order)
            db.session.add(b)
            db.session.flush()
            for v in book.get('verses', []):
                bv = BibleVerse(book_id=b.id, chapter=v.get('chapter'), verse=v.get('verse'), text_vi=v.get('text_vi'), text_en=v.get('text_en'))
                db.session.add(bv)
                created += 1
        db.session.commit()
    print(f'Imported {created} verses')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python import_bible.py path/to/bible.json')
        sys.exit(1)
    import_bible(sys.argv[1])
