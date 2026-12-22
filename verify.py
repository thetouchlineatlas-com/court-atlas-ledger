#!/usr/bin/env python3
"""Verify published files and original forecasts; does not prove publication time.

Copyright (c) 2026 The Court Atlas. MIT License:
Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies
of the Software, and to permit persons to whom the Software is furnished to do
so, subject to the following conditions: The above copyright notice and this
permission notice shall be included in all copies or substantial portions of
the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO
EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES
OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE,
ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
DEALINGS IN THE SOFTWARE.
"""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def canonical(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
def check(test,message):
    if not test:raise SystemExit(message)
def main():
    checksums=ROOT/'SHA256SUMS'
    if not checksums.exists():print('No forecast export has been published yet.');return
    count=0
    for line in checksums.read_text().splitlines():
        expected,relative=line.split('  ',1);path=(ROOT/relative).resolve()
        check(path.is_relative_to(ROOT),'Unsafe path: '+relative)
        check(path.is_file() and hashlib.sha256(path.read_bytes()).hexdigest()==expected,'File checksum mismatch: '+relative);count+=1
    ledger=json.loads((ROOT/'ledger.json').read_bytes())
    for row in ledger['records']:
        body={k:v for k,v in row.items() if k not in ('id','sha256','grades','dispositions')}
        raw=canonical(body)
        check(hashlib.sha256(raw).hexdigest()==row['sha256'],'Forecast hash mismatch: '+row['id'])
        check((ROOT/'records'/f"{row['id']}.json").read_bytes()==raw,'Original bytes mismatch: '+row['id'])
    ai=json.loads((ROOT/'ai.json').read_bytes()) if (ROOT/'ai.json').exists() else {'records':[]}
    # ai.json holds summaries: the same record without evidence.sources. The hash covers the complete original in ai-records/.
    for item in ai['records']:
        rid=item['record']['id'];raw=(ROOT/'ai-records'/f'{rid}.json').read_bytes()
        check(hashlib.sha256(raw).hexdigest()==item['sha256'],'AI hash mismatch: '+rid)
        full=json.loads(raw)
        check(canonical(full)==raw,'AI original is not canonical JSON: '+rid)
        full['evidence'].pop('sources',None)
        check(canonical(full)==canonical(item['record']),'AI summary differs from the original: '+rid)
    print(f"Verified {count} files, {len(ledger['records'])} statistical forecasts and {len(ai['records'])} AI forecasts.")
if __name__=='__main__':main()
