# -*- coding: utf-8 -*-
# البرنامج 6: المدرج التكراري
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

def histogram(img, L=256):
    """المعادلة (4-6): عدّ البكسلات لكل مستوى رمادي."""
    h = np.zeros(L, dtype=int)
    for v in img.ravel():
        h[v] += 1
    return h

gray = cv2.imread('images/pirate.tif', 0)
h = histogram(gray)
c = np.cumsum(h)                                   # المعادلة (4-7)
print('تطابق المدرج اليدوي مع np.bincount:', np.array_equal(h, np.bincount(gray.ravel(), minlength=256)))
print('عدد البكسلات =', h.sum(), '| آخر قيمة تراكمية =', c[-1])

# معادلة المدرج بالمعادلة (5-5)
lut = np.round((255 / gray.size) * c).astype(np.uint8)
eq = lut[gray]

color = cv2.cvtColor(cv2.imread('images/peppers_color.tif'), cv2.COLOR_BGR2RGB)
plt.subplot(2, 3, 1); plt.imshow(gray, cmap='gray'); plt.title('الصورة الرمادية'); plt.axis('off')
plt.subplot(2, 3, 2); plt.bar(range(256), h, width=1, color='#1F4E9A'); plt.title('المدرج التكراري')
plt.subplot(2, 3, 3); plt.plot(c / c[-1], color='#C0392B'); plt.title('المدرج التراكمي المطبّع')
plt.subplot(2, 3, 4); plt.imshow(eq, cmap='gray'); plt.title('الصورة بعد المعادلة'); plt.axis('off')
plt.subplot(2, 3, 5); plt.bar(range(256), histogram(eq), width=1, color='#C0392B'); plt.title('المدرج بعد المعادلة')
plt.subplot(2, 3, 6)
for i, col in enumerate('rgb'):
    plt.plot(np.bincount(color[:, :, i].ravel(), minlength=256), col)
plt.title('مدرجات القنوات اللونية')
plt.show()
