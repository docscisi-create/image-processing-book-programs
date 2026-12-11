<div dir="rtl">

# برامج كتاب معالجة الصور الرقمية بلغة بايثون

البرامج الخمسة عشر للجزء العملي (الفصل الثاني عشر) من كتاب **معالجة الصور الرقمية**.

## المؤلفون

| الاسم | Name |
|---|---|
| أ.د. جميلة حربي سعود | Prof. Dr. Jamila Harbi Saud |
| أ.د. أمل حسين عباس | Prof. Dr. Amel Hussein Abbas |
| أ.م. ياسمين مكي محي الدين | Asst. Prof. Yasmin Makki Mohialden |

قسم علوم الحاسوب، كلية العلوم، الجامعة المستنصرية، بغداد، العراق.

لكل برنامج صورة متحركة (GIF) تعرض خطوات تنفيذه: أمر التشغيل، ثم المخرجات النصية سطراً سطراً، ثم ظهور نتائج المعالجة واحدةً بعد الأخرى.

## التشغيل

```bash
git clone https://github.com/docscisi-create/image-processing-book-programs.git
cd image-processing-book-programs
pip install -r requirements.txt
python program02_thresholding.py
```

تفترض البرامج وجود المجلد `images` بجوار ملفات البرامج، وهو مرفق في المستودع. ويمكن تشغيلها أيضاً على Google Colab بعد رفع المجلد.
تعرض Matplotlib (الإصدار 3.11 فأحدث) العناوين العربية بصورة صحيحة، ويلزم خط يدعم العربية مثل Arial في Windows أو Noto Sans Arabic في Linux.

## قائمة البرامج

