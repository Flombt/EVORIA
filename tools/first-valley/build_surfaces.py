"""Create original periodic PBR textures and PCM ambience. Uses Blender's NumPy."""
from pathlib import Path
import json
import struct
import wave
import zlib

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "Assets/_Project/Environment/FirstValley"
TEXTURES = ART / "Materials"
AUDIO = ROOT / "Assets/_Project/Audio/FirstValley"
SIZE = 512
RATE = 44100
SOFT_HIGHLIGHTS = {
    "Soil": (.071,.064,.048), "Grass": (.091,.105,.065),
    "Moss": (.115,.126,.061), "Granite": (.105,.101,.089),
    "Shale": (.069,.073,.078), "Gravel": (.119,.103,.091),
    "PineBark": (.098,.073,.052), "BirchBark": (.095,.091,.072),
}


def png(path, pixels):
    height, width, channels = pixels.shape

    def chunk(name, content):
        return (struct.pack(">I",len(content))+name+content+
                struct.pack(">I",zlib.crc32(name+content)&0xffffffff))

    raw = b"".join(b"\0"+row.tobytes() for row in pixels)
    header = struct.pack(">IIBBBBB",width,height,8,{3:2,4:6}[channels],0,0,0)
    path.write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR",header)+
                     chunk(b"IDAT",zlib.compress(raw,6))+chunk(b"IEND",b""))


def image(data):
    return np.rint(255*np.clip(data,0,1)).astype(np.uint8)


def smooth_noise(rng, across, along, size=SIZE):
    """Bicubic-eased value noise sampled across a wrapped grid."""
    x = np.arange(size)*across/size
    y = np.arange(size)*along/size
    xi, yi = x.astype(int), y.astype(int)
    ux, uy = x-xi, y-yi
    ux, uy = ux*ux*(3-2*ux), uy*uy*(3-2*uy)
    grid = rng.random((along,across))
    low = grid[yi[:,None],xi[None,:]]*(1-ux) + grid[yi[:,None],(xi+1)[None,:]%across]*ux
    high = (grid[((yi+1)%along)[:,None],xi[None,:]]*(1-ux) +
            grid[((yi+1)%along)[:,None],(xi+1)[None,:]%across]*ux)
    return low*(1-uy[:,None])+high*uy[:,None]


def stone_field(rng, columns, rows, jitter):
    x,y = np.meshgrid(np.arange(SIZE)*columns/SIZE, np.arange(SIZE)*rows/SIZE)
    cell_x,cell_y = x.astype(int), y.astype(int)
    centers = rng.uniform(.5-jitter,.5+jitter,(rows,columns,2))
    values = rng.uniform(-1,1,(rows,columns))
    nearest = np.full(x.shape, np.inf)
    second = nearest.copy()
    tint = np.zeros(x.shape)
    for j in range(-1,2):
        for i in range(-1,2):
            idx_x,idx_y = (cell_x+i)%columns,(cell_y+j)%rows
            point = centers[idx_y,idx_x]
            dist = (x-cell_x-i-point[:,:,0])**2 + (y-cell_y-j-point[:,:,1])**2
            select = dist < nearest
            second = np.where(select,nearest,np.minimum(second,dist))
            nearest = np.minimum(nearest,dist)
            tint = np.where(select,values[idx_y,idx_x],tint)
    return np.sqrt(nearest),np.sqrt(second)-np.sqrt(nearest),tint


