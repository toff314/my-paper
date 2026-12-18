import re, requests
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"
for url in ["https://cloud.tencent.com/document/product/436",
            "https://help.aliyun.com/zh/oss/",
            "https://docs.aws.amazon.com/AmazonS3/latest/userguide/"]:
    try:
        r=requests.get(url,headers={"User-Agent":UA},timeout=25); r.encoding=r.apparent_encoding
    except Exception as e:
        print(url,"ERR",e); continue
    hrefs=re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', r.text, re.S)
    out=[(re.sub(r'(?s)<[^>]+>','',t).strip(),h) for h,t in hrefs]
    out=[(t,h) for t,h in out if len(t)>3]
    print(url, r.status_code, len(r.text), 'links', len(out))
    for t,h in out[:5]: print('   ', t[:40], '|', h[:90])