| # | البرنامج | الملف |
|---|---|---|
| 1 | [قراءة الصور وحفظها وعرض خصائصها](#program-1) | [`program01_read_save_properties.py`](program01_read_save_properties.py) |
| 2 | [الصورة الثنائية بتقنية العتبة](#program-2) | [`program02_thresholding.py`](program02_thresholding.py) |
| 3 | [تحويل الصورة الملونة إلى رمادية](#program-3) | [`program03_color_to_gray.py`](program03_color_to_gray.py) |
| 4 | [فصل قنوات الصورة الملونة والتحويل بين فضاءات الألوان](#program-4) | [`program04_color_channels_spaces.py`](program04_color_channels_spaces.py) |
| 5 | [العلاقات بين البكسلات: الجوار والاتصالية](#program-5) | [`program05_pixel_relationships.py`](program05_pixel_relationships.py) |
| 6 | [المدرج التكراري](#program-6) | [`program06_histogram.py`](program06_histogram.py) |
| 7 | [الجبر الصوري: العمليات الحسابية والمنطقية والدوران](#program-7) | [`program07_image_algebra.py`](program07_image_algebra.py) |
| 8 | [تكبير الصورة بالاحتفاظ من الرتبة الصفرية](#program-8) | [`program08_zero_order_hold.py`](program08_zero_order_hold.py) |
| 9 | [تكبير الصورة بالاحتفاظ من الرتبة الأولى](#program-9) | [`program09_first_order_hold.py`](program09_first_order_hold.py) |
| 10 | [مرشح التنعيم (المتوسط)](#program-10) | [`program10_mean_filter.py`](program10_mean_filter.py) |
| 11 | [مرشح إزالة الضوضاء (الوسيط)](#program-11) | [`program11_median_filter.py`](program11_median_filter.py) |
| 12 | [اكتشاف الحواف بمؤثر سوبل](#program-12) | [`program12_sobel_edges.py`](program12_sobel_edges.py) |
| 13 | [اكتشاف الحواف وتوضيح الصورة بمرشح لابلاس](#program-13) | [`program13_laplacian.py`](program13_laplacian.py) |
| 14 | [التحويل إلى المجال الترددي بتحويل فورييه المتقطع والترشيح الترددي](#program-14) | [`program14_fourier_transform.py`](program14_fourier_transform.py) |
| 15 | [التحويل إلى المجال الترددي بتحويل جيب التمام المتقطع وتحويل المويجات](#program-15) | [`program15_dct_wavelet.py`](program15_dct_wavelet.py) |

## الصور المستخدمة

| الملف | الوصف | البرامج |
|---|---|---|
| `images/peppers_gray.tif` | صورة الفلفل الرمادية 512×512 | 1، 7، 10، 11، 14 |
| `images/cameraman.tif` | صورة cameraman الرمادية 512×512 | 2، 5، 7، 8، 9، 13، 15 |
| `images/peppers_color.tif` | صورة الفلفل الملونة 512×512 | 3، 6 |
| `images/mandril_color.tif` | صورة mandril الملونة 512×512 | 4 |
| `images/pirate.tif` | صورة pirate الرمادية 512×512 | 6 |
| `images/house.tif` | صورة house الرمادية 512×512 | 12 |

## خطوات التنفيذ

<a id="program-1"></a>
### البرنامج 1: قراءة الصور وحفظها وعرض خصائصها

```bash
python program01_read_save_properties.py
```

![خطوات تنفيذ البرنامج 1](gifs/program01_read_save_properties.gif)

<a id="program-2"></a>
### البرنامج 2: الصورة الثنائية بتقنية العتبة

```bash
python program02_thresholding.py
```

![خطوات تنفيذ البرنامج 2](gifs/program02_thresholding.gif)

<a id="program-3"></a>
### البرنامج 3: تحويل الصورة الملونة إلى رمادية

```bash
python program03_color_to_gray.py
```

![خطوات تنفيذ البرنامج 3](gifs/program03_color_to_gray.gif)

<a id="program-4"></a>
### البرنامج 4: فصل قنوات الصورة الملونة والتحويل بين فضاءات الألوان

```bash
python program04_color_channels_spaces.py
```

![خطوات تنفيذ البرنامج 4](gifs/program04_color_channels_spaces.gif)

<a id="program-5"></a>
### البرنامج 5: العلاقات بين البكسلات: الجوار والاتصالية

```bash
python program05_pixel_relationships.py
```

![خطوات تنفيذ البرنامج 5](gifs/program05_pixel_relationships.gif)

<a id="program-6"></a>
### البرنامج 6: المدرج التكراري

```bash
python program06_histogram.py
```

![خطوات تنفيذ البرنامج 6](gifs/program06_histogram.gif)

<a id="program-7"></a>
### البرنامج 7: الجبر الصوري: العمليات الحسابية والمنطقية والدوران

```bash
python program07_image_algebra.py
```

![خطوات تنفيذ البرنامج 7](gifs/program07_image_algebra.gif)

<a id="program-8"></a>
### البرنامج 8: تكبير الصورة بالاحتفاظ من الرتبة الصفرية

```bash
python program08_zero_order_hold.py
```

![خطوات تنفيذ البرنامج 8](gifs/program08_zero_order_hold.gif)

<a id="program-9"></a>
### البرنامج 9: تكبير الصورة بالاحتفاظ من الرتبة الأولى

```bash
python program09_first_order_hold.py
```

![خطوات تنفيذ البرنامج 9](gifs/program09_first_order_hold.gif)

<a id="program-10"></a>
### البرنامج 10: مرشح التنعيم (المتوسط)

```bash
python program10_mean_filter.py
```

![خطوات تنفيذ البرنامج 10](gifs/program10_mean_filter.gif)

<a id="program-11"></a>
### البرنامج 11: مرشح إزالة الضوضاء (الوسيط)

```bash
python program11_median_filter.py
```

![خطوات تنفيذ البرنامج 11](gifs/program11_median_filter.gif)

<a id="program-12"></a>
### البرنامج 12: اكتشاف الحواف بمؤثر سوبل

```bash
python program12_sobel_edges.py
```

![خطوات تنفيذ البرنامج 12](gifs/program12_sobel_edges.gif)

<a id="program-13"></a>
### البرنامج 13: اكتشاف الحواف وتوضيح الصورة بمرشح لابلاس

```bash
python program13_laplacian.py
```

![خطوات تنفيذ البرنامج 13](gifs/program13_laplacian.gif)

<a id="program-14"></a>
### البرنامج 14: التحويل إلى المجال الترددي بتحويل فورييه المتقطع والترشيح الترددي

```bash
python program14_fourier_transform.py
```

![خطوات تنفيذ البرنامج 14](gifs/program14_fourier_transform.gif)

<a id="program-15"></a>
### البرنامج 15: التحويل إلى المجال الترددي بتحويل جيب التمام المتقطع وتحويل المويجات

```bash
python program15_dct_wavelet.py
```

![خطوات تنفيذ البرنامج 15](gifs/program15_dct_wavelet.gif)

## إعادة توليد الصور المتحركة

```bash
python tools/make_gifs.py          # جميع البرامج
python tools/make_gifs.py 7 14     # برامج محددة
```

</div>
