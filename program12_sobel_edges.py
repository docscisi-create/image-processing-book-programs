# -*- coding: utf-8 -*-
# البرنامج 12: اكتشاف الحواف بمؤثر سوبل
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

S1 = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]], float)    # قناع الصف (الحواف العمودية)
S2 = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]], float)    # قناع العمود (الحواف الأفقية)

def sobel(image):
    f = image.astype(float)
    s1 = cv2.filter2D(f, -1, S1)          # تحسب filter2D الارتباط كما في المعادلة (6-1)
    s2 = cv2.filter2D(f, -1, S2)
    magnitude = np.sqrt(s1 ** 2 + s2 ** 2)          # المعادلة (7-7)
    direction = np.degrees(np.arctan2(s1, s2))      # المعادلة (7-8)
    return s1, s2, magnitude, direction

test = np.array([[20] * 5, [20] * 5, [40] * 5, [40] * 5, [40] * 5])
s1, s2, mag, _ = sobel(test)
print('S1 =', s1[1:4, 1:4].astype(int).tolist())
print('S2 =', s2[1:4, 1:4].astype(int).tolist())
print('المقدار =', mag[1:4, 1:4].astype(int).tolist())

img = cv2.imread('images/house.tif', 0)
s1, s2, mag, ang = sobel(img)
edges = (mag > 100).astype(np.uint8) * 255                     # خريطة الحواف بعد العتبة
for i, (im, t) in enumerate([(img, 'الأصل'), (np.abs(s1), '|S1| حواف عمودية'), (np.abs(s2), '|S2| حواف أفقية'), (mag, 'مقدار الحافة'), (edges, 'المقدار > 100')]):
    plt.subplot(1, 5, i + 1); plt.imshow(im, cmap='gray'); plt.title(t, fontsize=8); plt.axis('off')
plt.show()
