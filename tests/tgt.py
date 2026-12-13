# Ayudas para las pruebas (se cargan dentro de tests/server.py con exec)
def to_target():
    t.p.click("#menuBtn"); t.wait(0.6); t.p.click('[data-load="1"]'); t.wait(1.5)
    t.tap(72,88); t.wait(1.2); t.tap(136,88); t.wait(2)
    t.tap(30,44); t.wait(1.5); t.tap(30,44); t.wait(1.5); t.tap(60,20); t.wait(1.5)
def ewram(): return t.ev("Array.from(new Uint8Array(FireGBA.gba.mmu.memory[2].buffer))")
def spr(): return t.ev("(()=>{const o=FireGBA.gba.video.renderPath.oam.objs;return o.filter(s=>!s.disable&&s.y<160).map(s=>[s.tileBase,s.x,s.y])})()")
def until_player(maxn=60):
    n=0
    while n<maxn:
        st=t.state()
        if st["q"]["phase"]==0 and st["m"]["mapW"]>0 and t.ev("FireGBA.gba&&(()=>{const o=FireGBA.gba.video.renderPath.oam.objs;return o.some(s=>!s.disable&&s.y<160&&s.tileBase===2)})()"): return n
        t.btn("#app .right [data-btn=\"0\"]"); t.wait(0.7); n+=1
    return n
def units():
    return t.ev("""(()=>{const v=FireGBA.gba.mmu.memory[2].view,out=[];for(let i=0;i<0xC0;i++){const b=0x2BE4C+i*0x48;if(b+0x48>0x40000)break;const ch=v.getUint32(b,true);if((ch>>>24)!==8)continue;const st=v.getUint32(b+0x0C,true);if(st&0x4)continue;out.push([i<0x40?'A':(i<0x80?'R':'V'),i,v.getInt8(b+0x10),v.getInt8(b+0x11),v.getUint8(b+0x13),v.getUint8(b+0x12),st.toString(16)])}return out})()""")
def load(n):
    t.p.click("#menuBtn"); t.wait(0.5); t.p.click('[data-load="%d"]'%n); t.wait(1.5)
def save(n):
    t.p.click("#menuBtn"); t.wait(0.5); t.p.click('[data-save="%d"]'%n); t.wait(1.2); t.p.click("#closeBtn"); t.wait(0.3)
def tile(x,y):
    m=t.state()["m"]; return (x*16-m["camX"]+8, y*16-m["camY"]+8)
def tapt(x,y,w=1.6):
    t.tap(*tile(x,y)); t.wait(w)
def menu2(y,w=1.4):
    t.tap(40,y); t.wait(w); t.tap(40,y); t.wait(w)
def abtn(): t.btn('#app .right [data-btn="0"]')
def skip(maxn=80):
    n=0
    while n<maxn:
        st=t.state()
        if st["q"]["phase"]==0 and st["m"]["mapW"]>0 and t.ev("(()=>{const o=FireGBA.gba.video.renderPath.oam.objs;return o.some(s=>!s.disable&&s.y<160&&s.tileBase===2)})()"): return n
        if n%5==4: t.btn('#app .mid [data-btn="3"]')
        else: abtn()
        t.wait(0.6); n+=1
    return n
def hands(): return [(s["x"],s["y"]) for s in t.ev("FireGBA.sprites()") if s["tile"]==0]
def menu_items():
    # lee el texto del menú no es posible; devolvemos la posición de la mano
    return hands()
def attack(ux,uy,dx,dy,ex,ey,weapon_y=None):
    tapt(ux,uy,1.2); tapt(dx,dy,2.0)
    h=hands()
    if not h: print("sin menú"); return False
    # Atacar es la primera opción si existe: tocamos la fila de arriba dos veces
    y0=h[0][1]+8
    t.tap(40,y0); t.wait(1.3); t.tap(40,y0); t.wait(1.5)
    t.tap(60,weapon_y or 25); t.wait(1.5)
    if not t.ev("!!FireGBA.targetTile()"): print("no hay objetivo"); t.shot("err"); return False
    tapt(ex,ey,1.0)
    return True
def endturn():
    # menú del mapa: tocar una casilla vacía abre el menú; Fin es la última opción
    pass
def attack(ux,uy,dx,dy,ex,ey):
    tapt(ux,uy,1.3); tapt(dx,dy,2.0)
    h=hands()
    if not h: print("sin menú"); t.shot("err"); return False
    t.tap(h[0][0]+40,h[0][1]+8); t.wait(1.5)          # Atacar (ya marcado: un toque)
    h=hands()
    if h: t.tap(h[0][0]+50,h[0][1]+8); t.wait(1.5)    # arma marcada: un toque
    if not t.ev("!!FireGBA.targetTile()"): print("no hay objetivo"); t.shot("err"); return False
    tapt(ex,ey,1.0); t.wait(6); skip(8)
    return True
dp=None
def dpad(dx,dy):
    d=t.p.locator("#app .left [data-dpad]").bounding_box()
    x=d["x"]+d["width"]/2+dx*d["width"]*0.35; y=d["y"]+d["height"]/2+dy*d["height"]*0.35
    t.p.mouse.move(x,y); t.p.mouse.down(); t.wait(0.08); t.p.mouse.up(); t.wait(0.4)
def wait_unit(ux,uy,dx,dy):
    tapt(ux,uy,1.3); tapt(dx,dy,2.0)
    if not hands(): print("sin menú"); return False
    dpad(0,-1); abtn(); t.wait(1.2); return True
