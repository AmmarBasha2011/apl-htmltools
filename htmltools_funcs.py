"""مولّد تلقائياً — مكتبة htmltools لـ APL.

مكتبة htmltools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية htmltools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTMLTOOLS_FUNCS = {
    "هتملتولس_تاجس_أساس": "htmltools.tags.base",
    "هتملتولس_تاجس_ا": "htmltools.tags.a",
    "هتملتولس_تاجس_ابر": "htmltools.tags.abbr",
    "هتملتولس_تاجس_ادريس": "htmltools.tags.address",
    "هتملتولس_تاجس_ارتيكل": "htmltools.tags.article",
    "هتملتولس_تاجس_اري": "htmltools.tags.area",
    "هتملتولس_تاجس_اسيد": "htmltools.tags.aside",
    "هتملتولس_تاجس_اوتبوت": "htmltools.tags.output",
    "هتملتولس_تاجس_اوديو": "htmltools.tags.audio",
    "هتملتولس_تاجس_ب": "htmltools.tags.b",
    "هتملتولس_تاجس_ب_2": "htmltools.tags.p",
    "هتملتولس_تاجس_بارام": "htmltools.tags.param",
    "هتملتولس_تاجس_بدو": "htmltools.tags.bdo",
    "هتملتولس_تاجس_بدي": "htmltools.tags.bdi",
    "هتملتولس_تاجس_بر": "htmltools.tags.br",
    "هتملتولس_تاجس_بر_2": "htmltools.tags.pre",
    "هتملتولس_تاجس_بروجريس": "htmltools.tags.progress",
    "هتملتولس_تاجس_بلوكوت": "htmltools.tags.blockquote",
    "هتملتولس_تاجس_بوتون": "htmltools.tags.button",
    "هتملتولس_تاجس_بودي": "htmltools.tags.body",
    "هتملتولس_تاجس_بورتال": "htmltools.tags.portal",
    "هتملتولس_تاجس_بيانات": "htmltools.tags.data",
    "هتملتولس_تاجس_بيكتور": "htmltools.tags.picture",
    "هتملتولس_تاجس_تابل": "htmltools.tags.table",
    "هتملتولس_تاجس_تبودي": "htmltools.tags.tbody",
    "هتملتولس_تاجس_تد": "htmltools.tags.td",
    "هتملتولس_تاجس_تر": "htmltools.tags.tr",
    "هتملتولس_تاجس_تراك": "htmltools.tags.track",
    "هتملتولس_تاجس_تفوت": "htmltools.tags.tfoot",
    "هتملتولس_تاجس_تيتل": "htmltools.tags.title",
    "هتملتولس_تاجس_تيكستاري": "htmltools.tags.textarea",
    "هتملتولس_تاجس_تيمبلات": "htmltools.tags.template",
    "هتملتولس_تاجس_ث": "htmltools.tags.th",
    "هتملتولس_تاجس_ثيد": "htmltools.tags.thead",
    "هتملتولس_تاجس_خيار": "htmltools.tags.option",
    "هتملتولس_تاجس_د": "htmltools.tags.dd",
    "هتملتولس_تاجس_داتاليست": "htmltools.tags.datalist",
    "هتملتولس_تاجس_دت": "htmltools.tags.dt",
    "هتملتولس_تاجس_دفن": "htmltools.tags.dfn",
    "هتملتولس_تاجس_دل": "htmltools.tags.dl",
    "هتملتولس_تاجس_ديالوج": "htmltools.tags.dialog",
    "هتملتولس_تاجس_ديتيلس": "htmltools.tags.details",
    "هتملتولس_تاجس_ديف": "htmltools.tags.div",
    "هتملتولس_تاجس_رأس": "htmltools.tags.head",
    "هتملتولس_تاجس_رب": "htmltools.tags.rp",
    "هتملتولس_تاجس_رت": "htmltools.tags.rt",
    "هتملتولس_تاجس_روبي": "htmltools.tags.ruby",
    "هتملتولس_تاجس_س": "htmltools.tags.s",
    "هتملتولس_تاجس_سامب": "htmltools.tags.samp",
    "هتملتولس_تاجس_ساورك": "htmltools.tags.source",
    "هتملتولس_تاجس_سبان": "htmltools.tags.span",
    "هتملتولس_تاجس_سترونج": "htmltools.tags.strong",
    "هتملتولس_تاجس_ستيل": "htmltools.tags.style",
    "هتملتولس_تاجس_سفج": "htmltools.tags.svg",
    "هتملتولس_تاجس_سكريبت": "htmltools.tags.script",
    "هتملتولس_تاجس_سلوت": "htmltools.tags.slot",
    "هتملتولس_تاجس_سمال": "htmltools.tags.small",
    "هتملتولس_تاجس_سوب": "htmltools.tags.sub",
    "هتملتولس_تاجس_سوب_2": "htmltools.tags.sup",
    "هتملتولس_تاجس_سوماري": "htmltools.tags.summary",
    "هتملتولس_تاجس_سيت": "htmltools.tags.cite",
    "هتملتولس_تاجس_سيكتيون": "htmltools.tags.section",
    "هتملتولس_تاجس_سيليكت": "htmltools.tags.select",
    "هتملتولس_تاجس_طبّق": "htmltools.tags.map",
    "هتملتولس_تاجس_فار": "htmltools.tags.var",
    "هتملتولس_تاجس_فوتير": "htmltools.tags.footer",
    "هتملتولس_تاجس_فورم": "htmltools.tags.form",
    "هتملتولس_تاجس_فيجكابتيون": "htmltools.tags.figcaption",
    "هتملتولس_تاجس_فيجور": "htmltools.tags.figure",
    "هتملتولس_تاجس_فيديو": "htmltools.tags.video",
    "هتملتولس_تاجس_فيلدسيت": "htmltools.tags.fieldset",
    "هتملتولس_تاجس_ق": "htmltools.tags.q",
    "هتملتولس_تاجس_كابتيون": "htmltools.tags.caption",
    "هتملتولس_تاجس_كانفاس": "htmltools.tags.canvas",
    "هتملتولس_تاجس_كبد": "htmltools.tags.kbd",
    "هتملتولس_تاجس_كود": "htmltools.tags.code",
    "هتملتولس_تاجس_كول": "htmltools.tags.col",
    "هتملتولس_تاجس_كولجراوب": "htmltools.tags.colgroup",
    "هتملتولس_تاجس_لابيل": "htmltools.tags.label",
    "هتملتولس_تاجس_لي": "htmltools.tags.li",
    "هتملتولس_تاجس_ليجيند": "htmltools.tags.legend",
    "هتملتولس_تاجس_لينك": "htmltools.tags.link",
    "هتملتولس_تاجس_ماث": "htmltools.tags.math",
    "هتملتولس_تاجس_مارك": "htmltools.tags.mark",
    "هتملتولس_تاجس_ميتا": "htmltools.tags.meta",
    "هتملتولس_تاجس_ميتير": "htmltools.tags.meter",
    "هتملتولس_تاجس_مين": "htmltools.tags.main",
    "هتملتولس_تاجس_مينو": "htmltools.tags.menu",
    "هتملتولس_تاجس_ناف": "htmltools.tags.nav",
    "هتملتولس_تاجس_نوسكريبت": "htmltools.tags.noscript",
    "هتملتولس_تاجس_ه_1": "htmltools.tags.h1",
    "هتملتولس_تاجس_ه_2": "htmltools.tags.h2",
    "هتملتولس_تاجس_ه_3": "htmltools.tags.h3",
    "هتملتولس_تاجس_ه_4": "htmltools.tags.h4",
    "هتملتولس_تاجس_ه_5": "htmltools.tags.h5",
    "هتملتولس_تاجس_ه_6": "htmltools.tags.h6",
    "هتملتولس_تاجس_هتمل": "htmltools.tags.html",
    "هتملتولس_تاجس_هر": "htmltools.tags.hr",
    "هتملتولس_تاجس_هيدير": "htmltools.tags.header",
    "هتملتولس_تاجس_و": "htmltools.tags.u",
    "هتملتولس_تاجس_وبتجراوب": "htmltools.tags.optgroup",
    "هتملتولس_تاجس_وبجيكت": "htmltools.tags.object",
    "هتملتولس_تاجس_وبر": "htmltools.tags.wbr",
    "هتملتولس_تاجس_وقت": "htmltools.tags.time",
    "هتملتولس_تاجس_ول": "htmltools.tags.ol",
    "هتملتولس_تاجس_ول_2": "htmltools.tags.ul",
    "هتملتولس_تاجس_ي": "htmltools.tags.i",
    "هتملتولس_تاجس_يفرام": "htmltools.tags.iframe",
    "هتملتولس_تاجس_يم": "htmltools.tags.em",
    "هتملتولس_تاجس_يمبيد": "htmltools.tags.embed",
    "هتملتولس_تاجس_يمج": "htmltools.tags.img",
    "هتملتولس_تاجس_ينبوت": "htmltools.tags.input",
    "هتملتولس_تاجس_ينس": "htmltools.tags.ins",
    "هتملتولس_سفج_إيقاف": "htmltools.svg.stop",
    "هتملتولس_سفج_ا": "htmltools.svg.a",
    "هتملتولس_سفج_انيمات": "htmltools.svg.animate",
    "هتملتولس_سفج_انيمات_ترانسفورم": "htmltools.svg.animateTransform",
    "هتملتولس_سفج_انيمات_موتيون": "htmltools.svg.animateMotion",
    "هتملتولس_سفج_باتيرن": "htmltools.svg.pattern",
    "هتملتولس_سفج_بوليجون": "htmltools.svg.polygon",
    "هتملتولس_سفج_بوليلين": "htmltools.svg.polyline",
    "هتملتولس_سفج_تجاهل": "htmltools.svg.discard",
    "هتملتولس_سفج_تسبان": "htmltools.svg.tspan",
    "هتملتولس_سفج_تيتل": "htmltools.svg.title",
    "هتملتولس_سفج_ج": "htmltools.svg.g",
    "هتملتولس_سفج_ديسك": "htmltools.svg.desc",
    "هتملتولس_سفج_ديفس": "htmltools.svg.defs",
    "هتملتولس_سفج_راديال_جرادينت": "htmltools.svg.radialGradient",
    "هتملتولس_سفج_ريكت": "htmltools.svg.rect",
    "هتملتولس_سفج_ستيل": "htmltools.svg.style",
    "هتملتولس_سفج_سطر": "htmltools.svg.line",
    "هتملتولس_سفج_سفج": "htmltools.svg.svg",
    "هتملتولس_سفج_سكريبت": "htmltools.svg.script",
    "هتملتولس_سفج_سويتش": "htmltools.svg.switch",
    "هتملتولس_سفج_سيركل": "htmltools.svg.circle",
    "هتملتولس_سفج_سيمبول": "htmltools.svg.symbol",
    "هتملتولس_سفج_صفّي": "htmltools.svg.filter",
    "هتملتولس_سفج_ضبط": "htmltools.svg.set",
    "هتملتولس_سفج_عرض": "htmltools.svg.view",
    "هتملتولس_سفج_فوريجن_وبجيكت": "htmltools.svg.foreignObject",
    "هتملتولس_سفج_في_أسقط_شادو": "htmltools.svg.feDropShadow",
    "هتملتولس_سفج_في_التفاف_ماتريكس": "htmltools.svg.feConvolveMatrix",
    "هتملتولس_سفج_في_بليند": "htmltools.svg.feBlend",
    "هتملتولس_سفج_في_بوينت_ليغت": "htmltools.svg.fePointLight",
    "هتملتولس_سفج_في_توربولينك": "htmltools.svg.feTurbulence",
    "هتملتولس_سفج_في_تيل": "htmltools.svg.feTile",
    "هتملتولس_سفج_في_جاوسيان_بلور": "htmltools.svg.feGaussianBlur",
    "هتملتولس_سفج_في_ديسبلاسيمينت_طبّق": "htmltools.svg.feDisplacementMap",
    "هتملتولس_سفج_في_ديستانت_ليغت": "htmltools.svg.feDistantLight",
    "هتملتولس_سفج_في_ديفوس_ليغتينج": "htmltools.svg.feDiffuseLighting",
    "هتملتولس_سفج_في_سبوت_ليغت": "htmltools.svg.feSpotLight",
    "هتملتولس_سفج_في_سبيكولار_ليغتينج": "htmltools.svg.feSpecularLighting",
    "هتملتولس_سفج_في_فلود": "htmltools.svg.feFlood",
    "هتملتولس_سفج_في_فونك_A": "htmltools.svg.feFuncA",
    "هتملتولس_سفج_في_فونك_B": "htmltools.svg.feFuncB",
    "هتملتولس_سفج_في_فونك_G": "htmltools.svg.feFuncG",
    "هتملتولس_سفج_في_فونك_R": "htmltools.svg.feFuncR",
    "هتملتولس_سفج_في_كولور_ماتريكس": "htmltools.svg.feColorMatrix",
    "هتملتولس_سفج_في_كومبوسيت": "htmltools.svg.feComposite",
    "هتملتولس_سفج_في_كومبونينت_ترانسفير": "htmltools.svg.feComponentTransfer",
    "هتملتولس_سفج_في_مورفولوجي": "htmltools.svg.feMorphology",
    "هتملتولس_سفج_في_ميرج": "htmltools.svg.feMerge",
    "هتملتولس_سفج_في_ميرج_نود": "htmltools.svg.feMergeNode",
    "هتملتولس_سفج_في_وفسيت": "htmltools.svg.feOffset",
    "هتملتولس_سفج_في_يماج": "htmltools.svg.feImage",
    "هتملتولس_سفج_كليب_مسار": "htmltools.svg.clipPath",
    "هتملتولس_سفج_لينير_جرادينت": "htmltools.svg.linearGradient",
    "هتملتولس_سفج_ماركير": "htmltools.svg.marker",
    "هتملتولس_سفج_ماسك": "htmltools.svg.mask",
    "هتملتولس_سفج_مباث": "htmltools.svg.mpath",
    "هتملتولس_سفج_مسار": "htmltools.svg.path",
    "هتملتولس_سفج_ميتاداتا": "htmltools.svg.metadata",
    "هتملتولس_سفج_نص": "htmltools.svg.text",
    "هتملتولس_سفج_نص_مسار": "htmltools.svg.textPath",
    "هتملتولس_سفج_هاتش": "htmltools.svg.hatch",
    "هتملتولس_سفج_هاتشباث": "htmltools.svg.hatchpath",
    "هتملتولس_سفج_وس": "htmltools.svg.use",
    "هتملتولس_سفج_يليبس": "htmltools.svg.ellipse",
    "هتملتولس_سفج_يماج": "htmltools.svg.image",
}

HTMLTOOLS_CONSTS = {
}

IMPORT_MODULES = ['htmltools', 'htmltools.svg', 'htmltools.tags']
IMPORT_CHECK = r"(?<![\w.])(?:htmltools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTMLTOOLS_HELP = [
    "# htmltools - مكتبة htmltools للغة APL",
]

_HTMLTOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _htmltools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTMLTOOLS_CONSTS:
        return HTMLTOOLS_CONSTS[word]
    if word in HTMLTOOLS_FUNCS:
        return HTMLTOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTMLTOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTMLTOOLS_TOKEN.sub(_htmltools_replace, text)
