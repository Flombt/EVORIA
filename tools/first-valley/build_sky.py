"""Build EVORIA's linear RGBE sky and a tone-mapped preview with NumPy."""
from pathlib import Path
import math
import struct
import zlib

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(__file__).resolve().parent
SKY = ROOT / "Assets/_Project/Environment/FirstValley/Sky"
WIDTH, HEIGHT = 2048, 1024
SUN_AZIMUTH, SUN_ELEVATION = 55, 22


def smooth(low, high, value):
    t = np.clip((value-low)/(high-low),0,1)
    return t*t*(3-2*t)


def mix(a, b, t):
    return a+(b-a)*t[...,None]


def lattice_noise(x, y, grid):
    ix, iy = np.floor(x).astype(np.int32), np.floor(y).astype(np.int32)
    u,v = x-ix,y-iy
    u,v = u*u*(3-2*u),v*v*(3-2*v)
    size = len(grid)
    a = grid[iy % size,ix % size]
    b = grid[iy % size,(ix+1) % size]
    c = grid[(iy+1) % size,ix % size]
    d = grid[(iy+1) % size,(ix+1) % size]
    return (a+(b-a)*u)*(1-v)+(c+(d-c)*u)*v


def cloud_noise(x, y, grid):
    return (
        .56*lattice_noise(x,y,grid)
        +.25*lattice_noise(x*2.12+13.1,y*2.03-7.2,grid)
        +.12*lattice_noise(x*4.31-4.2,y*4.47+7.5,grid)
        +.07*lattice_noise(x*8.81+6.1,y*8.55+14.3,grid)
    )


def sky_pixels(width,height):
    horizontal = (np.arange(width,dtype=np.float32)+.5)/width*(2*np.pi)-np.pi
    elevation = np.pi*(.5-(np.arange(height,dtype=np.float32)+.5)/height)
    x = np.cos(elevation[:,None])*np.sin(horizontal[None,:])
    z = np.cos(elevation[:,None])*np.cos(horizontal[None,:])
    y = np.broadcast_to(np.sin(elevation[:,None]),(height,width))
    altitude = np.maximum(y,0)
    sky_zenith = np.array([470,890,1720],dtype=np.float32)
    sky_horizon = np.array([3530,3940,4310],dtype=np.float32)
    haze = np.exp(-6.4*altitude)
    color = mix(sky_zenith,sky_horizon,haze)
    sun_azimuth,sun_elevation = np.radians([SUN_AZIMUTH,SUN_ELEVATION])
    facing = np.clip(
        x*math.sin(sun_azimuth)*math.cos(sun_elevation)
        +y*math.sin(sun_elevation)
        +z*math.cos(sun_azimuth)*math.cos(sun_elevation),-1,1)
    glow = np.maximum(facing,0)**27
    color += np.array([4950,2780,1070],dtype=np.float32)*glow[...,None]
    color += np.array([1350,620,140],dtype=np.float32)*(haze*np.maximum(facing,0)**5)[...,None]

    grid = np.random.default_rng(281126).random((256,256),dtype=np.float32)
    air = np.maximum(y,.055)
    plane_x = (x*.93+z*.37)/air
    plane_y = (z*.93-x*.37)/air
    low = cloud_noise(plane_x*.87+3.7,plane_y*1.31-6.1,grid)
    high = cloud_noise(plane_x*.29-12.2,plane_y*.55+23.3,grid)
    cluster = lattice_noise(plane_x*.27+8.4,plane_y*.30-11.6,grid)
    low = low+.13*(cluster-.5)
    edge = smooth(.49,.67,low)*smooth(.02,.13,altitude)
    thin = smooth(.59,.82,high)*smooth(.08,.23,altitude)
    backlight = np.maximum(facing,0)**3.7
    cloud_base = mix(np.array([1250,1410,1640]),np.array([4680,3850,2920]),backlight)
    cloud_white = mix(np.array([3150,3660,4210]),np.array([7920,5820,3580]),backlight)
    insulation = smooth(.54,.75,low)
    color = mix(color,mix(cloud_white,cloud_base,insulation),edge*.9)
    color = mix(color,cloud_white,thin*.48*(1-edge))
    aureole = np.maximum(facing,0)**500
    color += np.array([8800,5910,3300])*(aureole*(1-edge*.7))[...,None]
    # A small disc is visible in the panorama. The scene sun supplies direct shadows.
    disc = smooth(math.cos(math.radians(.35)),math.cos(math.radians(.22)),facing)
    color += np.array([68000,47900,29600])*(disc*(1-edge*.8))[...,None]

    ground = mix(np.array([124,117,102]),np.array([2620,2710,2650]),np.exp(16*np.minimum(y,0)))
    return np.maximum(mix(ground,color,smooth(-.043,.035,y)),0).astype(np.float32)


