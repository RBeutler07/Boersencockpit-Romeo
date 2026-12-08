"""Real-ESRGAN (anime 6B, x4) für Cartoon-Figuren, mit Alpha-Kanal. Aufruf: python3 upscale.py in.png out.png"""
import sys, torch, numpy as np
import torch.nn as nn, torch.nn.functional as F
from PIL import Image


class RDB(nn.Module):
    def __init__(s, nf=64, gc=32):
        super().__init__()
        s.conv1 = nn.Conv2d(nf, gc, 3, 1, 1); s.conv2 = nn.Conv2d(nf + gc, gc, 3, 1, 1)
        s.conv3 = nn.Conv2d(nf + 2 * gc, gc, 3, 1, 1); s.conv4 = nn.Conv2d(nf + 3 * gc, gc, 3, 1, 1)
        s.conv5 = nn.Conv2d(nf + 4 * gc, nf, 3, 1, 1); s.l = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        x1 = s.l(s.conv1(x)); x2 = s.l(s.conv2(torch.cat((x, x1), 1))); x3 = s.l(s.conv3(torch.cat((x, x1, x2), 1)))
        x4 = s.l(s.conv4(torch.cat((x, x1, x2, x3), 1))); x5 = s.conv5(torch.cat((x, x1, x2, x3, x4), 1))
        return x5 * 0.2 + x


class RRDB(nn.Module):
    def __init__(s, nf=64):
        super().__init__(); s.rdb1, s.rdb2, s.rdb3 = RDB(nf), RDB(nf), RDB(nf)
    def forward(s, x): return s.rdb3(s.rdb2(s.rdb1(x))) * 0.2 + x


class RRDBNet(nn.Module):
    def __init__(s, nb=6, nf=64):
        super().__init__()
        s.conv_first = nn.Conv2d(3, nf, 3, 1, 1); s.body = nn.Sequential(*[RRDB(nf) for _ in range(nb)])
        s.conv_body = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_up1 = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_up2 = nn.Conv2d(nf, nf, 3, 1, 1)
        s.conv_hr = nn.Conv2d(nf, nf, 3, 1, 1); s.conv_last = nn.Conv2d(nf, 3, 3, 1, 1); s.l = nn.LeakyReLU(0.2, True)
    def forward(s, x):
        f = s.conv_first(x); f = f + s.conv_body(s.body(f))
        f = s.l(s.conv_up1(F.interpolate(f, scale_factor=2, mode="nearest")))
        f = s.l(s.conv_up2(F.interpolate(f, scale_factor=2, mode="nearest")))
        return s.conv_last(s.l(s.conv_hr(f)))


_net = None
def net():
    global _net
    if _net is None:
        _net = RRDBNet(); sd = torch.load(sys.argv[3] if len(sys.argv) > 3 else "anime6b.pth", map_location="cpu")
        _net.load_state_dict(sd.get("params_ema", sd.get("params", sd)), strict=True); _net.eval()
    return _net


def up(img):
    with torch.no_grad():
        x = torch.from_numpy(np.asarray(img, np.float32) / 255).permute(2, 0, 1)[None]
        y = net()(x).clamp(0, 1)[0].permute(1, 2, 0).numpy()
    return Image.fromarray((y * 255).round().astype(np.uint8))


def main(src, dst):
    im = Image.open(src).convert("RGBA")
    a = np.array(im); al = a[:, :, 3]
    # Farbe hinter transparenten Stellen mit Weiss füllen, damit keine dunklen Säume entstehen
    rgb = a[:, :, :3].astype(float); w = al[..., None] / 255.0
    rgb = (rgb * w + 255 * (1 - w)).astype(np.uint8)
    big = up(Image.fromarray(rgb))
    alpha = up(Image.fromarray(np.stack([al] * 3, -1))).convert("L")
    out = big.convert("RGBA"); out.putalpha(alpha)
    # weisse Säume an den Kanten entfernen: halbtransparente Randpixel mit Kernfarbe ersetzen
    out.save(dst)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
