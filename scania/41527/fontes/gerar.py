"""Santa Cruz 41527 | Geração local para o Scania Touring HD de 12,9 m. Python 3.9+."""
import os, re, subprocess, sys, tempfile
from pathlib import Path

def steam_roots():
    if os.name == 'nt':
        import winreg
        for hive,key,value in [(winreg.HKEY_CURRENT_USER,r'Software\Valve\Steam','SteamPath'),
                               (winreg.HKEY_LOCAL_MACHINE,r'SOFTWARE\WOW6432Node\Valve\Steam','InstallPath')]:
            try:
                with winreg.OpenKey(hive,key) as reg:
                    yield Path(winreg.QueryValueEx(reg,value)[0])
            except OSError:
                pass
    for name in ['ProgramFiles(x86)','ProgramFiles']:
        if os.getenv(name):
            yield Path(os.environ[name])/'Steam'

def games(roots):
    for base in roots:
        libs=[base]
        vdf=base/'steamapps'/'libraryfolders.vdf'
        if vdf.is_file():
            raw=vdf.read_text(encoding='utf-8-sig',errors='replace')
            libs.extend(Path(p.replace('\\\\','\\')) for p in re.findall(r'"path"\s*"([^"]+)"',raw,re.I))
        for lib in libs:
            apps=lib/'steamapps'
            manifest=apps/'appmanifest_227300.acf'
            if manifest.is_file():
                match=re.search(r'"installdir"\s*"([^"]+)"',manifest.read_text(encoding='utf8',errors='replace'),re.I)
                if match:yield apps/'common'/match[1]
            yield apps/'common'/'Euro Truck Simulator 2'

def locate(paths):
    for p in paths:
        for q in (p,*p.parents[:3],p/'Euro Truck Simulator 2',p/'common'/'Euro Truck Simulator 2',p/'steamapps'/'common'/'Euro Truck Simulator 2'):
            if (q/'base.scs').is_file() and (q/'def.scs').is_file():return q

def main():
    here=Path(__file__).resolve().parent
    folder=locate(games(steam_roots())) if len(sys.argv)==1 else locate([Path(sys.argv[1]).resolve()])
    if not folder and len(sys.argv)>1:
        raise SystemExit('Pasta sem base.scs e def.scs. Selecione a instalação pela Steam.')
    if not folder:
        from tkinter import Tk, filedialog,messagebox
        app=Tk();app.withdraw()
        while not folder:
            sel=filedialog.askdirectory(title='ETS2 — selecione a pasta com base.scs e def.scs')
            if not sel:return
            folder=locate([Path(sel)])
            if not folder:
                messagebox.showwarning('Pasta não reconhecida','Abra Steam > Biblioteca > Euro Truck Simulator 2 > Gerenciar > Explorar arquivos locais. Selecione essa pasta, não a de Documentos.')
    print('Instalação localizada:',folder)
    packer=here/'scs_packer.exe'
    archive=folder/'dlc_bus.scs'
    if not packer.is_file() or not archive.is_file():
        raise SystemExit('Confira scs_packer.exe junto do script e dlc_bus.scs na instalação.')
    with tempfile.TemporaryDirectory(prefix='sc41527_') as tmp:
        print('Lendo apenas dlc_bus.scs em pasta temporária...')
        subprocess.run([str(packer),'extract',str(archive),'-root',tmp],cwd=tmp,check=True)
        extract(Path(tmp),here)

import struct,math,zipfile,collections
from struct import pack,unpack_from
def check(ok,msg):
    if not ok: raise ValueError(msg)
def token(s):
    return sum(' 0123456789abcdefghijklmnopqrstuvwxyz_'.index(c)*38**i for i,c in enumerate(s))
def cross(a,b,c):
    x,y,z=[b[i]-a[i] for i in range(3)]
    u,v,w=[c[i]-a[i] for i in range(3)]
    return y*w-z*v,z*u-x*w,x*v-y*u
def bounds(v):
    lo=[min(p[i] for p in v) for i in range(3)]
    hi=[max(p[i] for p in v) for i in range(3)]
    return [(a+b)/2 for a,b in zip(lo,hi)]+[math.dist(lo,hi)/2]+lo+hi
