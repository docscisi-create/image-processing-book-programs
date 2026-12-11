# -*- coding: utf-8 -*-
# البرنامج 13: اكتشاف الحواف وتوضيح الصورة بمرشح لابلاس
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

L4 = np.array([[0, -1, 0], [-1, 4, -1], [0, -1, 0]], float)
L8 = np.array([[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]], float)

test = np.array([[0] * 5, [0] * 5, [20] * 5, [20] * 5, [20] * 5], float)
print('L4 * I =', cv2.filter2D(test, -1, L4)[1:4, 1:4].astype(int).tolist())
print('L8 * I =', cv2.filter2D(test, -1, L8)[1:4, 1:4].astype(int).tolist())

img = cv2.imread('images/cameraman.tif', 0).astype(float)
lap4 = cv2.filter2D(img, -1, L4)
lap8 = cv2.filter2D(img, -1, L8)
sharp = np.clip(img + lap4, 0, 255)      # المعادلة (6-10)، c = +1 لأن مركز L4 موجب
log = cv2.Laplacian(cv2.GaussianBlur(img, (5, 5), 1), cv2.CV_64F)   # لابلاس الغاوسي

for i, (im, t) in enumerate([(img, 'الأصل'), (np.abs(lap4), 'استجابة L4'), (np.abs(lap8), 'استجابة L8'), (np.abs(log), 'لابلاس الغاوسي'), (sharp, 'الصورة الموضّحة')]):
    plt.subplot(1, 5, i + 1); plt.imshow(im, cmap='gray', vmin=0, vmax=255 if i in (0, 4) else None); plt.title(t, fontsize=8); plt.axis('off')
plt.show()
