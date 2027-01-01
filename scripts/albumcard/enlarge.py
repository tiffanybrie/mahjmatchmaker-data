"""Sharp 4x enlarger for mat photos whose brand has nothing bigger (Jan 1 2027; Real-ESRGAN, runs on this machine, free).
Flat art and graphic mats: model 'art'. Photos, leather, fabric: 'photo'. ALWAYS look at the result beside the original: colours and design must be the same.
Setup once per machine:
  mkdir -p /home/claude/sr && cd /home/claude/sr
  curl -sLO https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth   (art, save as anime.pth)
  curl -sLo realesr.pth https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.5.0/realesr-general-x4v3.pth   (photo)
  pip install --target /home/claude/tch torch --index-url https://download.pytorch.org/whl/cpu
Usage: python3 enlarge.py art|photo <in> <out.jpg> [final longest side]"""
import sys; sys.path.insert(0, '/home/claude/tch')
import numpy as np, torch, torch.nn as nn, torch.nn.functional as F
from PIL import Image
kind, src, out = sys.argv[1:4]; side = int(sys.argv[4]) if len(sys.argv) > 4 else 0


class RDB(nn.Module):
    def __init__(s, n=64, g=32):
        super().__init__()
        for i in range(5): setattr(s, f'conv{i + 1}', nn.Conv2d(n + i * g, g if i < 4 else n, 3, 1, 1))
    def forward(s, x):
        f = [x]
        for i in range(4): f.append(F.leaky_relu(getattr(s, f'conv{i + 1}')(torch.cat(f, 1)), .2))
        return s.conv5(torch.cat(f, 1)) * .2 + x


class RRDB(nn.Module):
    def __init__(s): super().__init__(); s.rdb1, s.rdb2, s.rdb3 = RDB(), RDB(), RDB()
    def forward(s, x): return s.rdb3(s.rdb2(s.rdb1(x))) * .2 + x


class Net(nn.Module):
    def __init__(s, nb=6):
        super().__init__(); c = lambda a, b: nn.Conv2d(a, b, 3, 1, 1)
        s.conv_first = c(3, 64); s.body = nn.Sequential(*[RRDB() for _ in range(nb)]); s.conv_body = c(64, 64); s.conv_up1 = c(64, 64); s.conv_up2 = c(64, 64); s.conv_hr = c(64, 64); s.conv_last = c(64, 3)
    def forward(s, x):
        f = s.conv_first(x); f = f + s.conv_body(s.body(f)); l = lambda t: F.leaky_relu(t, .2); up = lambda t: F.interpolate(t, scale_factor=2, mode='nearest')
        return s.conv_last(l(s.conv_hr(l(s.conv_up2(up(l(s.conv_up1(up(f)))))))))


class V3(nn.Module):
    def __init__(s, nc=32):
        super().__init__(); b = [nn.Conv2d(3, 64, 3, 1, 1), nn.PReLU(64)]
        for _ in range(nc): b += [nn.Conv2d(64, 64, 3, 1, 1), nn.PReLU(64)]
        s.body = nn.ModuleList(b + [nn.Conv2d(64, 48, 3, 1, 1)]); s.up = nn.PixelShuffle(4)
    def forward(s, x):
        o = x
        for l in s.body: o = l(o)
        return s.up(o) + F.interpolate(x, scale_factor=4, mode='nearest')


d = torch.load('/home/claude/sr/' + ('anime.pth' if kind == 'art' else 'realesr.pth'), map_location='cpu'); d = d.get('params_ema') or d.get('params') or d
net = Net() if kind == 'art' else V3(); net.load_state_dict(d); net.eval()
im = Image.open(src).convert('RGB'); x = torch.from_numpy(np.asarray(im).copy()).float().permute(2, 0, 1)[None] / 255; H, W = x.shape[2:]
P, T = 12, 200; y = torch.zeros(1, 3, H * 4, W * 4)
with torch.no_grad():
    for a in range(0, H, T):
        for b in range(0, W, T):
            t, l, e, r = max(0, a - P), max(0, b - P), min(H, a + T + P), min(W, b + T + P); o = net(x[:, :, t:e, l:r])
            h, w = min(T, H - a), min(T, W - b); y[:, :, a * 4:(a + h) * 4, b * 4:(b + w) * 4] = o[:, :, (a - t) * 4:(a - t + h) * 4, (b - l) * 4:(b - l + w) * 4]
# keep the original's colour: swap in its low-frequency colour
base = F.interpolate(x, scale_factor=4, mode='bicubic', align_corners=False); k = lambda t: F.interpolate(F.avg_pool2d(t, 32, 32, ceil_mode=True), size=t.shape[2:], mode='bilinear', align_corners=False)
y = (y + k(base) - k(y)).clamp(0, 1); im = Image.fromarray((y[0].permute(1, 2, 0).numpy() * 255).round().astype('uint8'))
if side: f = side / max(im.size); im = im.resize((round(im.width * f), round(im.height * f)), Image.LANCZOS) if f < 1 else im
im.save(out, quality=94); print(out, im.size)