def surface(data,log):
    check(data[:4]==b'\x15gmP','Formato de cabine desconhecido')
    n=unpack_from('<I',data,4)[0]
    start,end,extra=unpack_from('<3I',data,80)
    check(0<n<150 and extra-end==100*n and (end-start)%44==0,'Tabela da cabine diferente')
    anchor=next((unpack_from('<3f',data,k+8) for k in range(start,end,44) if unpack_from('<Q',data,k)[0]==token('r_logo')),None)
    check(anchor and math.dist(anchor,(0,2.36037,6.66251))<.005,'Posicao do emblema diferente')
    candidates=[]
    for pi in range(n):
        rec=unpack_from('<5I10f10i',data,end+100*pi)
        ni,nv=rec[:2];stride,vp=rec[15:17];ip=rec[-1]
        if rec[14]<6.5 or rec[13]<3.39 or rec[10]>2.7: continue
        check(0<nv<65536 and 12<=stride<=256 and ni%3==0 and ip+ni*2<=len(data) and vp+(nv-1)*stride+12<=len(data),'Tabela de vertices invalida')
        pts=[tuple(round(q,5) for q in unpack_from('<3f',data,vp+i*stride)) for i in range(nv)]
        fs=[];adj=collections.defaultdict(list)
        for k in range(ip,ip+2*ni,6):
            ids=unpack_from('<3H',data,k)
            check(max(ids)<nv,'Indices de malha diferentes')
            tri=tuple(pts[i] for i in ids)
            if not all(abs(x)<1.08 and 2.27<y<3.59 and 6.43<z<6.72 for x,y,z in tri):continue
            vec=cross(*tri)
            if abs(vec[2])<1e-10 or abs(vec[2])<.85*math.hypot(*vec):continue
            for pt in tri:adj[pt].append(len(fs))
            fs.append(tri)
        pending=set(range(len(fs)))
        while pending:
            todo=[pending.pop()];group=[];seen=set()
            while todo:
                f=fs[todo.pop()];group.append(f)
                for pt in f:
                    if pt in seen:continue
                    seen.add(pt)
                    for j in adj[pt]:
                        if j in pending:pending.remove(j);todo.append(j)
            bb=bounds(seen);x0,y0,z0,x1,y1,z1=bb[4:]
            if x1-x0<.45 or y1-y0<.25:continue
            log.append('Peca %d, material %d, faces %d, limites %s'%(pi,rec[4],len(group),bb[4:]))
            if not (1.52<x1-x0<2.04 and .76<y1-y0<1.22 and abs(bb[0])<.055 and 3.35<y1<3.56 and 2.29<y0<2.68):continue
            # Test the projected area and the depth at the centre of the window.
            unique={tuple(sorted(f)) for f in group}
            area=sum(abs(cross(*f)[2])*.5 for f in unique)
            zs=[]
            for a,b,c in unique:
                nx,ny,nz=cross(a,b,c)
                q=(0,3.02,0)
                if all(cross(u,v,q)[2]*nz>=-1e-9 for u,v in [(a,b),(b,c),(c,a)]):
                    zs.append(a[2]+(nx*a[0]+ny*(a[1]-3.02))/nz)
            log.append('Area %.4f, profundidade central %s'%(area,zs[:5]))
            if not zs or not 6.54<max(zs)<6.66 or not .68<area/((x1-x0)*(y1-y0))<1.025:continue
            candidates.append((max(zs),pi,sorted(unique)))
    check(candidates,'Nao foi possivel isolar o vidro com seguranca. Envie o relatorio.')
    z,pi,faces=max(candidates)
    log.append('Superficie selecionada %d, Z %.5f'%(pi,z))
    return faces,anchor
