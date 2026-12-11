# -*- coding: utf-8 -*-
# البرنامج 1: قراءة الصور وحفظها وعرض خصائصها
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
from PIL import Image

path = 'images/peppers_gray.tif'
img = cv2.imread(path)                 # تقرأ OpenCV الصور الملونة بترتيب القنوات BGR
h, w, ch = img.shape
print('خصائص الصورة:')
print('الارتفاع      :', h, 'بكسل')
print('العرض        :', w, 'بكسل')
print('عدد القنوات   :', ch)
print('نوع البيانات  :', img.dtype, '| عدد البتات لكل بكسل =', 8 * ch)
dpi = Image.open(path).info.get('dpi', (72, 72))  # الدقة مخزنة في ترويسة الملف
print('الدقة الأفقية :', round(float(dpi[0])), 'dpi')
print('الدقة العمودية:', round(float(dpi[1])), 'dpi')
print('الحجم الخام   :', h * w * ch, 'بايت =', h * w * ch / 1024, 'كيلوبايت')

cv2.imwrite('saved_peppers_gray.png', img)    # الحفظ بصيغة أخرى
print('حُفظت الصورة بنجاح في الملف saved_peppers_gray.png')
