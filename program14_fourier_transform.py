# -*- coding: utf-8 -*-
# البرنامج 14: التحويل إلى المجال الترددي بتحويل فورييه المتقطع والترشيح الترددي
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

f = np.array([[1, 2], [3, 4]])
print('التحويل الثنائي للمصفوفة [[1,2],[3,4]]:', np.fft.fft2(f).real.astype(int).tolist())
print('التحويل الأحادي للمتتالية [1,2,4,4]:', np.round(np.fft.fft([1, 2, 4, 4]), 2).tolist())

img = cv2.imread('images/peppers_gray.tif', 0).astype(float)
F = np.fft.fftshift(np.fft.fft2(img))            # الطيف المتوسَّط، المعادلة (9-15)
spectrum = np.log1p(np.abs(F))                   # المقياس اللوغاريتمي للعرض

P, Q = img.shape
u, v = np.meshgrid(np.arange(Q) - Q / 2, np.arange(P) - P / 2)
D = np.sqrt(u ** 2 + v ** 2)                     # المعادلة (10-6)
D0 = 30
H_lp = np.exp(-D ** 2 / (2 * D0 ** 2))           # غاوس للتمرير المنخفض، المعادلة (10-9)
H_hp = 1 - H_lp                                  # غاوس للتمرير العالي، المعادلة (11-4)

def apply(H):
    return np.real(np.fft.ifft2(np.fft.ifftshift(H * F)))

low, high = apply(H_lp), apply(H_hp)
print('الحد المستمر F(0,0)/MN =', round(np.abs(np.fft.fft2(img)[0, 0]) / img.size, 2), '| متوسط الصورة =', round(img.mean(), 2))
for i, (im, t) in enumerate([(img, 'الأصل'), (spectrum, 'الطيف log|F(u,v)|'), (H_lp, 'مرشح غاوس D0=30'), (low, 'نتيجة التمرير المنخفض'), (np.abs(high), 'نتيجة التمرير العالي')]):
    plt.subplot(1, 5, i + 1); plt.imshow(im, cmap='gray'); plt.title(t, fontsize=8); plt.axis('off')
plt.show()
