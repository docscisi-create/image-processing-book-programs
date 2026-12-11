# -*- coding: utf-8 -*-
# البرنامج 11: مرشح إزالة الضوضاء (الوسيط)
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

def order_filter(image, size=3, stat=np.median):
    """الترشيح الترتيبي: استبدال كل بكسل بإحصاء من نافذته."""
    k = size // 2; f = image.astype(float); out = f.copy()
    for r in range(k, f.shape[0] - k):
        for c in range(k, f.shape[1] - k):
            out[r, c] = stat(f[r - k:r + k + 1, c - k:c + k + 1])
    return out

I = np.array([[5, 21, 43, 15, 52], [16, 13, 51, 11, 34], [20, 25, 11, 32, 15],
              [15, 23, 33, 12, 17], [17, 34, 32, 30, 34]])
for name, f in [('الوسيط', np.median), ('الأدنى', np.min), ('الأعلى', np.max)]:
    print(name, order_filter(I, 3, f)[1:4, 1:4].astype(int).tolist())

def salt_pepper(img, p=0.1, seed=1):
    out = img.copy(); m = np.random.default_rng(seed).random(img.shape)
    out[m < p / 2] = 0; out[m > 1 - p / 2] = 255
    return out

img = cv2.imread('images/peppers_gray.tif', 0)
noisy = salt_pepper(img, 0.1)
med3, med5, mean3 = cv2.medianBlur(noisy, 3), cv2.medianBlur(noisy, 5), cv2.blur(noisy, (3, 3))
psnr = lambda a, b: 10 * np.log10(255 ** 2 / np.mean((a.astype(float) - b) ** 2))
print('PSNR: المشوشة %.1f dB، المتوسط %.1f dB، الوسيط %.1f dB' % (psnr(img, noisy), psnr(img, mean3), psnr(img, med3)))
for i, (im, t) in enumerate([(noisy, 'ملح وفلفل 10%'), (mean3, 'المتوسط 3×3'), (med3, 'الوسيط 3×3'), (med5, 'الوسيط 5×5')]):
    plt.subplot(1, 4, i + 1); plt.imshow(im, cmap='gray'); plt.title(t); plt.axis('off')
plt.show()
