# -*- coding: utf-8 -*-
# البرنامج 10: مرشح التنعيم (المتوسط)
# من كتاب: معالجة الصور الرقمية (الجزء العملي، الفصل الثاني عشر)
# تأليف: أ.د. جميلة حربي سعود، أ.د. أمل حسين عباس، أ.م. ياسمين مكي محي الدين
# قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية

import cv2
import numpy as np
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = ['Arial', 'Noto Sans Arabic', 'DejaVu Sans']   # خط يدعم العربية

def convolve(image, kernel):
    """الترشيح المكاني بالمعادلة (6-1)؛ تبقى بكسلات الحافة دون معالجة."""
    k = kernel.shape[0] // 2
    f = image.astype(float); out = np.zeros_like(f)
    for r in range(k, f.shape[0] - k):
        for c in range(k, f.shape[1] - k):
            out[r, c] = np.sum(f[r - k:r + k + 1, c - k:c + k + 1] * kernel)
    return out

mean3 = np.ones((3, 3)) / 9                        # المعادلة (6-2)
sub = np.array([[4, 2, 4, 1, 2], [6, 3, 5, 0, 4], [8, 5, 1, 2, 5], [5, 3, 3, 1, 7], [7, 4, 2, 0, 3]])
print('مرشح المتوسط على مثال 5×5 (البكسلات الداخلية):')
print(np.round(convolve(sub, mean3)[1:4, 1:4], 2))

img = cv2.imread('images/peppers_gray.tif', 0)
noisy = np.clip(img + np.random.default_rng(0).normal(0, 20, img.shape), 0, 255).astype(np.uint8)
out3 = cv2.blur(noisy, (3, 3)); out7 = cv2.blur(noisy, (7, 7))
gauss = cv2.GaussianBlur(noisy, (7, 7), 1.5)
for i, (im, t) in enumerate([(noisy, 'ضوضاء غاوسية'), (out3, 'المتوسط 3×3'), (out7, 'المتوسط 7×7'), (gauss, 'غاوس 7×7، σ=1.5')]):
    plt.subplot(1, 4, i + 1); plt.imshow(im, cmap='gray'); plt.title(t); plt.axis('off')
plt.show()
