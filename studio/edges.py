"""Frame-by-frame check that nothing in a loop video touches the frame edges.

For every frame, the outer margin (right edge first, then the other three sides) must
stay page-background coloured, apart from faint shadow. Prints the worst deviation per side.
"""
import subprocess, sys
W, H = 400, 225  # analysed at quarter size; margins below are in these pixels
BG = (11, 16, 15)
def frames(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={W}:{H}:flags=area', '-pix_fmt', 'rgb24', '-f', 'rawvideo', '-'], capture_output=True, check=True).stdout
    n = W * H * 3
    for i in range(0, len(raw), n):
        yield raw[i:i + n]
def worst(frame, xs, ys):
    m = 0
    for y in ys:
        row = y * W * 3
        for x in xs:
            p = row + x * 3
            m = max(m, abs(frame[p] - BG[0]), abs(frame[p + 1] - BG[1]), abs(frame[p + 2] - BG[2]))
    return m
ok = True
for path, margin in [(a, 4) for a in sys.argv[1:]]:
    sides = {'right': (range(W - margin, W), range(H)), 'left': (range(margin), range(H)), 'top': (range(W), range(margin)), 'bottom': (range(W), range(H - margin, H))}
    peak = {k: 0 for k in sides}; count = 0
    for f in frames(path):
        count += 1
        for k, (xs, ys) in sides.items():
            peak[k] = max(peak[k], worst(f, xs, ys))
    clean = all(v <= 8 for v in peak.values())
    ok &= clean
    print(path, count, 'frames', peak, 'OK' if clean else 'CONTENT AT EDGE')
sys.exit(0 if ok else 1)
