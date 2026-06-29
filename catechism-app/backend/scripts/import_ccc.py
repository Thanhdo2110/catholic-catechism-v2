import sys
import json
from app import create_app
from models import db, CCCParagraph

def import_ccc(path):
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    app = create_app()
    with app.app_context():
        count = 0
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
            count += 1
        db.session.commit()
    print(f'Imported/updated {count} CCC paragraphs')

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python import_ccc.py path/to/ccc.json')
        sys.exit(1)
    import_ccc(sys.argv[1])
