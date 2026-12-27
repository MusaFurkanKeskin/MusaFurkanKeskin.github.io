"""Small line drawings for the four research areas on the home page. Colours follow the card (var(--c)) and the theme."""
import math, random


def _trace(x0, x1, y, amp, seed):
    """Random fluctuation around y whose size grows along the path, as phase noise does with distance."""
    rnd, v, pts, n = random.Random(seed), 0.0, [], int((x1 - x0) / 2.5)
    for i in range(n + 1):
        v = 0.72 * v + rnd.gauss(0, 1)
        pts.append(f"{x0 + (x1 - x0) * i / n:.1f},{y + max(-1.9, min(1.9, v)) * amp * i / n:.1f}")
    return " ".join(pts)


def _car(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path class="f" d="M-15 5V-1Q-15 -4 -11 -4L-7 -11H5L11 -4Q15 -3 15 1V5Z"/>'
            f'<circle class="w" cx="-8" cy="6" r="3.6"/><circle class="w" cx="8" cy="6" r="3.6"/></g>')


def _antenna(x, y):
    return (f'<path class="l" d="M{x} {y + 26}L{x} {y - 8}M{x - 7} {y + 26}L{x} {y - 2}L{x + 7} {y + 26}"/><circle class="f" cx="{x}" cy="{y - 10}" r="3.4"/>'
            f'<path class="l" d="M{x + 7} {y - 17}q5 7 0 14M{x + 12} {y - 21}q8 11 0 22"/>')


def impairments():
    return (_antenna(16, 56) + f'<polyline class="t" points="{_trace(36, 104, 32, 5, 4)}"/>' + _car(123, 32)
            + f'<polyline class="l" points="{_trace(36, 198, 80, 13, 11)}"/>' + _car(219, 80))


def coherent():
    cx, cy, out = 122, 54, ""
    for x, y in ((22, 24), (70, 12), (150, 12), (214, 28), (226, 82), (164, 98), (84, 98), (26, 82)):
        d = math.hypot(cx - x, cy - y)
        ux, uy = (cx - x) / d, (cy - y) / d
        out += (f'<path class="d" d="M{x + 11 * ux:.1f} {y + 11 * uy:.1f}L{cx - 17 * ux:.1f} {cy - 17 * uy:.1f}"/>'
                f'<path class="f" d="M{x} {y - 7}l7 12h-14z"/>')
    star = " ".join(f"{cx + r * math.sin(math.pi * k / 5):.1f},{cy - r * math.cos(math.pi * k / 5):.1f}" for k in range(10) for r in [9 if k % 2 == 0 else 3.8])
    return out + f'<circle class="g" cx="{cx}" cy="{cy}" r="16"/><polygon class="f" points="{star}"/>'


def tradeoffs():
    curve = " ".join(f"{46 + 160 * u:.1f},{20 + 66 * (1 - (1 - u ** 3.2) ** (1 / 1.5)):.1f}" for u in [i / 60 for i in range(61)])
    u = 0.72
    return (f'<path class="a" d="M36 10V96H222"/><polygon class="g" points="36,20 {curve} 206,96 36,96"/><polyline class="l" points="{curve}"/>'
            f'<circle class="f" cx="{46 + 160 * u:.1f}" cy="{20 + 66 * (1 - (1 - u ** 3.2) ** (1 / 1.5)):.1f}" r="5.5"/>'
            '<text x="222" y="109" text-anchor="end">communication</text><text transform="translate(28 96) rotate(-90)">sensing</text>')


def trust():
    sat = ('<g transform="translate(38 24) rotate(-24)"><rect class="f" x="-6" y="-7" width="12" height="14" rx="2"/>'
           '<path class="l" d="M-6 0h-4M6 0h4"/><rect class="l" x="-24" y="-5" width="14" height="10"/><rect class="l" x="10" y="-5" width="14" height="10"/></g>')
    shield = ('<path class="g" d="M120 22L146 31V52Q146 76 120 88Q94 76 94 52V31Z"/><path class="l" d="M120 22L146 31V52Q146 76 120 88Q94 76 94 52V31Z"/>'
              '<path class="l" style="stroke-width:4" d="M108 54l9 9l16 -18"/>')
    return sat + shield + '<path class="d" d="M56 34L90 46M150 62L182 74"/>' + _car(206, 84, 1.15)


def svg(key):
    body = {"impairments": impairments, "coherent": coherent, "tradeoffs": tradeoffs, "trust": trust}[key]()
    return f'<svg class="art" viewBox="0 0 244 112" aria-hidden="true">{body}</svg>'
