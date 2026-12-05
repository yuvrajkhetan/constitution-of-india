#!/bin/bash
URL=${1:-http://localhost:8766/preview.html}
mkdir -p lh; : > lh/fail
for ff in mobile desktop; do CHROME_PATH=/opt/pw-browsers/chromium timeout 300 lighthouse "$URL" --quiet --chrome-flags="--headless=new --no-sandbox --proxy-server=direct://" $( [ $ff = desktop ] && echo --preset=desktop ) --output=json --output-path=lh/$ff.json >/dev/null 2>&1; python3 -c "
import json;r=json.load(open('lh/$ff.json'))
sc={k:round(v['score']*100) for k,v in r['categories'].items()}
print('$ff', sc)
open('lh/fail','a').write('' if sc.get('accessibility')==100 else '$ff accessibility '+str(sc.get('accessibility'))+'\\n')
for a in r['audits'].values():
  if a.get('score') is not None and a['score']<0.9 and a.get('scoreDisplayMode') in ('binary','numeric','metricSavings'): print('  ',a['id'],a.get('score'),a.get('displayValue',''))
print('  FCP',r['audits']['first-contentful-paint']['displayValue'],'LCP',r['audits']['largest-contentful-paint']['displayValue'],'TBT',r['audits']['total-blocking-time']['displayValue'],'CLS',r['audits']['cumulative-layout-shift']['displayValue'],'SI',r['audits']['speed-index']['displayValue'])
"; done
[ -s lh/fail ] && { cat lh/fail; exit 1; }
exit 0
