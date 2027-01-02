import sys,os,subprocess,math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from plan import plan,FPS
F="/usr/share/fonts/opentype/inter/"
def ft(n,s): return ImageFont.truetype(F+n+".otf",s)
AM=(244,182,86); WH=(255,252,246); W,H=1920,1080
GREEN={"30661292","28156022","19078996","30261611","7868025","34743198","34743199","34743200","34743201","8451567","2342260","37122823","37122826"}
def spaced(d,xy,t,f,fill,sp):
    x,y=xy
    for c in t: d.text((x,y),c,font=f,fill=fill); x+=d.textlength(c,font=f)+sp
def shade(im,y0,h,a):
    g=np.zeros((H,W),np.float32); ys=np.arange(H); g[:]=np.clip((ys-y0)/h,0,1)[:,None]**1.3*a
    s=Image.new("RGBA",(W,H),(8,6,4,0)); s.putalpha(Image.fromarray(g.astype(np.uint8))); return Image.alpha_composite(im,s)
def chapter(ch):
    im=shade(Image.new("RGBA",(W,H),(0,0,0,0)),560,520,190); d=ImageDraw.Draw(im)
    spaced(d,(120,800),ch[0],ft("Inter-SemiBold",34),AM+(255,),7)
    d.text((114,842),ch[1],font=ft("InterDisplay-Bold",98),fill=WH+(255,)); return im
def lower(ov):
    a,c=ov.split("|"); im=shade(Image.new("RGBA",(W,H),(0,0,0,0)),700,380,170); d=ImageDraw.Draw(im)
    d.rectangle((120,892,125,986),fill=AM+(255,))
    d.text((150,886),a,font=ft("Inter-Medium",34),fill=(235,226,210,255)); d.text((149,928),c,font=ft("InterDisplay-Bold",54),fill=WH+(255,)); return im
def title():
    im=Image.new("RGBA",(W,H),(8,6,4,105)); d=ImageDraw.Draw(im)
    f=ft("InterDisplay-Black",210); d.text((W/2,500),"18 MONTHS",font=f,fill=WH+(255,),anchor="mm")
    d.text((W/2,655),"A cheetah mother against the odds",font=ft("Inter-Medium",48),fill=AM+(255,),anchor="mm")
    d.text((W/2,1000),"One story, filmed with many different cheetahs, some in parks and zoos. The facts are real.",font=ft("Inter-Medium",32),fill=(240,234,222,255),anchor="mm"); return im
def end():
    im=Image.new("RGBA",(W,H),(8,6,4,120)); d=ImageDraw.Draw(im)
    d.text((W/2,150),"RelateRipples",font=ft("InterDisplay-Bold",92),fill=WH+(255,),anchor="mm")
    d.text((W/2,235),"Real animals. Real facts.",font=ft("Inter-Medium",40),fill=AM+(255,),anchor="mm"); return im
# ---- graphics
def bg(id_,ss):
    p=f"bg_{id_}.png"
    if not os.path.exists(p): subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error","-ss",str(ss),"-i",f"../raw/{id_}.mp4","-frames:v","1","-vf","scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080",p],check=True)
    im=Image.open(p).convert("RGB").filter(ImageFilter.GaussianBlur(26)); return Image.blend(im,Image.new("RGB",im.size,(14,10,7)),.74)
ez=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x)))
mix=lambda a,b,k:tuple(int(a[i]+(b[i]-a[i])*k) for i in range(3))
BGC=(30,23,17)
def head(d,a,c,k):
    d.text((W/2,120),a,font=ft("InterDisplay-Bold",66),fill=mix(BGC,WH,k),anchor="mm")
    if c: d.text((W/2,1010),c,font=ft("Inter-Regular",28),fill=mix(BGC,(190,178,160),k),anchor="mm")
