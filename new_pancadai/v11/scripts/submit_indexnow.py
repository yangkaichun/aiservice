#!/usr/bin/env python3
"""Notify IndexNow about changed canonical URLs, after production deployment.
Dry run by default; --submit first verifies the live host ownership file.
Example: python3 scripts/submit_indexnow.py --urls-file changed-urls.txt --submit --output receipt.json
A 200/202 receipt confirms submission, never search inclusion or AI citation.
"""
import argparse,datetime,json,re,subprocess,tempfile
from pathlib import Path
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]

def prepare(urls_file):
    config=json.loads((ROOT/'scripts/indexnow-config.json').read_text())
    assert config['host']=='www.pancad.ai' and config['endpoint']=='https://api.indexnow.org/indexnow'
    filename=config['keyFile']
    assert Path(filename).name==filename
    key=(ROOT/filename).read_text(encoding='utf-8').strip()
    assert re.fullmatch(r'[a-f0-9]{32}',key) and filename==key+'.txt'
    allowed={n.text for n in ET.parse(ROOT/'sitemap.xml').iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
    urls=list(dict.fromkeys(line.strip() for line in urls_file.read_text().splitlines() if line.strip() and not line.lstrip().startswith('#')))
    assert 1<=len(urls)<=10000, 'Supply 1–10000 changed URLs'
    for url in urls:
        p=urlsplit(url)
        assert p.scheme=='https' and p.netloc==config['host'] and not p.fragment and not p.query and url in allowed, 'URL must be an existing canonical sitemap entry'
    return config,{'host':config['host'],'key':key,'keyLocation':'https://'+config['host']+'/'+filename,'urlList':urls}

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--urls-file',type=Path,required=True)
    ap.add_argument('--submit',action='store_true')
    ap.add_argument('--output',type=Path)
    args=ap.parse_args()
    config,payload=prepare(args.urls_file)
    report={'time_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'host':config['host'],'endpoint':config['endpoint'],'urls':payload['urlList'],'mode':'submit' if args.submit else 'dry-run','submitted':False,'indexed_or_cited_verified':False}
    if args.submit:
        assert args.output, '--output is required to retain a submission receipt'
        with tempfile.TemporaryDirectory(prefix='pancad-indexnow-') as tmp:
            tmp=Path(tmp);body=tmp/'ownership.txt'
            r=subprocess.run(['curl','-sS','--max-time','30','-o',str(body),'-w','%{http_code}',payload['keyLocation']],capture_output=True,text=True)
            report['ownership_status']=r.stdout
            assert r.returncode==0 and r.stdout=='200' and body.read_text().strip()==payload['key'], 'Production verification file must directly return HTTP 200 and the matching key'
            request=tmp/'request.json';request.write_text(json.dumps(payload))
            response=tmp/'response.txt';headers=tmp/'headers.txt'
            r=subprocess.run(['curl','-sS','--max-time','45','-X','POST','-H','Content-Type: application/json; charset=utf-8','--data-binary','@'+str(request),'-D',str(headers),'-o',str(response),'-w','%{http_code}',config['endpoint']],capture_output=True,text=True)
            report['http_status']=r.stdout
            report['response']=response.read_text() if response.exists() else ''
            report['response_headers']=headers.read_text() if headers.exists() else ''
            report['error']=r.stderr if r.returncode else None
            report['submitted']=r.returncode==0 and r.stdout in ('200','202')
            report['receipt_meaning']='accepted; key validation may be pending' if r.stdout=='202' else 'received; indexing and AI citation are not guaranteed'
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True);args.output.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('response','response_headers')},ensure_ascii=False,indent=2))
    if args.submit and not report['submitted']:raise SystemExit(1)

if __name__=='__main__':main()
