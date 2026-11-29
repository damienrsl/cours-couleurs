import sys,json,re,urllib.parse,urllib.request,html
def q(term,n=10):
    u="https://commons.wikimedia.org/w/api.php?"+urllib.parse.urlencode({"action":"query","format":"json","generator":"search","gsrnamespace":6,"gsrsearch":term+" filetype:bitmap","gsrlimit":n,"prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":1000})
    r=urllib.request.Request(u,headers={"User-Agent":"damien-cours/1.0"})
    d=json.load(urllib.request.urlopen(r,timeout=25))
    out=[]
    for p in d.get("query",{}).get("pages",{}).values():
        i=p["imageinfo"][0]; m=i.get("extmetadata",{})
        lic=m.get("LicenseShortName",{}).get("value","?"); art=re.sub("<[^>]+>","",html.unescape(m.get("Artist",{}).get("value","?")))[:40]
        if i["width"]>=1000 and i["width"]>=i["height"]*0.95 and ("CC" in lic or "Public" in lic or "PD" in lic):
            out.append((p["title"][5:70],i["width"],i["height"],lic,art,i["thumburl"]))
    return out
for t in sys.argv[1:]:
    print("##",t)
    for k,o in enumerate(q(t)): print(k,"|".join(map(str,o)))