def rgbe(pixels):
    brightest = pixels.max(axis=2)
    fraction, exponent = np.frexp(brightest)
    factor = np.divide(fraction*256,np.maximum(brightest,1e-32))
    result = np.empty((*brightest.shape,4),dtype=np.uint8)
    result[:,:,:3] = np.minimum(pixels*factor[:,:,None],255).astype(np.uint8)
    result[:,:,3] = (exponent+128).astype(np.uint8)
    result[brightest < 1e-32] = 0
    return result


def channel_rle(channel):
    output = bytearray()
    cursor = 0
    while cursor < len(channel):
        end = cursor+1
        while end < len(channel) and end-cursor < 127 and channel[end] == channel[cursor]:
            end += 1
        if end-cursor >= 4:
            output.extend((128+end-cursor,channel[cursor]))
            cursor = end
            continue
        literal_start = cursor
        cursor += 1
        while cursor < len(channel) and cursor-literal_start < 128:
            if channel[cursor:cursor+4].count(channel[cursor]) >= 4:
                break
            cursor += 1
        output.append(cursor-literal_start)
        output.extend(channel[literal_start:cursor])
    return output


def write_hdr(path,pixels):
    height,width,_ = pixels.shape
    with path.open("wb") as file:
        file.write(f"#?RADIANCE\n# Original sky for EVORIA\nFORMAT=32-bit_rle_rgbe\n\n-Y {height} +X {width}\n".encode())
        for row in rgbe(pixels):
            file.write(bytes((2,2,width>>8,width&255)))
            for channel in row.T:
                file.write(channel_rle(channel.tobytes()))


def write_preview(path,pixels):
    width,height = 1080,480
    rows,cols = np.mgrid[:height,:width]
    u = (cols+.5-width*.5)/(width*.5)*math.tan(math.radians(48))
    v = (height*.5-rows-.5)/(width*.5)*math.tan(math.radians(48))
    azimuth,elevation = np.radians([SUN_AZIMUTH-14,21])
    forward = np.array([math.sin(azimuth)*math.cos(elevation),
                        math.sin(elevation),math.cos(azimuth)*math.cos(elevation)])
    right = np.array([math.cos(azimuth),0,-math.sin(azimuth)])
    up = np.cross(forward,right)
    d = forward+u[:,:,None]*right+v[:,:,None]*up
    d = d/np.linalg.norm(d,axis=2,keepdims=True)
    longitude = np.arctan2(d[:,:,0],d[:,:,2])
    latitude = np.arcsin(d[:,:,1])
    px = (longitude/(2*np.pi)+.5)*pixels.shape[1]-.5
    py = np.clip((.5-latitude/np.pi)*pixels.shape[0]-.5,0,pixels.shape[0]-1)
    xx,yy = np.floor(px).astype(int),np.floor(py).astype(int)
    right = (xx+1)%pixels.shape[1]
    below = np.minimum(yy+1,pixels.shape[0]-1)
    left = xx%pixels.shape[1]
    top_row = mix(pixels[yy,left],pixels[yy,right],px-xx)
    next_row = mix(pixels[below,left],pixels[below,right],px-xx)
    rgb = mix(top_row,next_row,py-yy)/5500
    rgb = rgb/(1+rgb)
    srgb = np.where(rgb <= .0031308,12.92*rgb,1.055*rgb**(1/2.4)-.055)
    ldr = (np.clip(srgb,0,1)*255+.5).astype(np.uint8)

    def chunk(name,content):
        crc = zlib.crc32(name+content)&0xffffffff
        return struct.pack(">I",len(content))+name+content+struct.pack(">I",crc)

    raw = b"".join(b"\0"+row.tobytes() for row in ldr)
    path.write_bytes(b"\x89PNG\r\n\x1a\n"+
                     chunk(b"IHDR",struct.pack(">IIBBBBB",width,height,8,2,0,0,0))+
                     chunk(b"IDAT",zlib.compress(raw))+chunk(b"IEND",b""))


def main():
    SKY.mkdir(parents=True,exist_ok=True)
    pixels = sky_pixels(WIDTH,HEIGHT)
    write_hdr(SKY/"FirstValleyLateAfternoon.hdr",pixels)
    write_preview(SOURCE/"first-valley-sky-preview.png",pixels)


if __name__ == "__main__":
    main()
