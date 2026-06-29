import sys
import os
import tempfile
import requests
import zipfile
import io
import json
from urllib.parse import urlparse

from import_bible_dir import import_dir as import_bible_dir
from import_ccc_dir import import_dir as import_ccc_dir

def download_github_zip(repo_url, dest_dir):
    # support https://github.com/user/repo
    parsed = urlparse(repo_url)
    path = parsed.path.strip('/')
    if not path:
        raise ValueError('Invalid repo url')

    for branch in ['master', 'main']:
        download_url = f'https://github.com/{path}/archive/refs/heads/{branch}.zip'
        r = requests.get(download_url, stream=True, timeout=60)
        if r.status_code == 404:
            continue
        r.raise_for_status()

        zip_path = os.path.join(dest_dir, f'{branch}.zip')
        with open(zip_path, 'wb') as f:
            for chunk in r.iter_content(1024 * 16):
                if chunk:
                    f.write(chunk)

        z = zipfile.ZipFile(zip_path)
        z.extractall(dest_dir)
        names = z.namelist()
        top = os.path.commonprefix(names).split('/')[0]
        return os.path.join(dest_dir, top)

    raise ValueError(f'Unable to download GitHub repo archive for {repo_url}')

def download_file(url, dest_path):
    r = requests.get(url, stream=True, timeout=60)
    r.raise_for_status()
    with open(dest_path, 'wb') as f:
        for chunk in r.iter_content(1024*16):
            if chunk:
                f.write(chunk)

def extract_pdf_to_paragraphs(pdf_path, out_json):
    try:
        from PyPDF2 import PdfReader
    except Exception:
        raise
    reader = PdfReader(pdf_path)
    texts = []
    for page in reader.pages:
        txt = page.extract_text() or ''
        texts.append(txt)
    full = '\n'.join(texts)
    # naive split by double newlines
    paras = [p.strip() for p in full.split('\n\n') if p.strip()]
    out = []
    num = 1
    for p in paras:
        out.append({'para_number': num, 'text_vi': p, 'text_en': ''})
        num += 1
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    return out_json

def main():
    # usage: python fetch_and_import.py [options]
    # Example: python fetch_and_import.py --bible-github https://github.com/scrollmapper/bible_databases --ccc-github <repo> --ccc-pdf <url>
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--bible-github')
    parser.add_argument('--ccc-github')
    parser.add_argument('--ccc-pdf')
    args = parser.parse_args()

    tmp = tempfile.mkdtemp()
    print('tmp dir', tmp)

    if args.bible_github:
        print('Downloading bible repo...')
        path = download_github_zip(args.bible_github, tmp)
        # try to find json files under path
        # import all json files under path
        import_bible_dir(path)
        print('Bible import finished')

    if args.ccc_github:
        print('Downloading ccc repo...')
        path = download_github_zip(args.ccc_github, tmp)
        import_ccc_dir(path)
        print('CCC import finished')

    if args.ccc_pdf:
        print('Downloading CCC PDF...')
        pdf_path = os.path.join(tmp, 'ccc.pdf')
        download_file(args.ccc_pdf, pdf_path)
        outjson = os.path.join(tmp, 'ccc_from_pdf.json')
        extract_pdf_to_paragraphs(pdf_path, outjson)
        import_ccc_dir(os.path.dirname(outjson))
        print('PDF import finished')

    print('Done')

if __name__ == '__main__':
    main()
