#!/usr/bin/env python3
"""Checks an art strip: size, see-through background, one clear gap between poses, each pose inside its own cell. strip.py <file.webp> <poses>"""
import sys
from PIL import Image
f,n=sys.argv[1],int(sys.argv[2]); im=Image.open(f).convert('RGBA'); a=im.getchannel('A'); w,h=im.size; cell=w/n; bad=[]
col=[(a.crop((x,0,x+1,h)).getextrema()[1])>24 for x in range(w)]
for i in range(1,n):
    b=round(i*cell); gap=0
    if col[b] : bad.append(f"pose {i} crosses into pose {i+1}")
    else:
        l=b
        while l>0 and not col[l-1]: l-=1
        r=b
        while r<w-1 and not col[r+1]: r+=1
        gap=r-l+1
        if gap<8: bad.append(f"gap after pose {i} only {gap}px")
cnt=[sum(1 for v in a.crop((x,0,x+1,h)).tobytes() if v>128) for x in range(w)]
for x in range(1,w-1):  # a figure sliced by a straight cut: empty column right beside a tall solid one
    if (cnt[x]>=45 and cnt[x-1]==0) or (cnt[x]>=45 and cnt[x+1]==0): bad.append(f"sliced edge at x={x}, {cnt[x]}px tall")
if h!=460: bad.append(f"height {h}, want 460")
if a.getextrema()[0]!=0: bad.append("background not see-through")
print(f,im.size,"cell %.1f"%cell,"OK" if not bad else "; ".join(bad))
