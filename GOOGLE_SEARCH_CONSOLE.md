# Google Search Console — إكمال التحقق والفهرسة

**عنوان الموقع:** https://osama572-atifi.github.io/mira-arabic-poetry/

## قبل البدء
يجب أن يكون موقع GitHub Pages منشورًا ويعمل على الرابط أعلاه. لا يمكن التحقق من ملكية موقع غير منشور بعد.

## إضافة الخاصية
1. افتح https://search.google.com/search-console/ وسجل الدخول إلى حساب Google الذي سيملك خاصية الموقع.
2. اختر إضافة خاصية (Add property).
3. اختر URL prefix، وليس Domain، لأن الموقع مستضاف على نطاق `github.io` ومسار مستودع.
4. أدخل الرابط كاملًا كما هو مكتوب في الأعلى، مع https والشرطة المائلة الأخيرة.
5. اختر HTML tag للتحقق.
6. انسخ قيمة `content` من وسم meta الذي تعرضه Google، وأرسل القيمة فقط. ستُضاف إلى `<head>` في `index.html` ثم تُنشر.
7. عد إلى Search Console واضغط Verify.

## إرسال Sitemap
بعد نجاح التحقق، افتح Sitemaps وأرسل: `sitemap.xml`

## طلب الفهرسة
استخدم URL Inspection للصفحة الرئيسية وصفحات المعلقات والملفات النقدية المهمة، ثم Request indexing. لا ترسل عشرات الطلبات المكررة للعنوان نفسه.

## التوقعات الواقعية
وجود Sitemap وملف robots.txt وعناوين canonical يجعل الموقع أسهل اكتشافًا، لكنه لا يضمن الفهرسة أو ترتيب النتائج. Google توضح أن الزحف والفهرسة يعتمدان على عوامل متعددة ولا يمكن ضمان موعدهما أو حدوثهما لكل عنوان.

## الروابط الرسمية
- Search Console: https://search.google.com/search-console/
- إضافة خاصية: https://support.google.com/webmasters/answer/34592
- إرشادات الفهرسة: https://developers.google.com/search/help/crawling-index-faq
