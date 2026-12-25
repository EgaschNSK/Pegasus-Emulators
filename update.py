import json, os, urllib.request, re
from pathlib import Path
sources = {"PS5SX3":"Swordpdf/PS5SX3","PS5SX2":"Swordpdf/PS5SX2","PS5SXP":"Swordpdf/PS5SXP"}
packages=[]
manual=[]
for name, repo in sources.items():
    req=urllib.request.Request("https://api.github.com/repos/"+repo+"/releases/latest",headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Accept":"application/vnd.github+json"})
    with urllib.request.urlopen(req,timeout=60) as response:
        release=json.load(response)
    for asset in release["assets"]:
        filename=asset["name"]
        url=asset["browser_download_url"]
        digest=asset.get("digest") or ""
        if filename.lower().endswith((".pkg",".ffpfsc")) and re.fullmatch(r"sha256:[0-9a-f]{64}",digest):
            packages.append(dict(titleId="EMU"+str(len(packages)+1).zfill(6),title=name+" - "+filename,version=release["tag_name"],author=repo.split("/")[0],category=filename.rsplit(".",1)[1].upper(),description="Upstream emulator release",checksum=digest[7:],filename=filename,downloadLinks=[dict(name="GitHub",url=url)]))
        else:
            manual.append(dict(title=name,version=release["tag_name"],filename=filename,url=url))
Path("catalog.json").write_text(json.dumps(dict(name="Pegasus Emulators",description="Official upstream compatible emulator packages",packages=packages),indent=2)+"\n")
Path("manual-downloads.json").write_text(json.dumps(manual,indent=2)+"\n")
