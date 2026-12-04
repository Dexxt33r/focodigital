import math, random
from pathlib import Path
import numpy as np
import trimesh

ROOT=Path(r"C:\Users\Administrator\Desktop\Agencia\site_nogit")
OUT=ROOT/"models"/"burger-plated-realistic.glb"
random.seed(48)
rng=np.random.default_rng(48)
parts=[]

def colorize(mesh, base, variation=8, seed=None):
    r=np.random.default_rng(seed if seed is not None else random.randrange(999999))
    n=len(mesh.vertices)
    noise=r.normal(0,variation,(n,1))
    base=np.array(base,dtype=float)
    rgb=np.clip(base[None,:3]+noise,0,255).astype(np.uint8)
    alpha=np.full((n,1),int(base[3] if len(base)>3 else 255),dtype=np.uint8)
    mesh.visual.vertex_colors=np.concatenate([rgb,alpha],axis=1)
    return mesh

def add(mesh,name,base,var=8,seed=None):
    mesh=mesh.copy()
    mesh.metadata["name"]=name
    colorize(mesh,base,var,seed)
    parts.append(mesh)
    return mesh

def lathe(profile, name, base, var=5, seg=160):
    verts=[]; faces=[]
    for j,(rad,y) in enumerate(profile):
        for i in range(seg):
            a=2*math.pi*i/seg
            rr=rad*(1+.006*math.sin(a*7+j*.8))
            verts.append([rr*math.cos(a),y,rr*math.sin(a)])
    for j in range(len(profile)-1):
        for i in range(seg):
            a=j*seg+i; b=j*seg+(i+1)%seg
            c=(j+1)*seg+(i+1)%seg; d=(j+1)*seg+i
            faces.extend([[a,b,c],[a,c,d]])
    m=trimesh.Trimesh(vertices=verts,faces=faces,process=False)
    return add(m,name,base,var)

def ellipsoid(pos, scale, name, base, var=8, sub=3):
    m=trimesh.creation.icosphere(subdivisions=sub,radius=1)
    m.apply_scale(scale); m.apply_translation(pos)
    return add(m,name,base,var)

# Handmade ceramic plate: shallow well, rolled rim and a subtle foot.
lathe([(0.001,.012),(.115,.012),(.145,.013),(.163,.017),(.174,.022),(.176,.026),
       (.173,.030),(.165,.032),(.151,.029),(.137,.023),(.115,.020),(.001,.020)],
      "White glazed ceramic plate", [226,224,216,255], 2)
lathe([(.125,.008),(.137,.009),(.143,.012),(.140,.015),(.128,.014)],
      "Plate foot ring", [185,184,177,255], 2)

# Bottom bun, softly compressed with natural baked variation.
lathe([(.001,.035),(.045,.035),(.068,.037),(.078,.042),(.080,.049),
       (.077,.055),(.068,.058),(.001,.058)],
      "Toasted bottom brioche bun", [184,112,48,255], 15)

# Lettuce leaves: broad ruffled radial ribbons around the patty.
for leaf in range(7):
    start=leaf*2*math.pi/7 + random.uniform(-.18,.18)
    verts=[]; faces=[]
    steps=34
    for j in range(steps):
        t=j/(steps-1)
        for k in range(5):
            q=k/4
            ang=start + t*.95 + (q-.5)*.56
            rad=.061 + .027*t + .005*math.sin(t*13+leaf)*math.sin(q*math.pi)
            y=.063 + .003*math.sin(ang*9+leaf) + .004*math.sin(t*17+leaf*2)*(q-.5)
            verts.append([rad*math.cos(ang),y,rad*math.sin(ang)])
    for j in range(steps-1):
        for k in range(4):
            a=j*5+k; faces.extend([[a,a+1,a+6],[a,a+6,a+5]])
    m=trimesh.Trimesh(vertices=verts,faces=faces,process=False)
    add(m,"Ruffled fresh lettuce leaf", [71+leaf%3*8,133+leaf%2*12,49,255], 13)

# Tomato slices with irregular outer contours and seed pockets.
for idx,ang in enumerate([.6,2.65,4.55]):
    cx=.008*math.cos(ang); cz=.008*math.sin(ang)
    prof=[(.001,.067),(.047,.067),(.052,.069),(.051,.073),(.001,.073)]
    m=lathe(prof,"Fresh tomato slice", [190,48,34,255], 9, 96)
    m.apply_translation([cx,0,cz])
    # Add visible pale seed chambers on top surface.
    for q in range(5):
        a=2*math.pi*q/5+ang
        ellipsoid([cx+.025*math.cos(a),.074,cz+.025*math.sin(a)],
                  [.006,.0012,.003],"Tomato seed gel",[242,170,112,255],5,2)

# Char-grilled beef patty with an irregular, craggy edge.
n=160
verts=[]
for ring,(rad,y) in enumerate([(.001,.074),(.047,.074),(.060,.076),(.064,.082),(.061,.091),(.054,.094),(.001,.094)]):
    for i in range(n):
        a=2*math.pi*i/n
        edge=1+.035*math.sin(a*9+.4)+.018*math.sin(a*17+ring)
        rr=rad*edge
        yy=y + (.0018*math.sin(a*11+ring*1.7) if ring in (2,3,4,5) else 0)
        verts.append([rr*math.cos(a),yy,rr*math.sin(a)])
faces=[]
for j in range(6):
    for i in range(n):
        a=j*n+i; b=j*n+(i+1)%n; c=(j+1)*n+(i+1)%n; d=(j+1)*n+i
        faces.extend([[a,b,c],[a,c,d]])
patty=trimesh.Trimesh(vertices=verts,faces=faces,process=False)
add(patty,"Irregular seared beef patty",[91,48,29,255],23)

