# -*- coding: utf-8 -*-
# البرنامج 5: العلاقات بين البكسلات: الجوار والاتصالية
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

def neighbors(r, c, rows, cols, kind=4):
    """إرجاع الجيران الأربعة أو الثمانية للبكسل (r,c) الواقعين داخل الصورة."""
    n4 = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
    nd = [(r - 1, c - 1), (r - 1, c + 1), (r + 1, c - 1), (r + 1, c + 1)]
    cand = n4 if kind == 4 else n4 + nd
    return [(i, j) for i, j in cand if 0 <= i < rows and 0 <= j < cols]

def distances(p, q):
    dx, dy = abs(p[0] - q[0]), abs(p[1] - q[1])
    return np.hypot(dx, dy), dx + dy, max(dx, dy)     # De, D4, D8

print('الجيران الأربعة للبكسل (0,0):', neighbors(0, 0, 5, 5, 4))
print('الجيران الثمانية للبكسل (2,2):', neighbors(2, 2, 5, 5, 8))
print('المسافات De وD4 وD8 بين (2,3) و(5,7):', distances((2, 3), (5, 7)))

# المكوّنات المتصلة لصورة ثنائية صغيرة (الشكل 3-3)
img = np.array([[0,0,0,0,0,0,0,0,0], [0,1,1,0,0,0,0,1,0], [0,1,1,0,0,0,1,0,0],
                [0,0,0,1,0,0,0,0,0], [0,0,0,0,1,1,0,0,0], [0,0,0,0,1,1,0,1,1],
                [0,1,0,0,0,0,0,1,1], [0,0,0,0,0,0,0,0,0]], np.uint8)
n4, lab4 = cv2.connectedComponents(img, connectivity=4)
n8, lab8 = cv2.connectedComponents(img, connectivity=8)
print('عدد المكوّنات بالاتصالية الرباعية:', n4 - 1)
print('عدد المكوّنات بالاتصالية الثمانية:', n8 - 1)

# خريطة الاتصالية: عدد الجيران الثمانية الذين يمتلكون القيمة الثنائية نفسها
gray = cv2.imread('images/cameraman.tif', 0)
_, b = cv2.threshold(gray, 100, 1, cv2.THRESH_BINARY)
same = sum((np.roll(np.roll(b, dr, 0), dc, 1) == b).astype(np.uint8)
           for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0))
for i, (im, t) in enumerate([(lab4, 'تسمية بالاتصالية الرباعية'), (lab8, 'تسمية بالاتصالية الثمانية'), (same, 'خريطة الاتصالية (0-8)')]):
    plt.subplot(1, 3, i + 1); plt.imshow(im, cmap='nipy_spectral' if i < 2 else 'viridis'); plt.title(t); plt.axis('off')
plt.show()
