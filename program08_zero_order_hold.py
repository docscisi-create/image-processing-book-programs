# -*- coding: utf-8 -*-
# البرنامج 8: تكبير الصورة بالاحتفاظ من الرتبة الصفرية
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

def zero_order_hold(image, k=2):
    """تكرار كل عمود k مرة ثم كل صف k مرة (المعادلة 8-1)."""
    wide = np.repeat(image, k, axis=1)       # تكبير أفقي
    return np.repeat(wide, k, axis=0)        # تكبير عمودي

x = np.array([[8, 4, 8], [4, 8, 4], [8, 2, 8]])
print('التكبير بالرتبة الصفرية لمصفوفة المثال 3×3:')
print(zero_order_hold(x))

img = cv2.imread('images/cameraman.tif', 0)
roi = img[110:174, 230:294]                     # منطقة اهتمام 64×64
z2, z4 = zero_order_hold(roi, 2), zero_order_hold(roi, 4)
print('حجم منطقة الاهتمام:', roi.shape, '← ×2:', z2.shape, '← ×4:', z4.shape)

for i, (im, t) in enumerate([(img, 'الأصل'), (roi, 'منطقة الاهتمام'), (z2, 'الرتبة الصفرية ×2'), (z4, 'الرتبة الصفرية ×4')]):
    plt.subplot(1, 4, i + 1); plt.imshow(im, cmap='gray', interpolation='nearest'); plt.title(t); plt.axis('off')
plt.show()
