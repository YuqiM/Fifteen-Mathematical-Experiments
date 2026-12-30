"""Generate the fifteen silent captioned films using Pillow and FFmpeg.
FONT_ROOT points to a truetype directory with artifacts/ and dejavu/ as below.
Run from the repository root. Pass one zero-based entry index for a single film.
"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
import json,math,sys,subprocess,os,functools
from math import pi,cos,sin,sqrt
W,H=1152,648
navy='#11273B';fg='#FBF6E9';teal='#67DBCB';orange='#FFB374';grey='#A8C2D2';dark='#35546B'
fonts=['artifacts/dm-sans/DMSans_400Regular.ttf','artifacts/dm-sans/DMSans_700Bold.ttf','artifacts/fraunces/Fraunces_400Regular.ttf','dejavu/DejaVuSans.ttf']
@functools.lru_cache(None)
def ft(s,i):return ImageFont.truetype(str(Path(os.getenv('FONT_ROOT','/usr/share/fonts/truetype'))/fonts[i]),s)
def txt(x,y,v,size=28,col=fg,f=3,align='mm'):
    v=str(v);font=ft(size,f)
    a=d.textbbox((x,y),v,font=font,anchor=align)
    if a[0]<0 or a[2]>W or a[1]<0 or a[3]>H: raise ValueError((v,a))
    d.text((x,y),v,font=font,fill=col,anchor=align)
def dot(x,y,r=6,c=teal):d.ellipse((x-r,y-r,x+r,y+r),c)
def circle(x,y,r,c=grey):d.ellipse((x-r,y-r,x+r,y+r),outline=c,width=2)
def line(x,y,u,v,c=dark,w=3):d.line((x,y,u,v),fill=c,width=w)
def pair(a,b):txt(825,277,a,32,orange);txt(825,347,b,24,grey)
def matrix(x,y,n,p,swap=False):
    for i in range(n):
        for j in range(n):
            yes=i==(n-1-j if swap else j)
            d.rounded_rectangle((x+j*p,y+i*p,x+j*p+p-6,y+i*p+p-6),7,fill=(orange if swap else teal) if yes else dark)
def draw(j,s,t):
    X,Y=313,307
    if j==0:
        n=2**[1,2,3,4,5,6][s];circle(X,Y,111)
        for k in range(n):
            f=2*pi*k/n-pi/2
            if k%2==0 or k/n<t:dot(X+111*cos(f),Y+111*sin(f),max(3,min(9,150/n)),orange if k%2 else teal)
        pair(['m · x = 0','Fractions mod 1','12 · x = 0','One copy per prime','M = lcm(1,…,B)','N / gcd(N,d)'][s],['Which classes survive?','Grid size 4','4 dyadic solutions','No bound on support','Bounded orders suffice','Order of a difference'][s])
    elif j==1:
        if s<3:
            r=116;z=r*sqrt(2);circle(225,Y,r,teal);circle(225+z,Y,r,orange)
            f=-2*pi*t if s<2 else -pi/4;dot(225+r*cos(f),Y+r*sin(f),8,fg)
            if s==2:
                for sign in [-1,1]:dot(225+z/2,Y+sign*z/2,8,fg)
            pair('x + y = √2','|x| = |y| = 1')
        else:
            for k in [-1,1]:
                y=Y+k*57;line(125,y,513,y,teal,4)
                for i in range(1+int(16*t)):dot(136+i*22,y,6,orange)
            pair(['z is free','a tᵛ + b tʷ = √2','Two maximal curves'][s-3],'Each line represents ℂ*')
    elif j==2:
        line(94,Y,529,Y);line(X,173,X,441)
        for sign in [1,-1]:
            def pt(x):return (X+145*x,Y+sign*43*sqrt(1+x**8))
            d.line([pt(r/100) for r in range(-130,131)],teal,width=3)
            dot(*pt((2*t-1)*1.28 if s in [0,4] else 0),7,orange)
        pair(['y² = x⁸ + 1','x = 0','A⁴ + B⁴ = C²','d⁴ + e⁴ = r²','u = 1/x','2 + 2 = 4'][s],['Genus three','Two affine points','A forbidden triangle','0 < r < C','v = y / x⁴','Keep both chart labels'][s])
    elif j==3:
        for i in range(-1,2):
            for k in range(-1,2):
                if i or k or s<3:dot(X+i*149,Y+k*103,8)
        if s==2:circle(X,Y,13+12*t,orange)
        if s>=3:
            line(X,Y-69,X,Y+69,orange,5)
            for k in range(1+int(12*t)):dot(X,Y-66+11*k,4,fg)
        pair(['C × C','r² points','(P, P)','E = ℙ¹','r² − 1','E and isolated points'][s],'Example grid with r = 3')
    elif j==4:
        matrix(124,231,2,78)
        if s>=3:matrix(371,231,2,78,True)
        n=int(4*t)+1
        pair(['diag(2, 3)','2ᵃ · 3ᵇ','Distinct bases','S² = I','Finite index','G° = H°'][s],('Power '+str(n)+' gives '+str(2**n)+', '+str(3**n)) if s<3 else 'Diagonal and exchanged slots')
    elif j==5:
        n=3
        for k,m in enumerate([1,n,n*n]):
            x=144+162*k
            txt(x,197,['h²','hk','k²'][k],24)
            for l in range(m):
                if s>=k+2 or s<2 and l/m<t:dot(x-39+39*(l%3),258+38*(l//3),8,teal)
            txt(x,397,m,24,orange)
        pair(['d = 3','i → −i','h² tests k²','hk tests hk','9h² + 3hk + k²','One rational class'][s],'Measurements  1, 3, 9')
    elif j==6:
        line(130,231,495,231,grey);line(130,231,X,412);line(495,231,X,412)
        txt(130,198,'column',25);txt(495,198,'row',25);txt(X,435,'cone',22)
        dot(130+365*t,231,7,orange)
        if s>=2:txt(139,293,'−b',32,orange);txt(490,293,'+b',32,teal)
        pair(['M = u vᵀ','Two small resolutions','Second column zero','D · C = −1','D⁺ · C⁺ = 1','0 < b < 1'][s],'The remembered line changes')
    elif j==7:
        for k in [0,1,2]:
            x=133+k*179;r=43+19*k
            circle(x,Y,r,teal);d.ellipse((x-r,Y-r*.35,x+r,Y+r*.35),outline=grey,width=2);line(x,Y,x+r*t,Y,orange,3)
        pair(['M = r / 2','v = dr/ds,  w = rb','2M′ = r²(vμ − wJ)','μ ≥ |J|','v > |w|','m ≥ r₀ / 2'][s],'Spherical exterior')
    elif j==8:
        gain=.4*(t if s<3 else 1-t)
        for k in range(-3,4):
            line(X+k*52,Y-81-9*gain*k*k,X+k*52,Y+81-9*gain*k*k,grey,2)
            d.line([(X+x*5.2,Y+27*k-9*gain*(x/10)**2) for x in range(-30,31)],teal,width=3)
        pair(['det J = constant ≠ 0','Hessian rank one','p = y + Ax²','y = p − Ax²','q = λx + H(p)','Degree at most two'][s],'A shear in the plane')
    elif j==9:
        m=[[1]]
        for _ in range(3):m=[r+r for r in m]+[r+[-v for v in r] for r in m]
        for i,row in enumerate(m):
            for k,v in enumerate(row):
                c=(teal if v==1 else grey) if i<6 else (orange if v==1 else fg) if s==5 or s>=3 and k/8<t else dark
                txt(X-150+k*42,187+34*i,'+' if v==1 else '−',29,c if i<6 or s>=3 else dark)
        pair(['8 columns, 6 rows','B = 8I − AᵀA','−2, 0, 2','(1, 1)','(1, −1)','HᵀH = 8I'][s],'Order-eight example')
    elif j==10:
        n=4 if s<3 else 5;circle(X,Y,111)
        order=[0,1,2,3,0] if n==4 else [1,2,4,3,1]
        def point(k):return (X+111*cos(2*pi*k/n),Y-111*sin(2*pi*k/n))
        for k in order[:4]:dot(*point(k),8,teal)
        d.line([point(k) for k in order],teal,width=2)
        dot(*point(order[min(4,int(t*5))]),12,orange)
        pair(['x⁴ − 2','[ℚ(α) : ℚ] = 4','Degree 8','x⁴ + x³ + x² + x + 1','1 → 2 → 4 → 3 → 1','8 versus 4'][s],'Symmetries of four roots')
    elif j==11:
        k=3+int((s+t)*1.5);e=(sqrt(2)-1)**k
        for x,u in [(210,5),(432,3)]:
            circle(x,Y,93)
            f=2*pi*u*e-pi/2;line(x,Y,x+86*cos(f),Y+86*sin(f),orange,4);dot(x,Y-93,5)
        pair(['α = √2','5β = 3α + 1','p² − 2q² = ±1','n = 5q','nP(n) → 375/8','P(n) → 0'][s],'Pell step '+str(k))
    elif j==12:
        n=3+int((s+t)*6);r=98*2**(1/n);circle(X,Y,98)
        for k in range(n):dot(X+r*cos(2*pi*k/n),Y+r*sin(2*pi*k/n),4,orange)
        pair(['xᵈ − 2','Radius = 2¹ᐟᵈ','M = 2','d × (log 2)/d','M(P(xᵏ)) = M(P)','A fixed measure'][s],'Degree '+str(n))
    elif j==13:
        c=[0]*5
        for n in range(1,6+int(95*(s+t)/6)):
            if all((n*n+1)%p for p in range(2,n+1)):c[n%5]+=1
        for k,z in enumerate(c):
            x=130+91*k;d.rectangle((x,371-z*13,x+49,373),fill=orange if k in [2,3] else teal)
            txt(x+24,408,k,24);txt(x+24,348-z*13,z,22)
        pair(['n² + 1','2² + 1 = 5','n = 5t','5 / 3','(5 / 3) × (1 / 5)','1 / 3 per allowed tray'][s],'Input residues modulo 5')
    else:
        for y,k in [(250,1),(369,2)]:
            line(91,y,552,y,grey,2)
            for m in (k,k+63):dot(91+4.61*m,y,7,teal if m==2 else orange);txt(91+4.61*m,y-34,m,25)
            dot(91+4.61*(k+63*t),y,4,fg)
        pair(['q = 63','1, 64','2, 65','E ≥ 1/2','x/2 < q ≤ x','Sum ≥ x/8 − 1/2'][s],'Cutoff x = 100')
def render(i):
    global d
    e=entries[i];p=Path(e['id']);fps=6
    scenes=[l.split(' | ') for l in scripts[i].splitlines()]
    proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-an','-c:v','libx264','-preset','veryfast','-threads','2','-crf','22','-pix_fmt','yuv420p','-movflags','+faststart',str(p/'Film.mp4')],stdin=subprocess.PIPE)
    for s,(heading,cap) in enumerate(scenes):
        for k in range(10*fps):
            t=k/(10*fps-1);im=Image.new('RGB',(W,H),navy);d=ImageDraw.Draw(im)
            txt(52,41,e['id']+'    /    '+e['title'],23,teal,1,'lm')
            txt(1100,41,str(s+1)+'   /   6',20,grey,1,'rm')
            txt(52,112,heading,47,fg,2,'lm')
            line(52,156,1100,156);line(52,156,52+1048*(s+t)/6,156,orange)
            draw(i,s,t)
            lines=['']
            for w in cap.split():
                if d.textlength(lines[-1]+w+' ',font=ft(29,0))>1030:lines.append('')
                lines[-1]+=w+' '
            assert len(lines)<=3
            for a,l in enumerate(lines):txt(52,515+39*(a-(len(lines)-1)/2),l.strip(),29,fg,0,'lm')
            txt(52,614,'Yuqi Meng   /   Exposition only   /   ChatGPT-generated text and animation   /   v1.0.0',19,grey,0,'lm')
            proc.stdin.write(im.tobytes())
    proc.stdin.close();assert proc.wait()==0
    print(e['id'],flush=True)
entries=json.loads(Path('entries.json').read_text())
scripts=Path('scripts.txt').read_text().strip().split('\n--\n')
if __name__=='__main__':
    for index in ([int(sys.argv[1])] if len(sys.argv)>1 else range(15)):render(index)