def remove_glass(data,log):
    faces,anchor=surface(data,log)
    wanted=set(faces)
    bb=bounds(set(p for f in faces for p in f))
    check(len(data)==2602580 and len(wanted)==193 and max(abs(i-j) for i,j in zip(bb[4:],[-.88374,2.61323,6.52019,.88374,3.39896,6.60537]))<.0001,'A janela nao corresponde ao modelo suportado.')
    piece=unpack_from('<I',data,84)[0]+400
    rec=unpack_from('<5I10f10i',data,piece)
    ni,nv=rec[:2];stride,vp=rec[15:17];ip=rec[-1]
    check((ni,nv,rec[4],stride,vp,ip)==(8538,2207,4,36,188156,2332820),'Estrutura da cabine mudou.')
    pts=[tuple(round(q,5) for q in unpack_from('<3f',data,vp+i*stride)) for i in range(nv)]
    def key(buf,k):return tuple(sorted(pts[i] for i in unpack_from('<3H',buf,k)))
    kept=[data[k:k+6] for k in range(ip,ip+ni*2,6) if key(data,k) not in wanted]
    check(len(kept)==ni//3-193,'Quantidade de faces inesperada.')
    edited=bytearray(data)
    struct.pack_into('<I',edited,piece,len(kept)*3)
    edited[ip:ip+ni*2]=b''.join(kept)+bytes(193*6)
    check(not any(key(edited,k) in wanted for k in range(ip,ip+6*len(kept),6)),'A janela ainda consta na malha.')
    check(edited[:piece]==data[:piece] and edited[piece+4:ip]==data[piece+4:ip] and edited[ip+ni*2:]==data[ip+ni*2:],'Alteracao fora da peca selecionada.')
    log.append('Malha externa 129h4: 193 triangulos removidos da peca 4. Restantes: '+str(len(kept)))
    return bytes(edited)
def pieces(buf):
    for i in range(unpack_from('<I',buf,4)[0]):
        k=unpack_from('<I',buf,84)[0]+100*i
        a=unpack_from('<5I10f10i',buf,k)
        yield i,a
def roof(buf,log):
    groups=[]
    for i,r in pieces(buf):
        if r[13]<3.59 or i in (3,4,11,13):continue
        pts=[unpack_from('<3f',buf,r[16]+j*r[15]) for j in range(r[1])]
        fs=[];links=collections.defaultdict(list)
        for k in range(r[-1],r[-1]+2*r[0],6):
            f=tuple(pts[j] for j in unpack_from('<3H',buf,k))
            if min(v[1] for v in f)<3.57 or max(abs(v[0]) for v in f)>.85:continue
            q=cross(*f)
            if abs(q[1])<.93*math.hypot(*q) or abs(q[1])<1e-8:continue
            for v in f:links[tuple(round(u,4) for u in v)].append(len(fs))
            fs.append(f if q[1]>0 else (f[0],f[2],f[1]))
        todo=set(range(len(fs)))
        while todo:
            stack=[todo.pop()];g=[]
            while stack:
                f=fs[stack.pop()];g.append(f)
                for v in f:
                    for j in links[tuple(round(u,4) for u in v)]:
                        if j in todo:todo.remove(j);stack.append(j)
            b=bounds([v for f in g for v in f])
            w,h,l=[b[j+7]-b[j+4] for j in range(3)]
            area=sum(abs(cross(*f)[1])*.5 for f in g)
            if area<.015:continue
            log.append('Teto: peca %d, caixa %s, area %.4f'%(i,[round(v,4) for v in b[4:]],area))
            if .49<w<1.54 and 1.18<l<5.6 and l>1.55*w and abs(b[0])<.075 and h<.15 and area>.32*w*l and 3.61<b[1]<3.8:
                groups.append((area,i,g,b))
    if not groups:
        log.append('Tampa nao identificada com seguranca. Teto preservado.');return []
    area,i,g,b=max(groups,key=lambda row:row[0])
    log.append('Tampa candidata: peca %d, %d faces. Conferir ventoinhas.'%(i,len(g)))
    return g
def winding(buf,log):
    votes=[0,0]
    for i,r in pieces(buf):
        if i!=11:continue
        for k in range(r[-1],r[-1]+2*r[0],6):
            ids=unpack_from('<3H',buf,k)
            pts=[unpack_from('<3f',buf,r[16]+j*r[15]) for j in ids]
            normals=[unpack_from('<3f',buf,r[17]+j*r[15]) for j in ids]
            q=cross(*pts)
            dot=sum(a*b for n in normals for a,b in zip(n,q))
            if abs(dot)>1e-7:votes[int(dot<0)]+=1
    log.append('Lataria, faces diretas/invertidas: '+str(votes))
    return votes[1]>votes[0]
def roofmap(buf,log):
    # Top surface at 1 cm per sample. Store only material/height measurements.
    import zlib
    w,h=260,1300
    heights=[3.36]*(w*h);ids=[-1]*(w*h);owner=[-1]*(w*h);faces=[]
    for i,r in pieces(buf):
        if r[13]<3.36 or i in (3,4,13):continue
        pts=[unpack_from('<3f',buf,r[16]+j*r[15]) for j in range(r[1])]
        for k in range(r[-1],r[-1]+2*r[0],6):
            f=tuple(pts[j] for j in unpack_from('<3H',buf,k))
            if max(v[1] for v in f)<3.36:continue
            q=cross(*f)
            if abs(q[1])<1e-8:continue
            a,b,c=f;u=b[0]-a[0];v=b[2]-a[2];s=c[0]-a[0];t=c[2]-a[2];det=u*t-v*s
            fid=len(faces);faces.append(f if q[1]>0 else (a,c,b))
            for row in range(max(0,int(min(p[2] for p in f)*100)+618),min(h,int(max(p[2] for p in f)*100)+622)):
                dz=(row-619.5)/100-a[2]
                for col in range(max(0,int(min(p[0] for p in f)*100)+128),min(w,int(max(p[0] for p in f)*100)+132)):
                    dx=(col-129.5)/100-a[0];m=(dx*t-dz*s)/det;n=(dz*u-dx*v)/det
                    if min(m,n,1-m-n)<-1e-6:continue
                    y=a[1]+m*(b[1]-a[1])+n*(c[1]-a[1]);idx=row*w+col
                    if y>heights[idx]:heights[idx]=y;ids[idx]=i;owner[idx]=fid
    colors=['6587a0','fcc76b','6dbbbc','8264b5','66bbee','ca7750','72ce6e','707782','e5a2ee','dddddd','34a789','d71129','b1c500','38393a']
    lines=[];runs=collections.defaultdict(list)
    for row in range(h):
        start=row*w
        lines.append(b'\0'+b''.join(bytes.fromhex(colors[i%14] if i>=0 else '171922') for i in ids[start:start+w]))
        if row%10==0:
            seg=[];last=None
            for col in range(20,240,2):
                j=start+col;key=(ids[j],round(heights[j]*100))
                if key!=last:seg.append('%d/%d/%d'%(col-130,*key));last=key
            log.append('Zcm %d X/peca/altura: '%(row-620)+' '.join(seg))
        for i in set(ids[start+108:start+152]):
            if i<0:continue
            xx=[x-130 for x in range(40,220) if ids[start+x]==i and heights[start+x]>3.54]
            if len(xx)<38:continue
            l,r=min(xx),max(xx)
            if 47<=r-l<=133 and abs(l+r)<10 and len(xx)>.65*(r-l):
                runs[i].append((row,l,r))
    def chunk(k,b):return pack('>I',len(b))+k+b+pack('>I',zlib.crc32(k+b))
    png=b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',pack('>2I5B',w,h,8,2,0,0,0))+chunk(b'IDAT',zlib.compress(b''.join(lines)))+chunk(b'IEND',b'')
    (Path(__file__).resolve().parent/'Mapa_Teto_41527.png').write_bytes(png)
    candidates=[]
    for i,rows in runs.items():
        spans=[]
        for row,l,r in rows:
            if not spans or row-spans[-1][-1][0]>58:spans.append([])
            spans[-1].append((row,l,r))
        for span in spans:
            a=span[0][0];b=span[-1][0];width=sorted(r-l+1 for _,l,r in span)[len(span)//2]
            log.append('Faixa peca %d, Zcm %d a %d, largura %d, amostras %d'%(i,a-620,b-620,width,len(span)))
            if not (115<b-a<560 and 1.6*width<b-a<6*width and len(span)>max(70,.32*(b-a))):continue
            if i==11:continue
            selected=set()
            for row in range(a,b+1):
                for col in range(130-width//2,130+width//2):
                    j=row*w+col
                    if ids[j]==i and heights[j]>3.54:selected.add(owner[j])
            groups=[]
            for j in selected:
                f=faces[j];q=cross(*f)
                if q[1]<.9*math.hypot(*q):continue
                if all(abs(x)<width/200+.05 and y>3.52 and a-685<z*100<b-555 for x,y,z in f):groups.append(f)
            area=sum(cross(*f)[1]*.5 for f in groups)
            if area>.24*width*(b-a)/10000:candidates.append((len(span),i,groups))
    if candidates:
        _,i,found=max(candidates,key=lambda x:x[0])
        log.append('Tampa pelo mapa: peca %d, %d faces'%(i,len(found)))
        return found
    return roof(buf,log)

def transform_panel(panel,cab,log):
    # r_logo local -> cabin -> warnsticker local. Both use unit scale.
    start,end=unpack_from('<2I',cab,80)
    loc={unpack_from('<Q',cab,k)[0]:unpack_from('<8f',cab,k+8) for k in range(start,end,44)}
    a=loc[token('r_logo')];b=loc[token('warnsticker')]
    check(math.dist(b,(-1.264657,1.423298,-4.886048,1,.707107,0,.707107,0))<.0001 and math.dist(a,(0,2.36037,6.66251,1,0,0,1,0))<.0001,'Encaixe diferente')
    def local(x,y,z):return (b[2]-z,y-b[1],x-b[0])
    r=next(pieces(panel))[1]
    vs=[];idx=list(unpack_from('<%dH'%r[0],panel,r[-1]))
    for j in range(r[1]):
        x,y,z,nx,ny,nz,*rest=unpack_from('<6f4B2f',panel,r[16]+36*j)
        rest[-2]=.0625+.9375*rest[-2]
        vs.append((*local(a[0]-x,a[1]+y,a[2]-z),nz,ny,-nx,*rest))
    for tri in roofmap(cab,log):
        n=cross(*tri);length=math.hypot(*n)
        for x,y,z in tri:
            idx.append(len(vs))
            vs.append((*local(x,y+.004,z),-n[2]/length,n[1]/length,n[0]/length,128,128,128,255,.0390625,.02))
    if winding(cab,log):idx=[v for k in range(0,len(idx),3) for v in (idx[k],idx[k+2],idx[k+1])]
    check(len(vs)<65536 and max(idx)<len(vs),'Indice fora da malha')
    bb=bounds(vs);vp=b''.join(pack('<6f4B2f',*v) for v in vs);ip=236+len(vp)
    header=panel[:32]+pack('<10f10I',*bb,112,112,136,136,236,0,236,len(vp),ip,2*len(idx))
    piece=pack('<5I10f10i',len(idx),len(vs),*r[2:5],*bb,36,236,248,264,260,-1,-1,-1,-1,ip)
    return header+panel[112:136]+piece+vp+pack('<%dH'%len(idx),*idx)

def remove_exit(buf,log):
    matches=[]
    for i,r in pieces(buf):
        if r[13]<3.15 or r[14]<6.45 or i in (4,11,13):continue
        hits=[]
        for k in range(r[-1],r[-1]+2*r[0],6):
            pts=[unpack_from('<3f',buf,r[16]+j*r[15]) for j in unpack_from('<3H',buf,k)]
            if not all(abs(x)<.119 and 3.13<y<3.4 and 6.44<z<6.665 for x,y,z in pts):continue
            hits.append((k,pts))
        if not hits:continue
        bb=bounds([p for _,ps in hits for p in ps]);w=bb[7]-bb[4];h=bb[8]-bb[5]
        log.append('Saida: peca %d, faces %d, limites %s'%(i,len(hits),[round(v,5) for v in bb[4:]]))
        if 2<=len(hits)<=12 and abs(bb[0])<.028 and .065<w<.202 and .014<h<.081 and 2<w/h<6 and bb[9]-bb[6]<.036 and r[0]>len(hits)*3:
            matches.append((i,r,{k for k,_ in hits}))
    if len(matches)!=1:
        log.append('Saida: sem identificacao unica. Nenhuma face adicional removida.');return buf
    i,r,skip=matches[0];ip=r[-1];off=unpack_from('<I',buf,84)[0]+100*i
    kept=b''.join(buf[k:k+6] for k in range(ip,ip+2*r[0],6) if k not in skip)
    dst=bytearray(buf);struct.pack_into('<I',dst,off,len(kept)//2)
    dst[ip:ip+2*r[0]]=kept+bytes(6*len(skip))
    check(len(dst)==len(buf),'Tamanho da cabine alterado')
    log.append('Saida: removidas %d faces da peca %d'%(len(skip),i))
    return bytes(dst)

def extract(root,here):
    name='vehicle/bus/scania_touring_23/cabin/cab_129h4.pmg'
    log=['41527 2.0 | Scania Touring 12,9 m | cabine externa']
    try:
        model=root/name
        check(model.is_file(),'Cabine 129h4 ausente')
        mat=(root/'automat/1c/1cf2f866743bd4a7.mat')
        check(mat.is_file() and b'eut2.glass' in mat.read_bytes(),'Material de vidro diferente do relatorio')
        mesh=remove_exit(remove_glass(model.read_bytes(),log),log)
        dest=here/'Santa_Cruz_41527_Touring_129_4x2_2.0.scs'
        temp=dest.with_suffix('.scs.tmp')
        with zipfile.ZipFile(here/'Base_41527.dat') as base,zipfile.ZipFile(temp,'w') as out:
            check(base.testzip() is None,'Base danificada')
            for path in base.namelist()+[name]:
                entry=Entry(path);entry.create_system=0;entry.external_attr=32
                data=mesh if path==name else base.read(path)
                if path.endswith('/painel_a.pmg'):data=transform_panel(data,mesh,log)
                out.writestr(entry,data,compress_type=zipfile.ZIP_DEFLATED)
        with zipfile.ZipFile(temp) as z:
            check(z.testzip() is None and z.read(name)==mesh and all(i.flag_bits==2048 for i in z.infolist()),'Falha ao validar pacote')
        verify(temp,log);temp.replace(dest)
        log.append('Pacote criado. Verificar no jogo.')
        print('Mod gerado em',dest)
    except Exception as exc:
        log.append(str(exc));raise
    finally:
        report=here/'Relatorio_41527.txt'
        report.write_text('\n'.join(log),encoding='utf8')
        print('Relatorio:',report)
class Entry(zipfile.ZipInfo):
    def _encodeFilenameFlags(self):return self.filename.encode('utf8'),self.flag_bits|2048

CAB='vehicle/bus/scania_touring_23/cabin/cab_129h4.pmg'
PANEL='vehicle/bus/upgrade/santa_cruz/painel41527/painel_a.pmg'
def verify(path,log):
    with zipfile.ZipFile(path) as z:
        check(z.testzip() is None and all(i.flag_bits==2048 for i in z.infolist()),'Falha de integridade.')
        cab=z.read(CAB)
        check(len(cab)==2602580 and dict(pieces(cab))[4][0]==7959,'Cabine diferente da cabine esperada.')
        panel=z.read(PANEL)
        r=next(pieces(panel))[1]
        check(r[15]==36 and r[-1]+2*r[0]==len(panel),'Painel incompleto.')
        roofpts=sum(abs(unpack_from('<f',panel,r[16]+36*i+28)[0]-.0390625)<.000001 for i in range(r[1]))
        check(roofpts>=3 and roofpts%3==0 and r[1]>roofpts,'Tampa vermelha ou painel ausente.')
        paint=z.read('def/vehicle/bus/scania.touring_23/paint_job/sc41527v20.sii')
        for p in [b'warnsticker/sc41527pnla.sii',b'mirror/standard_fullpaint.sii',b'r_logo/basic.sii',b'f_intake/standard_paint.sii',b'f_bumper/standard_paint.sii']:
            check(p in paint,'Acessorio ausente.')
        check('def/vehicle/bus/scania.touring_23/accessory/warnsticker/sc41527pnla.sii' in z.namelist(),'Sem definicao do painel.')
        log.append('Cabine sem vidro, painel e tampa do ar verificados. Triangulos da tampa: '+str(roofpts//3))
        print(log[-1])

if __name__ == "__main__":
    main()
