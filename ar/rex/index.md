# rex

[rex](https://rex.debridmediamanager.com/ar/) هو خادم وسائط للتطبيقات الرسمية لـ Plex، ولا يملك أي ملفات. يخبره مصدر بما هو موجود في مكتبتك، ويقدّم كل ملف. يبث rex الملف عندما تضغط على زر التشغيل. rex مجاني للاستخدام الشخصي. [الكود المصدري](https://github.com/debridmediamanager/rex) له متاح للعموم بموجب ترخيص PolyForm Noncommercial. يعمل على Linux وmacOS وWindows، وكصورة Docker لنظام Linux باسم `ghcr.io/debridmediamanager/rex:nightly` ([مع تطبيقك الخاص](any-source.md#run-rex-in-docker)، [مع zurg](with-zurg.md#run-rex-in-docker)).

- [rex لأندرويد](android.md) يشغّل rex وإضافاته على هاتف أو جهاز لوحي أو صندوق تلفاز، من دون حاجة إلى حاسوب. وهو مجاني. للداعمين، [zurg+rex](../zurg/guides/android.md)، وهو خادم Plex على هاتفك، يربط أيضاً مكتبتك من debrid وUsenet بـ rex
- [أسئلة حول rex](faq.md) يجيب عن الأمور التي يجب معرفتها قبل التثبيت
- [rex مع تطبيقك الخاص](any-source.md) يهيّئ مصدراً يقدّم الملفات عبر HTTP ويتحدث واجهة feed API الخاصة بـ rex
- [rex مع إضافات Stremio](stremio.md) يملأ rex عبر rex-stremio. وهو مجاني ولا يحتاج إلى داعمية
- [rex مع zurg](with-zurg.md) يملأ rex من حساب debrid أو من Usenet عبر zurg
- [مكتبة Debrid في Plex على تلفازك](debrid-plex-tv.md) يجيب عن كيفية عرض rex لمكتبة debrid في كل تطبيقات Plex من دون وجود خادم Plex يحتفظ بالملفات
- [البث المباشر مع rex](live-tv.md) يضيف القنوات المباشرة ودليل البرامج عبر rex-live-sports
- [الموسيقى مع rex](music.md) يضيف مكتبة موسيقى لـ Plexamp وتطبيقات Plex المدعومة
- [الانتقال من Plex إلى rex](from-plex.md) يشغّل rex بجانب Plex أو بدلاً منه
- [مشاركة rex مع العائلة والأصدقاء](sharing.md) يدعو الأشخاص الذين تشاهد معهم
- [بناء إضافات rex](addons.md) يُدخل مقاطع الفيديو المنزلية والتسجيلات أو كتالوجات Stremio إلى rex
- [دروس الإضافات](addon-home-videos.md) يبني إضافات كاملة للفيديو المنزلي والموسيقى وIPTV في ملف Python واحد
- [المزيد من إضافتك](addon-more.md) يضيف الترجمات والملحقات والفصول والمجموعات وقوائم التشغيل والمزيد
- [نقل سجل المشاهدة](import-watched.md) ينسخ حالة المشاهدة والتقييمات ونقاط الاستئناف من Plex
- [Kometa مع rex](kometa.md) يبني المجموعات وشارات الملصقات على مكتبات rex
- [التطبيقات تنزّل من مزودك](direct-download.md) يتيح لتطبيقات Plex التنزيل من رابط المصدر، فلا يحمل جهاز rex أي فيلم
