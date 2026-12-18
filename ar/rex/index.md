# rex

[rex](https://rex.debridmediamanager.com/ar/) هو خادم وسائط لتطبيقات Plex الرسمية. يخبر المصدرُ rex بما في مكتبتك، ويقدّم الملفات عندما تضغط "تشغيل". rex مجاني للاستخدام الشخصي. [الكود المصدري](https://github.com/debridmediamanager/rex) متاح للعموم بموجب رخصة PolyForm Noncommercial.

[اقرأ الأسئلة الشائعة](faq.md) قبل التثبيت، أو اطّلع على [شكل مكتبة debrid في تطبيق Plex على التلفاز](debrid-plex-tv.md).

## اختر مصدراً {#sources}

rex يعمل على Linux وmacOS وWindows. اختر الدليل الذي يناسب المصدر الذي يوفّر مكتبتك.

- [إضافات المجتمع](community-addons.md) تجلب قنوات IPTV والملفات المحلية وفيديوهات الويب.
- [تطبيقك الخاص](any-source.md) يرسل تفاصيل المكتبة عبر واجهة feed API ويقدّم الملفات عبر HTTP.
- [إضافات Stremio](stremio.md) توفّر الكتالوجات والبثوث عبر rex-stremio.
- [zurg](with-zurg.md) يوفّر مكتبة debrid أو Usenet.

تشغّل Docker على Linux؟ يتضمن دليلا [تطبيقك الخاص](any-source.md#run-rex-in-docker) و[zurg](with-zurg.md#run-rex-in-docker) أمثلة Compose.

## تشغيل rex على Android {#run-rex-on-android}

- [rex لنظام Android](android.md) يشغّل rex وملحقاته على الهاتف أو الجهاز اللوحي أو صندوق تلفاز.
- [zurg+rex لنظام Android وGoogle TV](../zurg/guides/android.md) يربط مكتبات debrid ومكتبات Usenet للرعاة.

## نقل مكتبتك أو توسيعها {#move-or-expand-your-library}

- [الانتقال من Plex إلى rex](from-plex.md) و[نقل سجل المشاهدة الخاص بك](import-watched.md)
- [إضافة البث المباشر للتلفاز ودليل القنوات](live-tv.md)
- [إضافة الموسيقى لتطبيقات Plexamp وPlex](music.md)
- [إنشاء المجموعات وشارات الملصقات باستخدام Kometa](kometa.md)

## المشاركة والتشغيل {#share-and-play}

- [مشاركة rex مع العائلة والأصدقاء](sharing.md)
- [السماح للتطبيقات بالتنزيل مباشرة من مزوّدك](direct-download.md)

## إنشاء إضافة {#build-an-addon}

[تعرّف على طريقة عمل إضافات rex](addons.md)، ثم ابنِ واحدة بلغة Python.

- [دليل مقاطع الفيديو المنزلية](addon-home-videos.md)
- [دليل الموسيقى](addon-music.md)
- [دليل IPTV](addon-iptv.md)

[أضف الترجمات والمحتوى الإضافي والفصول والمجموعات وقوائم التشغيل](addon-more.md) إلى إضافتك.
