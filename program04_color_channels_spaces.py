# -*- coding: utf-8 -*-
# البرنامج 4: فصل قنوات الصورة الملونة والتحويل بين فضاءات الألوان
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

def separate_rgb(image):
    """فصل الصورة الملونة إلى حزمها الثلاث."""
    return image[:, :, 0], image[:, :, 1], image[:, :, 2]

rgb = cv2.cvtColor(cv2.imread('images/mandril_color.tif'), cv2.COLOR_BGR2RGB)
red, green, blue = separate_rgb(rgb)
hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)   # H في المدى [0,179] وS وV في المدى [0,255]
hls = cv2.cvtColor(rgb, cv2.COLOR_RGB2HLS)

r, c = 350, 256                      # بكسل على الأنف الأحمر
print('قيمة RGB للبكسل (350,256):', rgb[r, c])
print('قيمة HSV للبكسل (350,256):', hsv[r, c], '← التدرج بالدرجات =', 2 * int(hsv[r, c][0]))
print('قيمة HLS للبكسل (350,256):', hls[r, c])

images = [rgb, red, green, blue, hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2], hls[:, :, 1]]
titles = ['الصورة RGB', 'الأحمر', 'الأخضر', 'الأزرق', 'التدرج اللوني', 'التشبع', 'القيمة (HSV)', 'الإضاءة (HLS)']
for i in range(8):
    plt.subplot(2, 4, i + 1); plt.imshow(images[i], cmap='gray'); plt.title(titles[i]); plt.axis('off')
plt.show()