def texture_maps():
    entries = json.loads((ART/"Editor/FirstValleyPalette.json").read_text(encoding="utf-8"))["entries"]
    palette = {entry["name"]: entry for entry in entries}
    TEXTURES.mkdir(parents=True,exist_ok=True)
    for seed,(surface,highlight) in enumerate(SOFT_HIGHLIGHTS.items(), 13):
        rng = np.random.default_rng(seed)
        broad = smooth_noise(rng,6,6)-.5
        detail = smooth_noise(rng,29,31)-.5
        grain = rng.random((SIZE,SIZE))-.5
        height = broad*.22+detail*.39+grain*.12
        if surface in {"Gravel","Granite","Shale"}:
            distance,edge,tint = stone_field(rng, 27 if surface=="Gravel" else 18,
                                             31 if surface=="Gravel" else 13, .36)
            cracks = 1-np.clip(edge/.16,0,1)
            height += (tint*.12-cracks*.20) if surface != "Gravel" else (.43*np.cos(np.clip(distance,0,1)*1.57))
        elif surface == "PineBark":
            striation = smooth_noise(rng,38,4)
            height += .62*striation+.18*smooth_noise(rng,78,13)
        elif surface == "BirchBark":
            lenticels = np.clip((smooth_noise(rng,16,71)-.71)*6,0,1)
            height -= lenticels*.25
        elif surface in {"Grass","Moss"}:
            height += (smooth_noise(rng,61,49)-.5)*.43
        variance = (height-height.mean())*2.8 + detail*.32 + grain*.14
        base = np.asarray(palette[surface]["srgb"])
        albedo = base + variance[:,:,None]*np.asarray(highlight)*2
        if surface == "BirchBark":
            albedo *= (1-lenticels*.72)[:,:,None]
        if surface == "Gravel":
            albedo -= cracks[:,:,None]*.07
        normal_map(surface, height, 6.2)
        png(TEXTURES/f"{surface}_BaseColor.png",image(albedo))
        ao = np.clip(.90 + (height-height.mean())*.50, .57,1)
        smoothness = 1-palette[surface]["roughness"] + variance*.072
        png(TEXTURES/f"{surface}_Mask.png",
            image(np.stack((np.zeros_like(height),ao,np.ones_like(height),smoothness), axis=-1)))
    x,y = np.meshgrid(np.arange(SIZE)/SIZE,np.arange(SIZE)/SIZE)
    waves = sum(sin_wave(x,y,a,b) for a,b in ((3,7),(-5,8),(14,19),(27,-12),(47,6)))
    normal_map("Water",waves,5.2)


def sin_wave(x,y,a,b):
    return np.sin(2*np.pi*(a*x+b*y)) / (abs(a)+abs(b))**.44


def normal_map(surface, height, strength):
    dx = -strength * (np.roll(height,-1,axis=1) - np.roll(height,1,axis=1))
    dy = strength * (np.roll(height,-1,axis=0) - np.roll(height,1,axis=0))
    norm = np.sqrt(1+dx*dx+dy*dy)
    png(TEXTURES/f"{surface}_Normal.png",image(.5+.5*np.stack((dx/norm,dy/norm,1/norm),axis=-1)))


def band_noise(rng, length, low, high):
    frequencies = np.fft.rfftfreq(length, 1/RATE)
    response = (1-np.exp(-(frequencies/low)**4))*np.exp(-(frequencies/high)**2)
    spectrum = (rng.normal(size=response.shape)+1j*rng.normal(size=response.shape))*response
    noise = np.fft.irfft(spectrum,n=length)
    return noise/max(noise.std(),1e-6)


def ambience():
    AUDIO.mkdir(parents=True,exist_ok=True)
    length = RATE * 16
    t = np.arange(length)/RATE
    rng = np.random.default_rng(4037)
    gust = .55+.20*np.sin(2*np.pi*t/4)+.13*np.sin(2*np.pi*t/8+.8)
    wind = gust*(.60*band_noise(rng,length,75,850)+.15*band_noise(rng,length,600,3600))
    water = .47*band_noise(rng,length,250,2300)+.28*band_noise(rng,length,1550,6100)
    water *= .75+.12*np.sin(2*np.pi*t/2+.9)+.07*np.sin(2*np.pi*t/.5)
    birds = np.zeros(length)
    for start in (1.76,2.12,2.53,6.69,7.01,7.45,11.83,12.18,12.59):
        duration = rng.uniform(.120,.235)
        seg = int(RATE*duration)
        phase = np.linspace(0,1,seg,endpoint=False)
        pitch = rng.uniform(1950,2990)+960*np.sin(np.pi*phase)+85*np.sin(2*np.pi*phase*4)
        signal_phase = 2*np.pi*np.cumsum(pitch)/RATE
        chirp = np.sin(signal_phase)+.16*np.sin(2*signal_phase)
        offset = int(RATE*start)
        birds[offset:offset+seg] += chirp*np.sin(np.pi*phase)**2.4
    for name,samples,level in (("CanopyWind",wind,.33),("ShallowStream",water,.47),
                               ("WoodlandBirds",birds,.31)):
        samples = level*samples/max(np.max(np.abs(samples)),.001)
        # Equal endpoint values let the texture of wind and water wrap cleanly.
        edge = np.linspace(0,1,48)
        samples[:48] *= edge
        samples[-48:] *= edge[::-1]
        with wave.open(str(AUDIO/f"{name}.wav"),"wb") as file:
            file.setparams((1,2,RATE,0,"NONE","not compressed"))
            file.writeframes(np.rint(samples*32767).astype("<i2").tobytes())


if __name__ == "__main__":
    texture_maps()
    ambience()
