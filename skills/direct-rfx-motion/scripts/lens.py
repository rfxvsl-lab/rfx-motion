#!/usr/bin/env python3
"""Perspective framing plus thin-lens estimates. No external packages."""
import argparse
import math

def calculate(mm, stop, focus, subject, background, height, width_px, height_px, coc):
    vals = (mm, stop, focus, subject, background, height, width_px, height_px, coc)
    if not all(math.isfinite(n) and n > 0 for n in vals):
        raise ValueError("Use finite positive values.")
    s, d, b = (1000 * v for v in (focus, subject, background))
    if min(s, d, b) <= mm:
        raise ValueError("Distances must exceed the focal length.")
    if b <= d:
        raise ValueError("Background must be behind the subject.")
    width = height * width_px / height_px
    pitch = height / height_px
    k = stop * coc * (s - mm) / mm**2
    def blur(z):
        return mm**2 * abs(z - s) / (stop * z * (s - mm)) / pitch
    return {
        'gate_width_mm': width, 'gate_height_mm': height,
        'horizontal_fov_deg': math.degrees(2 * math.atan(width / (2 * mm))),
        'vertical_fov_deg': math.degrees(2 * math.atan(height / (2 * mm))),
        'frame_width_at_subject_m': width * subject / mm,
        'frame_height_at_subject_m': height * subject / mm,
        'near_m': focus / (1 + k),
        'far_m': focus / (1 - k) if k < 1 else math.inf,
        'coc_px': coc / pitch, 'subject_blur_px': blur(d),
        'background_blur_px': blur(b)
    }

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--mm', type=float, required=True, help='Focal length in mm')
    p.add_argument('--stop', type=float, required=True, help='Aperture f-number')
    p.add_argument('--focus', type=float, required=True, help='Axial focus in metres')
    p.add_argument('--subject', type=float, help='Axial metres, defaults to focus')
    p.add_argument('--background', type=float, required=True, help='Axial metres')
    p.add_argument('--gate-height', type=float, default=36, help='Active height in mm')
    p.add_argument('--pixels', type=int, nargs=2, default=(1080,1920), metavar=('W','H'))
    p.add_argument('--coc', type=float, default=0.01875, help='Acceptable blur in mm')
    a = p.parse_args()
    try:
        res = calculate(a.mm, a.stop, a.focus, a.focus if a.subject is None else a.subject,
                        a.background, a.gate_height, *a.pixels, a.coc)
    except (ValueError, OverflowError, ZeroDivisionError) as err:
        p.error(str(err))
    for name, x in res.items():
        print(f"{name:28} {x:.5f}")
