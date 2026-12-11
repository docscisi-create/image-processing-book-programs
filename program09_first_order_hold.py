# -*- coding: utf-8 -*-
# البرنامج 9: تكبير الصورة بالاحتفاظ من الرتبة الأولى
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

def first_order_hold(image):
    """من N×N إلى (2N-1)×(2N-1) بمتوسط البكسلات المتجاورة: الصفوف ثم الأعمدة."""
    f = image.astype(float)
    rows = np.zeros((f.shape[0], 2 * f.shape[1] - 1))
    rows[:, 0::2] = f
    rows[:, 1::2] = (f[:, :-1] + f[:, 1:]) / 2
    out = np.zeros((2 * f.shape[0] - 1, rows.shape[1]))
    out[0::2, :] = rows
    out[1::2, :] = (rows[:-1, :] + rows[1:, :]) / 2
    return out

def first_order_hold_conv(image):
    """النتيجة نفسها بإدراج الأصفار ثم الالتفاف مع القناع (8-2)."""
    n, m = image.shape
    ext = np.zeros((2 * n - 1, 2 * m - 1)); ext[0::2, 0::2] = image
    mask = np.array([[0.25, 0.5, 0.25], [0.5, 1, 0.5], [0.25, 0.5, 0.25]])
    return cv2.filter2D(ext, -1, mask, borderType=cv2.BORDER_CONSTANT)

x = np.array([[8, 4, 8], [4, 8, 4], [8, 2, 8]])
print(first_order_hold(x))
print('طريقة الالتفاف تعطي النتيجة نفسها:', np.allclose(first_order_hold(x), first_order_hold_conv(x)))

roi = cv2.imread('images/cameraman.tif', 0)[110:174, 230:294]
f1 = first_order_hold(roi); f2 = first_order_hold(f1)
print('الأحجام:', roi.shape, '←', f1.shape, '←', f2.shape)
for i, (im, t) in enumerate([(roi, 'منطقة الاهتمام 64×64'), (f1, 'الرتبة الأولى مرة (127×127)'), (f2, 'الرتبة الأولى مرتين (253×253)')]):
    plt.subplot(1, 3, i + 1); plt.imshow(im, cmap='gray', interpolation='nearest'); plt.title(t); plt.axis('off')
plt.show()
