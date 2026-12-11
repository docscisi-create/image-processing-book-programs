# -*- coding: utf-8 -*-
# البرنامج 7: الجبر الصوري: العمليات الحسابية والمنطقية والدوران
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

a = cv2.imread('images/peppers_gray.tif', 0)
b = cv2.resize(cv2.imread('images/cameraman.tif', 0), a.shape[::-1])   # يجب أن تكون الصورتان بالحجم نفسه

add  = cv2.add(a, b)                      # جمع مع القص عند 255
sub  = cv2.subtract(a, b)                 # القيم السالبة تُقص إلى 0
mul  = cv2.multiply(a, 1.5)               # أكثر سطوعاً
div  = cv2.divide(a, 2)                   # أكثر عتمة
mask = np.zeros_like(a); mask[120:400, 140:380] = 255
AND  = cv2.bitwise_and(a, mask)
OR   = cv2.bitwise_or(a, 255 - mask)
NOT  = cv2.bitwise_not(a)
M    = cv2.getRotationMatrix2D((a.shape[1] / 2, a.shape[0] / 2), 45, 1.0)
rot  = cv2.warpAffine(a, M, a.shape[::-1])

x, y = np.array([[200]], np.uint8), np.array([[100]], np.uint8)
print('الالتفاف في uint8: 200 + 100 =', (x + y)[0, 0], '| مع cv2.add:', cv2.add(x, y)[0, 0])
print('NOT 77 =', cv2.bitwise_not(np.uint8([77]))[0], ' 77 AND 240 =', 77 & 240, ' 77 OR 240 =', 77 | 240)

imgs = [a, b, add, sub, mul, div, AND, OR, NOT, rot]
names = ['A', 'B', 'A + B', 'A − B', 'A × 1.5', 'A ÷ 2', 'A AND القناع', 'A OR القناع', 'NOT A', 'تدوير 45°']
for i in range(10):
    plt.subplot(2, 5, i + 1); plt.imshow(imgs[i], cmap='gray', vmin=0, vmax=255); plt.title(names[i]); plt.axis('off')
plt.show()
