# Lädt freie Foto-Texturen (CC0, polyhaven.com) für die Blender-Gebäude:  python3 fetch_textures.py <zielordner>
import json,os,sys,urllib.request
UA={'User-Agent':'kk-texture-fetch/1.0'}
get=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60)
IDS=['concrete_slab_wall','concrete_wall_006','concrete_floor_worn_001','metal_plate','metal_plate_02','blue_metal_plate',
     'corrugated_iron_02','rusty_metal_02','factory_wall','metal_grate_rusty','painted_metal_shutter','asphalt_floor',
     'green_metal_rust','rusty_corrugated_iron','container_side','brushed_concrete','red_brick_03','plastered_wall_04']
out=sys.argv[1];os.makedirs(out,exist_ok=True)
for a in IDS:
    try:f=json.load(get('https://api.polyhaven.com/files/'+a))
    except Exception as e:print('fehlt',a,e);continue
    for key,name in (('Diffuse','diff'),('nor_gl','nor'),('Rough','rough'),('AO','ao'),('Displacement','disp')):
        m=f.get(key) or f.get(key.lower())
        if not m or '1k' not in m:continue
        u=(m['1k'].get('jpg') or m['1k'].get('png'))['url'];p=os.path.join(out,f'{a}_{name}.jpg')
        if not os.path.exists(p):open(p,'wb').write(get(u).read())
    print('ok',a)
