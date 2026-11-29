#!/usr/bin/env python3
"""Offline profile calculator, no registry or game-file changes."""
import argparse, math, pathlib, configparser, json, os, tempfile

class Baseline(list):
    runtime=None

def baseline(path):
    rows=Baseline()
    for line in pathlib.Path(path).read_text(encoding='utf-8-sig').splitlines():
        t=line.split()
        if t and t[0]=='AFOV_RUNTIME':
            if len(rows)!=2 or rows.runtime is not None or len(t)!=3: raise ValueError('Invalid runtime recommendation record')
            rw,rh=map(int,t[1:]);
            if not (0<rw<=32768 and 0<rh<=32768): raise ValueError('Invalid runtime recommendation')
            rows.runtime=(rw,rh);continue
        if len(t)!=9 or t[:2]!=['AFOV_BASELINE',str(len(rows))]: raise ValueError('Expected exactly two ordered AFOV_BASELINE lines')
        w,h=map(int,t[2:4]); l,r,u,d,y=map(float,t[4:]);
        if not (0<w<=32768 and 0<h<=32768 and all(math.isfinite(x) and abs(x)<math.pi/2 for x in (l,r,u,d,y)) and l<r and d<u): raise ValueError('Invalid baseline geometry')
        rows.append((w,h,l,r,u,d,y))
    if len(rows)!=2: raise ValueError('Expected two eyes')
    return rows

def plan(rows,target,top=17,bottom=18,periphery=40,centre=50,gaze=False):
    if not (0<=top<=40 and 0<=bottom<=40 and 10<=periphery<=100 and 40<=centre<=80 and math.isfinite(target) and 0<target<=179): raise ValueError('Invalid profile parameter')
    if len(rows)!=2: raise ValueError('Expected two baseline eyes')
    for w,h,l,r,u,d,y in rows:
        if not (0<w<=8192 and 0<h<=16384 and all(math.isfinite(x) for x in (l,r,u,d,y)) and -math.radians(89.5)<=l<r<=math.radians(89.5) and -math.radians(89.5)<=d<u<=math.radians(89.5)):
            raise ValueError('Baseline exceeds supported packed D3D12 atlas or angular bounds')
    lo=min(x[2]+x[6] for x in rows);hi=max(x[3]+x[6] for x in rows); native=math.degrees(hi-lo);c=math.radians(centre/2)
    if target<=native: raise ValueError(f"Target {target} must exceed measured native FOV {native:.2f}")
    if not (-math.radians(89.5)<=lo<-c and c<hi<=math.radians(89.5)) or target>2*native: raise ValueError('Native geometry outside the supported expansion model')
    extra=(math.radians(target)- (hi-lo))/2
    if lo-extra<-math.radians(89.5) or hi+extra>math.radians(89.5): raise ValueError('Target exceeds stereo head-relative projection limit')
    def warp(a):
        bound=-lo if a<0 else hi; t=abs(a)
        return math.copysign(t+extra*(max(0,t-c)/max(1e-8,bound-c))**2,a) if t>c else a
    keep=1-(top+bottom)/100; stats=[]
    rw,rh=getattr(rows,'runtime',None) or (max(x[0] for x in rows),max(x[1] for x in rows))
    feather=.01 if top==0 and bottom==0 else .03
    for w,h,l,r,u,d,y in rows:
        sl,sr=warp(l+y)-y,warp(r+y)-y
        if max(abs(sl),abs(sr))>=math.radians(89.5): raise ValueError('Requested projection exceeds per-eye limit')
        a,b=math.tan(l),math.tan(r); A,B=math.tan(sl),math.tan(sr)
        cl,cr=math.tan(max(l,-c-y)),math.tan(min(r,c-y));
        if not cl<cr: raise ValueError('No protected central overlap')
        # Margin for blend/rounding. Use a shared fraction sufficient for both eyes.
        frac=((cr-cl)/(B-A)+.015)/(1-2*feather)
        if frac>1: raise ValueError('Protected centre and feather do not fit in source view')
        stats.append({'width':w,'height':h,'runtime_width':rw,'runtime_height':rh,'source_span_ratio':(B-A)/(b-a),'required_focus_fraction':frac,'vertical_retention':keep})
    fp=math.ceil(max(z['required_focus_fraction'] for z in stats)*100); fp=max(10,min(100,fp))
    # Conservative density in source tangent space. Baseline dimensions are assumed <= runtime recommendation.
    density=math.ceil(max(z['source_span_ratio']*z['width']/rw for z in stats)*105/5)*5
    density=max(100,density)
    vertical=max(100,math.ceil(max(z[1]/rh for z in rows)*(100 if top==0 and bottom==0 else 105)/5)*5)
    if vertical>400: raise ValueError('Vertical density above supported 400%')
    if density>400: raise ValueError('Focus density above supported 400%; reduce target')
    fw=math.ceil(rw*fp*density/10000);fh=math.ceil(rh*keep*vertical/100)
    if fw>8192 or fh>16384: raise ValueError('Calculated focus target exceeds D3D12 packed texture dimensions; reduce target or adjust baseline')
    if gaze:
        if top or bottom: raise ValueError("Gaze warp requires the full calibrated vertical field")
        # One stationary wide projection. Size the moving subimage for every band position.
        max_fraction=0
        max_density=0
        for w,h,l,r,u,d,y in rows:
            left=l-extra
            right=r+extra
            if max(abs(left),abs(right))>=math.radians(89.5): raise ValueError("Gaze source exceeds per-eye bounds")
            source_span=math.tan(right)-math.tan(left)
            native_pitch=w/(math.tan(r)-math.tan(l))
            for step in range(513):
                g=lo+(hi-lo)*step/512
                reach=min(2*c,abs(g))
                a=g-.4*min(reach,g-(lo if g<0 else 0))
                b=g+.4*min(reach,(hi if g>0 else 0)-g)
                if abs(g)<=c:
                    blend=1-abs(g)/c
                    a+=blend*(min(a,max(-c,g-c))-a)
                    b+=blend*(max(b,min(c,g+c))-b)
                x,z=max(l,a-y),min(r,b-y)
                if x>=z: continue
                shift=warp(g)-g
                max_fraction=max(max_fraction,(math.tan(z+shift)-math.tan(x+shift))/source_span)
                density_ratio=max((math.cos(v+shift)/math.cos(v))**2 for v in (x,z))
                max_density=max(max_density,source_span*native_pitch*density_ratio/rw)
        fp=math.ceil(100*(max_fraction+.006)/(1-2*feather))
        density=math.ceil(max_density*103/5)*5
        if fp>100 or density>400 or math.ceil(rw*fp*density/10000)>8192:
            raise ValueError("Gaze focus exceeds replay density or texture capacity. Reduce the target or protected width.")
    # Full retained vertical band; upstream interprets this percentage against uncropped height.
    height=100-top-bottom
    return {'protected_hfov':math.degrees(2*c),'native_hfov':native,'target':target,'focus_percent':fp,'focus_height_percent':height,'focus_density':density,'vertical_density':vertical,'feather_percent':int(feather*100),'runtime_recommendation':[rw,rh],'runtime_recommendation_measured':getattr(rows,'runtime',None) is not None,'periphery_scale':periphery,'top':top,'bottom':bottom,'eyes':stats}

