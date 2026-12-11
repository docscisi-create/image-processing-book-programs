# -*- coding: utf-8 -*-
"""
يولّد صورة GIF متحركة لكل برنامج تعرض خطوات تنفيذه:
  1) بطاقة العنوان وأمر التشغيل
  2) ظهور مخرجات الطرفية سطراً سطراً
  3) ظهور لوحات الشكل الناتج واحدةً بعد الأخرى
يُشغَّل من جذر المستودع:   python tools/make_gifs.py   (أو مع أرقام برامج: python tools/make_gifs.py 2 7)
"""
import sys, io, os, glob, runpy, contextlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image

W = 960                                  # عرض الصورة المتحركة بالبكسل
OUT = 'gifs'
AUTHORS = 'أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين'
FONT = ['DejaVu Sans Mono', 'Noto Sans Arabic', 'Arial', 'DejaVu Sans']
os.makedirs(OUT, exist_ok=True)


def fig_to_img(fig, dpi=100, bbox='tight'):
    buf = io.BytesIO()
    fig.savefig(buf, format='png', dpi=dpi, bbox_inches=bbox, facecolor=fig.get_facecolor())
    buf.seek(0)
    return Image.open(buf).convert('RGB')


def fit_width(im, w=W):
    return im.resize((w, max(1, int(im.size[1] * w / im.size[0]))), Image.LANCZOS)


def title_card(num, title, fname, H):
    fig = plt.figure(figsize=(9.6, H / 100), facecolor='white')
    fig.text(0.5, 0.56, 'البرنامج %d: %s' % (num, title), color='#222222', ha='center', va='center',
             fontsize=18, family=['Noto Sans Arabic', 'DejaVu Sans'])
    fig.text(0.5, 0.42, '$ python %s' % fname, color='#555555', ha='center', va='center',
             fontsize=14, family=FONT)
    fig.text(0.5, 0.22, 'كتاب معالجة الصور الرقمية — تأليف: ' + AUTHORS, color='#444444', ha='center',
             va='center', fontsize=11, family=['Noto Sans Arabic', 'DejaVu Sans'])
    im = fig_to_img(fig, bbox=None); plt.close(fig)
    return fit_width(im)


def is_ar(line):
    return any('؀' <= ch <= 'ۿ' for ch in line)


def terminal(lines, shown, cmd, H):
    hin = H / 100
    step = min(0.45, (hin - 0.7) / (len(lines) + 1))
    fs = 14 if step >= 0.4 else (12 if step >= 0.3 else 10)
    fig = plt.figure(figsize=(9.6, hin), facecolor='#1e1e1e')
    fig.text(0.015, 1 - 0.3 / hin, '$ python ' + cmd, color='#9fd3ff', fontsize=fs, family=FONT, va='top')
    for i, line in enumerate(lines[:shown]):
        y = 1 - (0.3 + step * (i + 1)) / hin
        # الأسطر التي فيها نص عربي تُحاذى يميناً كما تظهر في الطرفية العربية
        ar = is_ar(line)
        fam = ['Noto Sans Arabic', 'DejaVu Sans Mono'] if ar else FONT
        fig.text(0.985 if ar else 0.015, y, line, color='#e6e6e6', fontsize=fs, family=fam,
                 va='top', ha='right' if ar else 'left')
    im = fig_to_img(fig, bbox=None); plt.close(fig)
    return fit_width(im)


def capture(script):
    """تشغيل البرنامج مع التقاط المخرجات النصية والأشكال."""
    figs = []
    real_show = plt.show

    def fake_show(*a, **k):
        for num in plt.get_fignums():
            figs.append(plt.figure(num))
    plt.show = fake_show
    plt.rcParams['figure.figsize'] = (12.8, 4.2)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        runpy.run_path(script, run_name='__main__')
    plt.show = real_show
    for num in plt.get_fignums():
        if plt.figure(num) not in figs:
            figs.append(plt.figure(num))
    return buf.getvalue().rstrip('\n').split('\n') if buf.getvalue().strip() else [], figs


def build(script):
    num = int(os.path.basename(script)[7:9])
    with open(script, encoding='utf-8') as f:
        title = f.readlines()[1].split(':', 1)[1].strip()
    lines, figs = capture(script)
    fig_frames, fig_durs = [], []
    for fig in figs:
        axes = [ax for ax in fig.axes if ax.get_visible()]
        rows = len({round(ax.get_position().y0, 2) for ax in axes}) or 1
        fig.set_size_inches(12.8, 3.5 * rows + 0.4)
        fig.tight_layout()
        r = fig.canvas.get_renderer()
        bb = fig.get_tightbbox(r).padded(0.1)          # إطار ثابت لكل الخطوات
        for k in range(1, len(axes) + 1):
            for j, ax in enumerate(axes):
                ax.set_visible(j < k)
            fig_frames.append(fit_width(fig_to_img(fig, bbox=bb))); fig_durs.append(900)
        fig_durs[-1] = 3500
        plt.close(fig)
    plt.close('all')
    need = int(100 * (0.42 * (len(lines) + 1) + 0.6))
    H = max([fr.size[1] for fr in fig_frames] + [min(need, 700), 300])
    frames, durs = [title_card(num, title, os.path.basename(script), H)], [1800]
    for k in range(0, len(lines) + 1):
        frames.append(terminal(lines, k, os.path.basename(script), H)); durs.append(700 if k else 500)
    durs[-1] = 1800
    frames += fig_frames; durs += fig_durs
    H = max(fr.size[1] for fr in frames)
    out = []
    for fr in frames:
        canvas = Image.new('RGB', (W, H), fr.getpixel((2, 2)))   # لون خلفية الإطار نفسه
        canvas.paste(fr, (0, (H - fr.size[1]) // 2))
        out.append(canvas.quantize(colors=255, method=Image.MEDIANCUT, dither=Image.NONE))
    path = os.path.join(OUT, os.path.basename(script).replace('.py', '.gif'))
    out[0].save(path, save_all=True, append_images=out[1:], duration=durs, loop=0, optimize=True)
    print('حُفظ', path, '(%d إطاراً)' % len(out))


if __name__ == '__main__':
    scripts = sorted(glob.glob('program[0-9][0-9]_*.py'))
    if len(sys.argv) > 1:
        want = {int(a) for a in sys.argv[1:]}
        scripts = [s for s in scripts if int(s[7:9]) in want]
    for s in scripts:
        build(s)
