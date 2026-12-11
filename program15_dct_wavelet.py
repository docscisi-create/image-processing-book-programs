# -*- coding: utf-8 -*-
# البرنامج 15: التحويل إلى المجال الترددي بتحويل جيب التمام المتقطع وتحويل المويجات
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import pywt
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

img = cv2.imread('images/cameraman.tif', 0).astype(np.float32)

# ---- تحويل جيب التمام: تركيز الطاقة ----
C = cv2.dct(img)
keep = np.zeros_like(C); n = 64
keep[:n, :n] = C[:n, :n]                        # الإبقاء على 64×64 من 512×512 معاملاً (1.6%)
rec = cv2.idct(keep)
energy = np.sum(C[:n, :n] ** 2) / np.sum(C ** 2)
psnr = 10 * np.log10(255 ** 2 / np.mean((img - rec) ** 2))
print('نسبة الطاقة في أول 64×64 معاملاً: %.2f %%' % (100 * energy))
print('PSNR لإعادة البناء: %.1f dB' % psnr)

# ---- تحويل المويجات: تحليل بمستوى واحد بمويجة Haar ----
LL, (LH, HL, HH) = pywt.dwt2(img, 'haar')
print('حجم كل حزمة:', LL.shape)
back = pywt.idwt2((LL, (LH, HL, HH)), 'haar')
print('إعادة البناء التامة من DWT:', np.allclose(back, img, atol=1e-3))

items = [(img, 'الأصل'), (np.log1p(np.abs(C)), 'معاملات DCT (لوغاريتمي)'), (rec, 'إعادة البناء من 1.6%'),
         (LL, 'LL التقريب'), (np.abs(LH), 'LH التفاصيل الأفقية'), (np.abs(HL), 'HL التفاصيل العمودية'), (np.abs(HH), 'HH التفاصيل القطرية')]
for i, (im, t) in enumerate(items):
    plt.subplot(2, 4, i + 1); plt.imshow(im, cmap='gray'); plt.title(t, fontsize=8); plt.axis('off')
plt.show()
