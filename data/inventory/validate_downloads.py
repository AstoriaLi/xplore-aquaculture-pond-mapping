"""Verify official archive sizes, ZIP CRCs, and record file metadata without extraction."""
import hashlib
import io
import json
from pathlib import Path
import re
import time
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'inventory'
sources = json.loads((OUT / 'aquaculture_earth_sources.json').read_text())
manifest = []
deadline = time.monotonic() + 1800
pending = list(sources)
while pending and time.monotonic() < deadline:
    for source in list(pending):
        url = source['url']
        path = ROOT / 'aquaculture_earth' / url.rsplit('/', 1)[-1]
        expected = int(re.search(r'Content-Length: (\d+)', source['headers'], re.I)[1])
        if not path.exists() or path.stat().st_size != expected:
            continue
        with zipfile.ZipFile(path) as archive:
            bad = archive.testzip()
            if bad:
                raise RuntimeError(f'CRC failed: {path}: {bad}')
            names = archive.namelist()
            docs = {}
            for name in names:
                if name.lower().endswith('.docx') and 'read' in name.lower():
                    with zipfile.ZipFile(io.BytesIO(archive.read(name))) as doc:
                        xml = ET.fromstring(doc.read('word/document.xml'))
                    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
                    docs[name] = '\n'.join(''.join(t.text or '' for t in p.findall('.//w:t', ns)) for p in xml.findall('.//w:p', ns))
                elif name.lower().endswith(('.prj', '.tfw', '.txt')):
                    docs[name] = archive.read(name).decode('utf-8', errors='replace')
            record = {
                'country': url.split('/')[-2], 'source_url': url,
                'path': str(path), 'bytes': expected,
                'uncompressed_bytes': sum(i.file_size for i in archive.infolist()),
                'zip_crc_verified': True,
                'members': names,
                'tif_count': sum(n.lower().endswith('.tif') for n in names),
                'documentation': docs,
            }
        h = hashlib.sha256()
        with path.open('rb') as handle:
            for block in iter(lambda: handle.read(8 * 1024 * 1024), b''):
                h.update(block)
        record['sha256'] = h.hexdigest()
        manifest.append(record)
        pending.remove(source)
        (OUT / 'download_manifest.json').write_text(json.dumps(manifest, indent=2))
        print(f"VERIFIED {record['country']}: {expected:,} bytes, {record['tif_count']} GeoTIFFs", flush=True)
    if pending:
        time.sleep(10)
if pending:
    raise RuntimeError(f'{len(pending)} archives remain incomplete')
print(f"ALL VERIFIED: {len(manifest)} archives, {sum(r['bytes'] for r in manifest):,} bytes, {sum(r['tif_count'] for r in manifest)} GeoTIFFs", flush=True)
