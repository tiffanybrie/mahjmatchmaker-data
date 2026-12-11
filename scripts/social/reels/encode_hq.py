#!/usr/bin/env python3
"""One encoder for every reel / story video (docs/FYM-REEL-RULES.md "Video quality", Tiffany Dec 10 2026 11:53pm).
Frames reach x264 LOSSLESSLY (raw RGB over a pipe: never mjpeg / JPEG intermediates) and the whole timeline is encoded ONCE:
libx264 High, yuv420p (bt709), 30fps, CRF 15, preset slow, maxrate 20M / bufsize 40M, +faststart. An already-encoded clip that must be part
of the video (an approved end card) is decoded and fed through the same single encode with add_clip(), never joined and re-encoded later.
    enc = Encoder(out_mp4); enc.add_png(png_bytes) | enc.add_image(PIL image, n_frames) | enc.add_clip(mp4, frame_fn=None); enc.close()
gate(out_mp4) -> (ok, mbps): overall bitrate >= 8 Mbps for a moving 1080x1920 reel. (A reel made of held still images compresses far below
that at the same quality; for those the gate is the 100% frame check, and gate() says so.)"""
import io, subprocess
from PIL import Image
W, H, FPS = 1080, 1920, 30
class Encoder:
    def __init__(self, out, fps=FPS, crf=15):
        self.n = 0; self.out = out
        self.ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(fps), '-i', '-',
            '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-profile:v', 'high', '-preset', 'slow', '-crf', str(crf),
            '-maxrate', '20M', '-bufsize', '40M', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-r', str(fps), '-movflags', '+faststart', '-an', out], stdin=subprocess.PIPE)
    def add_image(self, im, n=1):
        assert im.size == (W, H), im.size; b = im.convert('RGB').tobytes()
        for _ in range(n): self.ff.stdin.write(b)
        self.n += n
    def add_png(self, png, n=1): self.add_image(Image.open(io.BytesIO(png)), n)
    def add_clip(self, mp4, frame_fn=None):
        """decode an existing clip and pass its frames through this encode (frame_fn(PIL image) -> PIL image re-lays a frame, e.g. for a story)"""
        d = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', mp4, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE); sz = W * H * 3
        while True:
            b = d.stdout.read(sz)
            if len(b) < sz: break
            if frame_fn: b = frame_fn(Image.frombytes('RGB', (W, H), b)).convert('RGB').tobytes()
            self.ff.stdin.write(b); self.n += 1
        d.wait()
    def close(self):
        self.ff.stdin.close(); assert self.ff.wait() == 0; return self.out
def gate(mp4, min_mbps=8.0):
    o = subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=bit_rate,duration', '-of', 'csv=p=0', mp4]).decode().strip().split(',')
    mbps = float(o[1]) / 1e6; return mbps >= min_mbps, round(mbps, 2), float(o[0])
