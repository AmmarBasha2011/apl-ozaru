Last updated: 2026-12-13

# مكتبة ozaru للغة APL

مكتبة ozaru للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ozaru`.

## التثبيت

```
عمار مكتبة تحميل ozaru
```

أو من داخل مشروعك:

```apl
استورد ozaru
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ozaru`، فلازم تكون متسطبة:

```
pip install ozaru
```

## الكلمات اللي بتضيفها

**124 عنصراً عربياً** (الدوال: 124، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وزارو_اتاتشمينت` | `ozaru.Attachment` | دالة |
| `وزارو_اتاتشمينت_ساف` | `ozaru.Attachment.save` | دالة |
| `وزارو_انوتاتيون` | `ozaru.Annotation` | دالة |
| `وزارو_باج` | `ozaru.Page` | دالة |
| `وزارو_باج_ريندير` | `ozaru.Page.render` | دالة |
| `وزارو_باج_سيرتش` | `ozaru.Page.search` | دالة |
| `وزارو_باج_معلومات` | `ozaru.PageInfo` | دالة |
| `وزارو_باج_وارنينج` | `ozaru.PageWarning` | دالة |
| `وزارو_باسورد_خطأ` | `ozaru.PasswordError` | دالة |
| `وزارو_بلوك` | `ozaru.Block` | دالة |
| `وزارو_بوكمارك` | `ozaru.Bookmark` | دالة |
| `وزارو_تابل` | `ozaru.Table` | دالة |
| `وزارو_تاج` | `ozaru.Tag` | دالة |
| `وزارو_دوكومينت` | `ozaru.Document` | دالة |
| `وزارو_دوكومينت_أدرج_باجيس` | `ozaru.Document.insert_pages` | دالة |
| `وزارو_دوكومينت_أضف_اتاتشمينت` | `ozaru.Document.add_attachment` | دالة |
| `وزارو_دوكومينت_أضف_بلانك_باج` | `ozaru.Document.add_blank_page` | دالة |
| `وزارو_دوكومينت_أضف_فاليداتيون_بيانات` | `ozaru.Document.add_validation_data` | دالة |
| `وزارو_دوكومينت_أضف_فيلدس` | `ozaru.Document.add_fields` | دالة |
| `وزارو_دوكومينت_أضف_واتيرمارك` | `ozaru.Document.add_watermark` | دالة |
| `وزارو_دوكومينت_إلى_ماركدون` | `ozaru.Document.to_markdown` | دالة |
| `وزارو_دوكومينت_احذف_اتاتشمينت` | `ozaru.Document.remove_attachment` | دالة |
| `وزارو_دوكومينت_احذف_انوتاتيونس` | `ozaru.Document.delete_annotations` | دالة |
| `وزارو_دوكومينت_احذف_باجيس` | `ozaru.Document.delete_pages` | دالة |
| `وزارو_دوكومينت_انوتات` | `ozaru.Document.annotate` | دالة |
| `وزارو_دوكومينت_تيميستامب` | `ozaru.Document.timestamp` | دالة |
| `وزارو_دوكومينت_جد_تابليس` | `ozaru.Document.find_tables` | دالة |
| `وزارو_دوكومينت_حدّث_انوتاتيونس` | `ozaru.Document.update_annotations` | دالة |
| `وزارو_دوكومينت_دراو` | `ozaru.Document.draw` | دالة |
| `وزارو_دوكومينت_دوّر` | `ozaru.Document.rotate` | دالة |
| `وزارو_دوكومينت_ريبلاك_باجيس` | `ozaru.Document.replace_pages` | دالة |
| `وزارو_دوكومينت_ريندير` | `ozaru.Document.render` | دالة |
| `وزارو_دوكومينت_ريندير_باجيس` | `ozaru.Document.render_pages` | دالة |
| `وزارو_دوكومينت_ساف` | `ozaru.Document.save` | دالة |
| `وزارو_دوكومينت_سطّح_انوتاتيونس` | `ozaru.Document.flatten_annotations` | دالة |
| `وزارو_دوكومينت_سطّح_فورم` | `ozaru.Document.flatten_form` | دالة |
| `وزارو_دوكومينت_سيجن` | `ozaru.Document.sign` | دالة |
| `وزارو_دوكومينت_سيرتش` | `ozaru.Document.search` | دالة |
| `وزارو_دوكومينت_ضبط_باج_لابيلس` | `ozaru.Document.set_page_labels` | دالة |
| `وزارو_دوكومينت_ضبط_بوكماركس` | `ozaru.Document.set_bookmarks` | دالة |
| `وزارو_دوكومينت_ضبط_تاجس` | `ozaru.Document.set_tags` | دالة |
| `وزارو_دوكومينت_ضبط_ليرس` | `ozaru.Document.set_layers` | دالة |
| `وزارو_دوكومينت_ضبط_ميتاداتا` | `ozaru.Document.set_metadata` | دالة |
| `وزارو_دوكومينت_فيريفي_سيجناتوريس` | `ozaru.Document.verify_signatures` | دالة |
| `وزارو_دوكومينت_فيل_فورم` | `ozaru.Document.fill_form` | دالة |
| `وزارو_دوكومينت_قسّم` | `ozaru.Document.split` | دالة |
| `وزارو_دوكومينت_كروب` | `ozaru.Document.crop` | دالة |
| `وزارو_دوكومينت_موف_باجيس` | `ozaru.Document.move_pages` | دالة |
| `وزارو_دوكومينت_يكستراكت_باجيس` | `ozaru.Document.extract_pages` | دالة |
| `وزارو_دوكومينت_ينكريبت` | `ozaru.Document.encrypt` | دالة |
| `وزارو_سبان` | `ozaru.Span` | دالة |
| `وزارو_سيجناتور` | `ozaru.Signature` | دالة |
| `وزارو_سيجناتور_تشيك` | `ozaru.SignatureCheck` | دالة |
| `وزارو_سيرتيفيكات` | `ozaru.Certificate` | دالة |
| `وزارو_طابق` | `ozaru.Match` | دالة |
| `وزارو_فورم_فيلد` | `ozaru.FormField` | دالة |
| `وزارو_كلمة` | `ozaru.Word` | دالة |
| `وزارو_لير` | `ozaru.Layer` | دالة |
| `وزارو_ميتاداتا` | `ozaru.Metadata` | دالة |
| `وزارو_ناميد_ديستيناتيون` | `ozaru.NamedDestination` | دالة |
| `وزارو_وزارو_أدرج_باجيس` | `ozaru.ozaru.insert_pages` | دالة |
| `وزارو_وزارو_أضف_اتاتشمينت` | `ozaru.ozaru.add_attachment` | دالة |
| `وزارو_وزارو_أضف_بلانك_باج` | `ozaru.ozaru.add_blank_page` | دالة |
| `وزارو_وزارو_أضف_فاليداتيون_بيانات` | `ozaru.ozaru.add_validation_data` | دالة |
| `وزارو_وزارو_أضف_فيلدس` | `ozaru.ozaru.add_fields` | دالة |
| `وزارو_وزارو_أضف_واتيرمارك` | `ozaru.ozaru.add_watermark` | دالة |
| `وزارو_وزارو_إلى_ماركدون` | `ozaru.ozaru.to_markdown` | دالة |
| `وزارو_وزارو_اتاتشمينتس` | `ozaru.ozaru.attachments` | دالة |
| `وزارو_وزارو_احذف_اتاتشمينت` | `ozaru.ozaru.remove_attachment` | دالة |
| `وزارو_وزارو_احذف_انوتاتيونس` | `ozaru.ozaru.delete_annotations` | دالة |
| `وزارو_وزارو_احذف_باجيس` | `ozaru.ozaru.delete_pages` | دالة |
| `وزارو_وزارو_افتح` | `ozaru.ozaru.open` | دالة |
| `وزارو_وزارو_انوتات` | `ozaru.ozaru.annotate` | دالة |
| `وزارو_وزارو_انوتاتيونس` | `ozaru.ozaru.annotations` | دالة |
| `وزارو_وزارو_باج_عدد` | `ozaru.ozaru.page_count` | دالة |
| `وزارو_وزارو_باج_لابيلس` | `ozaru.ozaru.page_labels` | دالة |
| `وزارو_وزارو_باج_معلومات` | `ozaru.ozaru.page_info` | دالة |
| `وزارو_وزارو_بوكماركس` | `ozaru.ozaru.bookmarks` | دالة |
| `وزارو_وزارو_بيرميسيونس` | `ozaru.ozaru.permissions` | دالة |
| `وزارو_وزارو_تاجس` | `ozaru.ozaru.tags` | دالة |
| `وزارو_وزارو_تيميستامب` | `ozaru.ozaru.timestamp` | دالة |
| `وزارو_وزارو_حدّث_انوتاتيونس` | `ozaru.ozaru.update_annotations` | دالة |
| `وزارو_وزارو_دراو` | `ozaru.ozaru.draw` | دالة |
| `وزارو_وزارو_دوّر` | `ozaru.ozaru.rotate` | دالة |
| `وزارو_وزارو_ديف_باج` | `ozaru.ozaru.diff_page` | دالة |
| `وزارو_وزارو_ريبلاك_باجيس` | `ozaru.ozaru.replace_pages` | دالة |
| `وزارو_وزارو_ريندير_باج` | `ozaru.ozaru.render_page` | دالة |
| `وزارو_وزارو_ريندير_باجيس` | `ozaru.ozaru.render_pages` | دالة |
| `وزارو_وزارو_سطّح_انوتاتيونس` | `ozaru.ozaru.flatten_annotations` | دالة |
| `وزارو_وزارو_سطّح_فورم` | `ozaru.ozaru.flatten_form` | دالة |
| `وزارو_وزارو_سيجن` | `ozaru.ozaru.sign` | دالة |
| `وزارو_وزارو_سيجناتوريس` | `ozaru.ozaru.signatures` | دالة |
| `وزارو_وزارو_سيرتش` | `ozaru.ozaru.search` | دالة |
| `وزارو_وزارو_ضبط_باج_لابيلس` | `ozaru.ozaru.set_page_labels` | دالة |
| `وزارو_وزارو_ضبط_بوكماركس` | `ozaru.ozaru.set_bookmarks` | دالة |
| `وزارو_وزارو_ضبط_تاجس` | `ozaru.ozaru.set_tags` | دالة |
| `وزارو_وزارو_ضبط_ليرس` | `ozaru.ozaru.set_layers` | دالة |
| `وزارو_وزارو_ضبط_ليميتس` | `ozaru.ozaru.set_limits` | دالة |
| `وزارو_وزارو_ضبط_ميتاداتا` | `ozaru.ozaru.set_metadata` | دالة |
| `وزارو_وزارو_فورم_فيلدس` | `ozaru.ozaru.form_fields` | دالة |
| `وزارو_وزارو_فيريفي_سيجناتوريس` | `ozaru.ozaru.verify_signatures` | دالة |
| `وزارو_وزارو_فيل_فورم` | `ozaru.ozaru.fill_form` | دالة |
| `وزارو_وزارو_قسّم` | `ozaru.ozaru.split` | دالة |
| `وزارو_وزارو_كروب` | `ozaru.ozaru.crop` | دالة |
| `وزارو_وزارو_ليرس` | `ozaru.ozaru.layers` | دالة |
| `وزارو_وزارو_موف_باجيس` | `ozaru.ozaru.move_pages` | دالة |
| `وزارو_وزارو_ميتاداتا` | `ozaru.ozaru.metadata` | دالة |
| `وزارو_وزارو_ميرج` | `ozaru.ozaru.merge` | دالة |
| `وزارو_وزارو_ناميد_ديستيناتيونس` | `ozaru.ozaru.named_destinations` | دالة |
| `وزارو_وزارو_نص_ويدث` | `ozaru.ozaru.text_width` | دالة |
| `وزارو_وزارو_يكستراكت_أسطر` | `ozaru.ozaru.extract_lines` | دالة |
| `وزارو_وزارو_يكستراكت_باجيس` | `ozaru.ozaru.extract_pages` | دالة |
| `وزارو_وزارو_يكستراكت_بلوكس` | `ozaru.ozaru.extract_blocks` | دالة |
| `وزارو_وزارو_يكستراكت_تابليس` | `ozaru.ozaru.extract_tables` | دالة |
| `وزارو_وزارو_يكستراكت_ريجيونس` | `ozaru.ozaru.extract_regions` | دالة |
| `وزارو_وزارو_يكستراكت_سبانس` | `ozaru.ozaru.extract_spans` | دالة |
| `وزارو_وزارو_يكستراكت_كلمات` | `ozaru.ozaru.extract_words` | دالة |
| `وزارو_وزارو_يكستراكت_نص` | `ozaru.ozaru.extract_text` | دالة |
| `وزارو_وزارو_يكستراكت_هيدينجس` | `ozaru.ozaru.extract_headings` | دالة |
| `وزارو_وزارو_يكستراكت_يماجيس` | `ozaru.ozaru.extract_images` | دالة |
| `وزارو_وزارو_يماجيس_إلى_بدف` | `ozaru.ozaru.images_to_pdf` | دالة |
| `وزارو_وزارو_ينكريبت` | `ozaru.ozaru.encrypt` | دالة |
| `وزارو_يماج` | `ozaru.Image` | دالة |
| `وزارو_يماج_ساف` | `ozaru.Image.save` | دالة |
