import re,glob,sys
sys.path.insert(0,'_tools'); import icons2
SIG={n:b[:60] for n,b in icons2.ICONS.items()}
bad=0; tot=0
for f in sorted(glob.glob('*.html')):
    s=open(f,encoding='utf-8').read()
    # count each icon occurrence per page, but ignore the nav/header (same on all pages)
    body=re.sub(r'<header.*?</header>','',s,flags=re.S)
    seen={}
    for n,sig in SIG.items():
        c=body.count(sig)
        if c: seen[n]=c
    tot+=1
    dups={n:c for n,c in seen.items() if c>1}
    if dups:
        bad+=1
        print(f, dups)
print('pages',tot,'pages_with_dupes',bad)