# Dark toasted crust flecks on patty surface.
for i in range(95):
    a=random.uniform(0,2*math.pi); rr=random.uniform(.035,.057)
    x,z=rr*math.cos(a),rr*math.sin(a)
    ellipsoid([x,.093+random.uniform(0,.001),z],
              [random.uniform(.001,.003),.0007,random.uniform(.001,.002)],
              "Charred grill mark",[43,29,23,255],5,1)

# Melted cheddar sheet: softly uneven square with corners draping over patty.
verts=[]; faces=[]; N=25
for j in range(N):
    z=-.068 + .136*j/(N-1)
    for i in range(N):
        x=-.068 + .136*i/(N-1)
        r=max(abs(x),abs(z))
        wave=.0025*math.sin(x*95+z*37)+.0018*math.sin(z*83-x*29)
        y=.097 - max(0,r-.047)*.52 + wave
        verts.append([x,y,z])
for j in range(N-1):
    for i in range(N-1):
        a=j*N+i; faces.extend([[a,a+1,a+N+1],[a,a+N+1,a+N]])
cheese=trimesh.Trimesh(vertices=verts,faces=faces,process=False)
add(cheese,"Naturally melted cheddar cheese", [244,164,42,255], 12)

# Onion rings, partially visible below the top bun.
for idx,rad in enumerate([.043,.032]):
    ring=lathe([(rad,.099),(rad+.002,.100),(rad+.001,.102),(rad-.001,.103)],
               "Fresh white onion ring",[235,224,196,255],4,100)

# Upper bun: organic domed brioche, gently asymmetrical with a baked gradient.
verts=[]; faces=[]
rings=32; seg=160
for j in range(rings):
    t=(j/(rings-1))*(math.pi/2)
    rr=.069*math.sin(t)
    for i in range(seg):
        a=2*math.pi*i/seg
        wobble=1+.012*math.sin(a*5+1.2)+.009*math.sin(a*11+2.1)
        x=rr*wobble*math.cos(a); z=rr*wobble*math.sin(a)
        y=.102 + .048*math.cos(t) + .0015*math.sin(a*6+t*4)*math.sin(t)
        verts.append([x,y,z])
for j in range(rings-1):
    for i in range(seg):
        a=j*seg+i; b=j*seg+(i+1)%seg
        c=(j+1)*seg+(i+1)%seg; d=(j+1)*seg+i
        faces.extend([[a,b,c],[a,c,d]])
bun=trimesh.Trimesh(vertices=verts,faces=faces,process=False)
# Vertex color gradient from golden sides to toasted crown.
yy=bun.vertices[:,1]
grad=np.clip((yy-.105)/.045,0,1)
colors=np.zeros((len(yy),4),dtype=np.uint8)
noise=rng.normal(0,5,len(yy))
for k,(lo,hi) in enumerate([(183,224),(105,166),(43,91)]):
    colors[:,k]=np.clip(lo+(hi-lo)*grad+noise,0,255)
colors[:,3]=255
bun.visual.vertex_colors=colors
bun.metadata["name"]="Hand-shaped golden brioche crown"
parts.append(bun)

# Sesame seeds individually placed on the bun crown, varied sizes and orientations.
for i in range(85):
    a=random.uniform(0,2*math.pi)
    rr=math.sqrt(random.uniform(.05,.82))*.061
    x,z=rr*math.cos(a),rr*math.sin(a)
    y=.102+.048*math.sqrt(max(0,1-(rr/.069)**2))+.001
    seed=trimesh.creation.icosphere(subdivisions=2,radius=1)
    seed.apply_scale([random.uniform(.0011,.0020),.00055,random.uniform(.0007,.0011)])
    seed.apply_transform(trimesh.transformations.rotation_matrix(random.uniform(-.7,.7),[0,1,0]))
    seed.apply_translation([x,y,z])
    add(seed,"Individual toasted sesame seed",[232,211,165,255],8)

# Golden fries, individually shaped and scattered naturally on the plate.
for i in range(31):
    a=random.uniform(0,2*math.pi)
    rr=random.uniform(.092,.142)
    x,z=rr*math.cos(a),rr*math.sin(a)
    length=random.uniform(.034,.062)
    radius=random.uniform(.0025,.0042)
    fry=trimesh.creation.cylinder(radius=radius,height=length,sections=10)
    # cylinder's long axis is Z; orient close to plate plane with varied directions.
    angle=random.uniform(-1.15,1.15)
    rot=trimesh.transformations.rotation_matrix(math.pi/2+random.uniform(-.12,.12),[1,0,0])
    rot2=trimesh.transformations.rotation_matrix(angle,[0,1,0])
    fry.apply_transform(rot2@rot)
    fry.apply_translation([x,.030+random.uniform(0,.009),z])
    add(fry,"Hand-cut golden french fry",[207+random.randint(-8,8),151+random.randint(-12,12),67+random.randint(-10,10),255],10)

# Tiny crumbs and seasoning on the plate add a less sterile, restaurant-plated feel.
for i in range(65):
    a=random.uniform(0,2*math.pi); rr=random.uniform(.075,.16)
    x,z=rr*math.cos(a),rr*math.sin(a)
    s=random.uniform(.0005,.0014)
    ellipsoid([x,.033,z],[s,s*.45,s*.7],"Toasted crumb",[125,83,49,255],4,1)

scene=trimesh.Scene()
for i,m in enumerate(parts):
    scene.add_geometry(m,node_name=f"food_part_{i:03d}",geom_name=m.metadata.get("name",f"part_{i}"))
blob=scene.export(file_type="glb")
OUT.write_bytes(blob)
print("Created",OUT,"bytes",len(blob),"parts",len(parts))
print("Bounds",scene.bounds.tolist())
