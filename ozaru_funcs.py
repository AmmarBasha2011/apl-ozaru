"""مولّد تلقائياً — مكتبة ozaru لـ APL.

مكتبة ozaru للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ozaru، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OZARU_FUNCS = {
    "وزارو_اتاتشمينت": "ozaru.Attachment",
    "وزارو_اتاتشمينت_ساف": "ozaru.Attachment.save",
    "وزارو_انوتاتيون": "ozaru.Annotation",
    "وزارو_باج": "ozaru.Page",
    "وزارو_باج_ريندير": "ozaru.Page.render",
    "وزارو_باج_سيرتش": "ozaru.Page.search",
    "وزارو_باج_معلومات": "ozaru.PageInfo",
    "وزارو_باج_وارنينج": "ozaru.PageWarning",
    "وزارو_باسورد_خطأ": "ozaru.PasswordError",
    "وزارو_بلوك": "ozaru.Block",
    "وزارو_بوكمارك": "ozaru.Bookmark",
    "وزارو_تابل": "ozaru.Table",
    "وزارو_تاج": "ozaru.Tag",
    "وزارو_دوكومينت": "ozaru.Document",
    "وزارو_دوكومينت_أدرج_باجيس": "ozaru.Document.insert_pages",
    "وزارو_دوكومينت_أضف_اتاتشمينت": "ozaru.Document.add_attachment",
    "وزارو_دوكومينت_أضف_بلانك_باج": "ozaru.Document.add_blank_page",
    "وزارو_دوكومينت_أضف_فاليداتيون_بيانات": "ozaru.Document.add_validation_data",
    "وزارو_دوكومينت_أضف_فيلدس": "ozaru.Document.add_fields",
    "وزارو_دوكومينت_أضف_واتيرمارك": "ozaru.Document.add_watermark",
    "وزارو_دوكومينت_إلى_ماركدون": "ozaru.Document.to_markdown",
    "وزارو_دوكومينت_احذف_اتاتشمينت": "ozaru.Document.remove_attachment",
    "وزارو_دوكومينت_احذف_انوتاتيونس": "ozaru.Document.delete_annotations",
    "وزارو_دوكومينت_احذف_باجيس": "ozaru.Document.delete_pages",
    "وزارو_دوكومينت_انوتات": "ozaru.Document.annotate",
    "وزارو_دوكومينت_تيميستامب": "ozaru.Document.timestamp",
    "وزارو_دوكومينت_جد_تابليس": "ozaru.Document.find_tables",
    "وزارو_دوكومينت_حدّث_انوتاتيونس": "ozaru.Document.update_annotations",
    "وزارو_دوكومينت_دراو": "ozaru.Document.draw",
    "وزارو_دوكومينت_دوّر": "ozaru.Document.rotate",
    "وزارو_دوكومينت_ريبلاك_باجيس": "ozaru.Document.replace_pages",
    "وزارو_دوكومينت_ريندير": "ozaru.Document.render",
    "وزارو_دوكومينت_ريندير_باجيس": "ozaru.Document.render_pages",
    "وزارو_دوكومينت_ساف": "ozaru.Document.save",
    "وزارو_دوكومينت_سطّح_انوتاتيونس": "ozaru.Document.flatten_annotations",
    "وزارو_دوكومينت_سطّح_فورم": "ozaru.Document.flatten_form",
    "وزارو_دوكومينت_سيجن": "ozaru.Document.sign",
    "وزارو_دوكومينت_سيرتش": "ozaru.Document.search",
    "وزارو_دوكومينت_ضبط_باج_لابيلس": "ozaru.Document.set_page_labels",
    "وزارو_دوكومينت_ضبط_بوكماركس": "ozaru.Document.set_bookmarks",
    "وزارو_دوكومينت_ضبط_تاجس": "ozaru.Document.set_tags",
    "وزارو_دوكومينت_ضبط_ليرس": "ozaru.Document.set_layers",
    "وزارو_دوكومينت_ضبط_ميتاداتا": "ozaru.Document.set_metadata",
    "وزارو_دوكومينت_فيريفي_سيجناتوريس": "ozaru.Document.verify_signatures",
    "وزارو_دوكومينت_فيل_فورم": "ozaru.Document.fill_form",
    "وزارو_دوكومينت_قسّم": "ozaru.Document.split",
    "وزارو_دوكومينت_كروب": "ozaru.Document.crop",
    "وزارو_دوكومينت_موف_باجيس": "ozaru.Document.move_pages",
    "وزارو_دوكومينت_يكستراكت_باجيس": "ozaru.Document.extract_pages",
    "وزارو_دوكومينت_ينكريبت": "ozaru.Document.encrypt",
    "وزارو_سبان": "ozaru.Span",
    "وزارو_سيجناتور": "ozaru.Signature",
    "وزارو_سيجناتور_تشيك": "ozaru.SignatureCheck",
    "وزارو_سيرتيفيكات": "ozaru.Certificate",
    "وزارو_طابق": "ozaru.Match",
    "وزارو_فورم_فيلد": "ozaru.FormField",
    "وزارو_كلمة": "ozaru.Word",
    "وزارو_لير": "ozaru.Layer",
    "وزارو_ميتاداتا": "ozaru.Metadata",
    "وزارو_ناميد_ديستيناتيون": "ozaru.NamedDestination",
    "وزارو_وزارو_أدرج_باجيس": "ozaru.ozaru.insert_pages",
    "وزارو_وزارو_أضف_اتاتشمينت": "ozaru.ozaru.add_attachment",
    "وزارو_وزارو_أضف_بلانك_باج": "ozaru.ozaru.add_blank_page",
    "وزارو_وزارو_أضف_فاليداتيون_بيانات": "ozaru.ozaru.add_validation_data",
    "وزارو_وزارو_أضف_فيلدس": "ozaru.ozaru.add_fields",
    "وزارو_وزارو_أضف_واتيرمارك": "ozaru.ozaru.add_watermark",
    "وزارو_وزارو_إلى_ماركدون": "ozaru.ozaru.to_markdown",
    "وزارو_وزارو_اتاتشمينتس": "ozaru.ozaru.attachments",
    "وزارو_وزارو_احذف_اتاتشمينت": "ozaru.ozaru.remove_attachment",
    "وزارو_وزارو_احذف_انوتاتيونس": "ozaru.ozaru.delete_annotations",
    "وزارو_وزارو_احذف_باجيس": "ozaru.ozaru.delete_pages",
    "وزارو_وزارو_افتح": "ozaru.ozaru.open",
    "وزارو_وزارو_انوتات": "ozaru.ozaru.annotate",
    "وزارو_وزارو_انوتاتيونس": "ozaru.ozaru.annotations",
    "وزارو_وزارو_باج_عدد": "ozaru.ozaru.page_count",
    "وزارو_وزارو_باج_لابيلس": "ozaru.ozaru.page_labels",
    "وزارو_وزارو_باج_معلومات": "ozaru.ozaru.page_info",
    "وزارو_وزارو_بوكماركس": "ozaru.ozaru.bookmarks",
    "وزارو_وزارو_بيرميسيونس": "ozaru.ozaru.permissions",
    "وزارو_وزارو_تاجس": "ozaru.ozaru.tags",
    "وزارو_وزارو_تيميستامب": "ozaru.ozaru.timestamp",
    "وزارو_وزارو_حدّث_انوتاتيونس": "ozaru.ozaru.update_annotations",
    "وزارو_وزارو_دراو": "ozaru.ozaru.draw",
    "وزارو_وزارو_دوّر": "ozaru.ozaru.rotate",
    "وزارو_وزارو_ديف_باج": "ozaru.ozaru.diff_page",
    "وزارو_وزارو_ريبلاك_باجيس": "ozaru.ozaru.replace_pages",
    "وزارو_وزارو_ريندير_باج": "ozaru.ozaru.render_page",
    "وزارو_وزارو_ريندير_باجيس": "ozaru.ozaru.render_pages",
    "وزارو_وزارو_سطّح_انوتاتيونس": "ozaru.ozaru.flatten_annotations",
    "وزارو_وزارو_سطّح_فورم": "ozaru.ozaru.flatten_form",
    "وزارو_وزارو_سيجن": "ozaru.ozaru.sign",
    "وزارو_وزارو_سيجناتوريس": "ozaru.ozaru.signatures",
    "وزارو_وزارو_سيرتش": "ozaru.ozaru.search",
    "وزارو_وزارو_ضبط_باج_لابيلس": "ozaru.ozaru.set_page_labels",
    "وزارو_وزارو_ضبط_بوكماركس": "ozaru.ozaru.set_bookmarks",
    "وزارو_وزارو_ضبط_تاجس": "ozaru.ozaru.set_tags",
    "وزارو_وزارو_ضبط_ليرس": "ozaru.ozaru.set_layers",
    "وزارو_وزارو_ضبط_ليميتس": "ozaru.ozaru.set_limits",
    "وزارو_وزارو_ضبط_ميتاداتا": "ozaru.ozaru.set_metadata",
    "وزارو_وزارو_فورم_فيلدس": "ozaru.ozaru.form_fields",
    "وزارو_وزارو_فيريفي_سيجناتوريس": "ozaru.ozaru.verify_signatures",
    "وزارو_وزارو_فيل_فورم": "ozaru.ozaru.fill_form",
    "وزارو_وزارو_قسّم": "ozaru.ozaru.split",
    "وزارو_وزارو_كروب": "ozaru.ozaru.crop",
    "وزارو_وزارو_ليرس": "ozaru.ozaru.layers",
    "وزارو_وزارو_موف_باجيس": "ozaru.ozaru.move_pages",
    "وزارو_وزارو_ميتاداتا": "ozaru.ozaru.metadata",
    "وزارو_وزارو_ميرج": "ozaru.ozaru.merge",
    "وزارو_وزارو_ناميد_ديستيناتيونس": "ozaru.ozaru.named_destinations",
    "وزارو_وزارو_نص_ويدث": "ozaru.ozaru.text_width",
    "وزارو_وزارو_يكستراكت_أسطر": "ozaru.ozaru.extract_lines",
    "وزارو_وزارو_يكستراكت_باجيس": "ozaru.ozaru.extract_pages",
    "وزارو_وزارو_يكستراكت_بلوكس": "ozaru.ozaru.extract_blocks",
    "وزارو_وزارو_يكستراكت_تابليس": "ozaru.ozaru.extract_tables",
    "وزارو_وزارو_يكستراكت_ريجيونس": "ozaru.ozaru.extract_regions",
    "وزارو_وزارو_يكستراكت_سبانس": "ozaru.ozaru.extract_spans",
    "وزارو_وزارو_يكستراكت_كلمات": "ozaru.ozaru.extract_words",
    "وزارو_وزارو_يكستراكت_نص": "ozaru.ozaru.extract_text",
    "وزارو_وزارو_يكستراكت_هيدينجس": "ozaru.ozaru.extract_headings",
    "وزارو_وزارو_يكستراكت_يماجيس": "ozaru.ozaru.extract_images",
    "وزارو_وزارو_يماجيس_إلى_بدف": "ozaru.ozaru.images_to_pdf",
    "وزارو_وزارو_ينكريبت": "ozaru.ozaru.encrypt",
    "وزارو_يماج": "ozaru.Image",
    "وزارو_يماج_ساف": "ozaru.Image.save",
}

OZARU_CONSTS = {
}

IMPORT_MODULES = ['ozaru', 'ozaru.ozaru']
IMPORT_CHECK = r"(?<![\w.])(?:ozaru)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OZARU_HELP = [
    "# ozaru - مكتبة ozaru للغة APL",
]

_OZARU_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ozaru_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OZARU_CONSTS:
        return OZARU_CONSTS[word]
    if word in OZARU_FUNCS:
        return OZARU_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OZARU_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OZARU_TOKEN.sub(_ozaru_replace, text)