def write_profile(path,p):
    ini=configparser.ConfigParser(interpolation=None,strict=False);ini.read(path,encoding='utf-8-sig')
    settings={'experiment':{'mode':'views4','ace_legacy_views4':'0','periphery_scale':p['periphery_scale'],'eye_scale':p['periphery_scale'],'focus_percent':p['focus_percent'],'focus_height_percent':p['focus_height_percent'],'focus_density':p['focus_density'],'afov_vertical_density':p['vertical_density'],'views4_mask':0,'replay_fixation':0},'quad':{'gaze':0,'feather_percent':p['feather_percent'],'corner_radius_percent':0,'debug_border':0,'focus_shape':'box','focus_mask':0,'sharpen_percent':0,'color_correction':0,'output_density_max':100,'eye_off':0,'stock':0,'fixed_offset_x':0,'fixed_offset_y':0},'crop':{'enabled':int(p['top']+p['bottom']>0),'top':p['top'],'bottom':p['bottom'],'outer':0,'inner':0},'cpu':{'turbo':0},'cheeky':{'enabled':0,'fg':0},'helmet':{'enabled':0,'on':0},'launcher':{'baseline_next':0,'update_check':0,'anticheat':0},'dlss':{'focus_scale':100}}
    for sec,values in settings.items():
        if not ini.has_section(sec): ini.add_section(sec)
        for k,v in values.items(): ini.set(sec,k,str(v))
    # Do not leave a half-written INI if profile generation is interrupted.
    path=pathlib.Path(path).resolve()
    temp=None
    try:
        with tempfile.NamedTemporaryFile('w',encoding='utf-8',newline='',dir=path.parent,delete=False) as f:
            temp=pathlib.Path(f.name);ini.write(f);f.flush();os.fsync(f.fileno())
        os.replace(temp,path)
    finally:
        if temp is not None: temp.unlink(missing_ok=True)

def main():
    a=argparse.ArgumentParser();a.add_argument('baseline');a.add_argument('--target',type=float,default=120);a.add_argument('--top',type=int,default=17);a.add_argument('--bottom',type=int,default=18);a.add_argument('--periphery',type=int,default=40);a.add_argument('--centre',type=int,default=50);a.add_argument('--ini');a.add_argument('--gaze',action='store_true');args=a.parse_args();p=plan(baseline(args.baseline),args.target,args.top,args.bottom,args.periphery,args.centre,args.gaze)
    if args.ini:
        if not p['runtime_recommendation_measured']: raise ValueError('Capture an uncropped baseline with measured runtime recommendation before generating a launch profile')
        write_profile(args.ini,p)
    print(json.dumps(p,indent=2))
if __name__=='__main__':main()
