# -*- coding: utf-8 -*-
# البرنامج 2: الصورة الثنائية بتقنية العتبة
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

gray = cv2.imread('images/cameraman.tif', cv2.IMREAD_GRAYSCALE)

# 1) العتبة اليدوية وفق المعادلة (2-3)
T = 128
binary_manual = np.where(gray >= T, 255, 0).astype(np.uint8)

# 2) الشيء نفسه بمكتبة OpenCV (تختبر الشرط > ولذلك نمرر T - 1)
_, binary_cv = cv2.threshold(gray, T - 1, 255, cv2.THRESH_BINARY)

# 3) عتبة تلقائية من المدرج التكراري (طريقة أوتسو)
t_otsu, binary_otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
print('تطابق النتيجة اليدوية مع OpenCV:', np.array_equal(binary_manual, binary_cv))
print('عتبة أوتسو =', t_otsu)

titles = ['الصورة الرمادية', 'ثنائية (T = 128)', f'ثنائية بطريقة أوتسو (T = {t_otsu:.0f})']
for i, im in enumerate([gray, binary_manual, binary_otsu]):
    plt.subplot(1, 3, i + 1); plt.imshow(im, cmap='gray'); plt.title(titles[i]); plt.axis('off')
plt.show()
