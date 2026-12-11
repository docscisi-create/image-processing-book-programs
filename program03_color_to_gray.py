# -*- coding: utf-8 -*-
# البرنامج 3: تحويل الصورة الملونة إلى رمادية
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

bgr = cv2.imread('images/peppers_color.tif')
rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB).astype(float)
R, G, B = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]

gray_avg = ((R + G + B) / 3).astype(np.uint8)                       # المتوسط البسيط
gray_w   = np.round(0.299 * R + 0.587 * G + 0.114 * B).astype(np.uint8)  # المعادلة (2-7)
gray_cv  = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)                    # دالة OpenCV

print('أكبر فرق بين الموزون وOpenCV  :', np.abs(gray_w.astype(int) - gray_cv).max())
print('متوسط الفرق بين البسيط والموزون:', round(np.abs(gray_avg.astype(int) - gray_w).mean(), 2))

images = [rgb.astype(np.uint8), gray_avg, gray_w, gray_cv]
titles = ['الصورة الملونة', 'المتوسط البسيط', 'المتوسط الموزون', 'دالة OpenCV']
for i in range(4):
    plt.subplot(1, 4, i + 1); plt.imshow(images[i], cmap='gray'); plt.title(titles[i], fontsize=8); plt.axis('off')
plt.show()