def g_dots(t,T,im):
    d=ImageDraw.Draw(im); head(d,"125 cheetah cubs","Serengeti Plains study. 4.8% survived to adolescence.",ez(t/.6))
    keep={17,38,56,71,92,110}; k=ez((t-T*.42)/(T*.28))
    for i in range(125):
        x=335+(i%25)*52; y=300+(i//25)*118
        a=ez((t-.15-i*.008)/.4); col=mix(BGC,(238,214,170),a)
        if i in keep: col=mix(col,AM,k); r=15+5*k
        else: col=mix(col,(74,62,50),k); r=15-3*k
        d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    if k>0: d.text((W/2,915),"About 6 survived",font=ft("InterDisplay-Bold",72),fill=mix(BGC,AM,k),anchor="mm")
def g_lions(t,T,im):
    d=ImageDraw.Draw(im); head(d,"Who was blamed for the cub deaths?","Serengeti Plains study. Lions 78.2% of deaths.",ez(t/.6)); k=ez((t-2.0)/2.2)
    x0,x1=260,1660; y=500; h=130; L=x0+(x1-x0)*.782
    d.rounded_rectangle((x0,y,x1,y+h),22,fill=(70,58,46)); d.rounded_rectangle((x0,y,x0+max(44,(L-x0)*k),y+h),22,fill=AM)
    d.text((x0,y-64),"Lions",font=ft("InterDisplay-Bold",56),fill=mix(BGC,AM,ez(t/.8)),anchor="lm"); d.text((x1,y-64),"Everything else",font=ft("Inter-Medium",40),fill=mix(BGC,(200,188,170),ez((t-1.6)/.6)),anchor="rm")
    d.text((x0,y+h+90),f"{round(78*k)}%",font=ft("InterDisplay-Black",120),fill=WH,anchor="lm")
def g_run(t,T,im):
    d=ImageDraw.Draw(im); head(d,"367 wild cheetah runs, tracked by GPS","Royal Veterinary College study, Botswana, published in Nature in 2013",ez(t/.6))
    def bar(y,lab,val,frac,t0,col):
        k=ez((t-t0)/1.3); a=ez((t-t0)/.5)
        if a<=0: return
        d.text((260,y-52),lab,font=ft("Inter-Medium",42),fill=mix(BGC,(225,214,196),a),anchor="lm")
        d.rounded_rectangle((260,y,260+max(60,1050*frac*k),y+70),16,fill=mix(BGC,col,a)); d.text((260+max(60,1050*frac*k)+30,y+35),val,font=ft("InterDisplay-Bold",62),fill=mix(BGC,WH,a),anchor="lm")
    bar(320,"Fastest run","58 mph",1,T*.13,AM); bar(560,"A typical chase","about 30 mph",.5,T*.43,(222,140,92)); bar(800,"Average distance (football field = 100 yards)","190 yards",.62,T*.58,(160,176,120))
def g_four(t,T,im):
    d=ImageDraw.Draw(im); head(d,"How often does a hunt end in a meal?","GPS collar study, about 26% of 367 runs",ez(t/.5)); k=ez((t-T*.3)/(T*.25))
    for i in range(4):
        x=480+i*320; a=ez((t-.15*i)/.5); r=105; col=mix(BGC,(120,102,84),a)
        if i==0: col=mix(col,AM,k)
        if i==0 and k>0 or False: d.ellipse((x-r,420,x+r,420+2*r),fill=col)
        else: d.ellipse((x-r,420,x+r,420+2*r),outline=col,width=8)
    d.text((W/2,790),"About 1 run in 4",font=ft("InterDisplay-Bold",84),fill=mix(BGC,AM,k),anchor="mm")
def g_range(t,T,im):
    d=ImageDraw.Draw(im); head(d,"Wild cheetahs","Cheetah Conservation Fund. Smithsonian for the 1900 estimate.",ez(t/.5))
    k=ez((t-.1)/.9); m=ez((t-1.0)/1.2); u=ez((t-5.3)/.7)
    d.text((W/2,910),"Gone from about 90% of their old range",font=ft("InterDisplay-Bold",54),fill=mix(BGC,(235,226,210),u),anchor="mm")
    d.text((500,360),"Around 1900",font=ft("Inter-Medium",42),fill=mix(BGC,(225,214,196),k),anchor="mm"); d.text((1420,360),"Today",font=ft("Inter-Medium",42),fill=mix(BGC,(225,214,196),m),anchor="mm")
    def circ(cx,r,c): d.ellipse((cx-r,620-r,cx+r,620+r),fill=c)
    circ(500,210*k,(150,122,84)); circ(1420,210*math.sqrt(.07)*m,AM)
    d.text((500,620),"100,000",font=ft("InterDisplay-Bold",80),fill=mix((150,122,84),WH,k),anchor="mm"); d.text((1420,760),"Fewer than 7,000",font=ft("InterDisplay-Bold",72),fill=mix(BGC,AM,m),anchor="mm")
G=dict(dots=(g_dots,"33660362",4),lions=(g_lions,"15747578",4),run=(g_run,"30972324",10),four=(g_four,"37399013",4),range=(g_range,"33660356",3))
def graphic(name,n,out):
    fn,i,ss=G[name]; base=bg(i,ss)
    p=subprocess.Popen(["ffmpeg","-nostdin","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","25","-i","-","-threads","1","-c:v","libx264","-preset","ultrafast","-crf","10","-pix_fmt","yuv420p",out],stdin=subprocess.PIPE)
    for f in range(n): im=base.copy(); fn(f/25,n/25,im); p.stdin.write(im.tobytes())
    p.stdin.close(); p.wait()
GR="curves=master='0/0 .22/.185 .5/.5 .78/.815 1/1',colorbalance=rs=-.015:bs=.03:rh=.035:bh=-.045"
def soft(i): return 5<=i<=13 or 50<=i<=55 or i>=62
def block(b,last,nextch):
    import json,hashlib,gfx,cv2; cv2.setNumThreads(1)
    i=b["i"]; out=f"seg2/{i:02d}.mp4"; key=hashlib.md5((json.dumps(b,sort_keys=True,default=str)+str(nextch)+"v3").encode()).hexdigest(); kf=out+".key"
    if os.path.exists(out) and os.path.exists(kf) and open(kf).read()==key: return
    inp=[];fl=[]; S=b["shots"]; N=len(S); dz=[8 if j<N-1 and (soft(i) or "g" in S[j] or "g" in S[j+1]) and min(S[j]["n"],S[j+1]["n"])>24 else 0 for j in range(N)]; tail=f",fps=25,settb=1/25"
    for j,s in enumerate(S):
        n=s["n"]+dz[j]
        if "g" in s:
            g=f"seg2/g_{s['g']}.mp4"
            if not os.path.exists(g): gfx.render(s["g"],n,g)
            inp+=["-i",g]; fl.append(f"[{j}:v]format=yuv420p,setsar=1,tpad=stop_mode=clone:stop_duration=2,setpts=N/25/TB,trim=end_frame={n}{tail}[s{j}]"); continue
        inp+=["-threads","1","-ss",f"{s['ss']:.3f}","-t",f"{n/s['f']+.4:.3f}","-i",f"../raw/{s['id']}.mp4"]
        z,cx,cy=s["z"]; w,h=s["w"],s["h"]; cw=min(w,h*16/9)/z; c_h=cw*9/16; x=min(max(0,w*cx-cw/2),w-cw); y=min(max(0,h*cy-c_h/2),h-c_h)
        f=f"[{j}:v]crop={int(cw)//2*2}:{int(c_h)//2*2}:{int(x)}:{int(y)}:exact=1,scale=1920:1080:flags=lanczos,setsar=1"
        if s["id"] in GREEN: f+=",colorbalance=rm=.05:gm=-.03:bm=-.04,eq=saturation=.78"
        if s["id"] in {"39157029","28858968"}: f+=",huesaturation=colors=r+m:saturation=-0.75:intensity=-0.25:strength=3"
        if i in (51,53) and s["id"] in {"32414252","32414260","5514362"}: f+=",eq=brightness=-0.13:contrast=0.9:saturation=0.45,colorbalance=rs=-.1:bs=.14:rm=-.12:bm=.14"
        if s["id"]=="30661292": f+=",eq=saturation=.62:brightness=.05:contrast=.90"
        if cw<1500: f+=",unsharp=5:5:.5"
        fl.append(f+f",{GR},vignette=PI/7.5,format=yuv420p,tpad=stop_mode=clone:stop_duration=1,setpts=N/25/TB,trim=end_frame={n}{tail}[s{j}]")
    cur="s0"; pos=S[0]["n"]
    for j in range(1,N):
        fl.append(f"[{cur}][s{j}]xfade=transition=fade:duration=0.32:offset={pos/25:.2f}[x{j}]" if dz[j-1] else f"[{cur}][s{j}]concat=n=2:v=1{tail}[x{j}]"); cur=f"x{j}"; pos+=S[j]["n"]
    D=b["n"]/25; fx=[]
    if i==0: fx.append("fade=in:st=0:d=0.5")
    elif b["ch"]: fx.append("fade=in:st=0:d=0.6")
    if nextch: fx.append(f"fade=out:st={D-.7:.2f}:d=0.7")
    if last: fx.append(f"fade=out:st={D-1.5:.2f}:d=1.5")
    ov=b["ch"] or b["ov"]; ex=["-c:v","libx264","-preset","veryfast","-crf","18","-g","50","-pix_fmt","yuv420p","-video_track_timescale","12800","-threads","1"]
    fl.append(f"[{cur}]"+",".join((fx if not ov else [])+["format=yuv420p"])+"[out]"); tmp=f"seg2/t{i:02d}.mp4"
    r=subprocess.run(["ffmpeg","-nostdin","-y","-loglevel","error"]+inp+["-filter_complex_threads","1","-filter_complex",";".join(fl),"-map","[out]","-frames:v",str(b["n"]),"-r","25"]+(["-c:v","libx264","-preset","ultrafast","-crf","8","-threads","1",tmp] if ov else ex+[out]),capture_output=True,text=True)
    if r.returncode: print("ERR",i,r.stderr[-400:],flush=True); return
    if ov:
        rd=subprocess.Popen(["ffmpeg","-nostdin","-loglevel","error","-i",tmp,"-f","rawvideo","-pix_fmt","bgr24","-"],stdout=subprocess.PIPE); wr=subprocess.Popen(["ffmpeg","-nostdin","-y","-loglevel","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","25","-i","-"]+(["-vf",",".join(fx)] if fx else [])+ex+[out],stdin=subprocess.PIPE)
        for q in range(b["n"]):
            raw=rd.stdout.read(1920*1080*3); t=q/25
            if len(raw)<1920*1080*3: print("SHORT",i,q,flush=True); break
            if b["ch"]: f,T=(lambda f:gfx.ov_chapter(f,t-.3,min(5.4,D-.9),b["ch"])),min(5.7,D-.6); go=.3<=t<T
            elif b["ov"]=="END": f=(lambda f:gfx.ov_end(f,t-(D-9.4),9.4)); go=t>=D-9.4
            else: a=max(.4,D*.25); T=min(4.8,D-a-.2); f=(lambda f:gfx.ov_lower(f,t-a,T,b["ov"])); go=a<=t<a+T
            if go: raw=f(np.frombuffer(raw,np.uint8).reshape(1080,1920,3).astype(np.float32)).clip(0,255).astype(np.uint8).tobytes()
            wr.stdin.write(raw)
        wr.stdin.close(); wr.wait(); rd.stdout.close(); rd.wait(); os.remove(tmp)
    open(kf,"w").write(key); print("ok",i,flush=True)
if __name__=="__main__":
    os.makedirs("seg2",exist_ok=True); P,T=plan(); idx=int(sys.argv[1]); b=P[idx]
    block(b,idx==len(P)-1,idx+1<len(P) and bool(P[idx+1]["ch"]))
