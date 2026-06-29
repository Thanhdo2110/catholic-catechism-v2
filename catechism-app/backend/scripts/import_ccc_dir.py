import sys
import os
import json
from pathlib import Path

# Ensure backend root is on Python path when running from scripts/
root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))

from app import create_app
from models import db, CCCParagraph

def import_dir(path):
    app = create_app()
    with app.app_context():
        total = 0
        for fname in sorted(os.listdir(path)):
            if not fname.lower().endswith('.json'):
                continue
            fpath = os.path.join(path, fname)
            with open(fpath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            for item in data:
                num = int(item.get('para_number'))
                text_vi = item.get('text_vi')
                text_en = item.get('text_en')
                p = CCCParagraph.query.filter_by(para_number=num).first()
                if p:
                    p.text_vi = text_vi
                    p.text_en = text_en
                else:
                    p = CCCParagraph(para_number=num, text_vi=text_vi, text_en=text_en)
                    db.session.add(p)
                total += 1
        db.session.commit()
    print(f'Imported/updated {total} CCC paragraphs from {path}')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python import_ccc_dir.py path/to/ccc/json/dir')
        sys.exit(1)
    import_dir(sys.argv[1])
