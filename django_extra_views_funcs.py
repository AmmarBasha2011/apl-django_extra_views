"""مولّد تلقائياً — مكتبة django_extra_views لـ APL.

مكتبة extra_views للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية extra_views، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_EXTRA_VIEWS_FUNCS = {
    "يكسترا_عروض_ادفانسيد_أساس_إنشاء_ويث_ينلينيس_عرض": "extra_views.advanced.BaseCreateWithInlinesView",
    "يكسترا_عروض_ادفانسيد_أساس_إنشاء_ويث_ينلينيس_عرض_بوست": "extra_views.advanced.BaseCreateWithInlinesView.post",
    "يكسترا_عروض_ادفانسيد_أساس_إنشاء_ويث_ينلينيس_عرض_جلب": "extra_views.advanced.BaseCreateWithInlinesView.get",
    "يكسترا_عروض_ادفانسيد_أساس_حدّث_ويث_ينلينيس_عرض": "extra_views.advanced.BaseUpdateWithInlinesView",
    "يكسترا_عروض_ادفانسيد_أساس_حدّث_ويث_ينلينيس_عرض_بوست": "extra_views.advanced.BaseUpdateWithInlinesView.post",
    "يكسترا_عروض_ادفانسيد_أساس_حدّث_ويث_ينلينيس_عرض_جلب": "extra_views.advanced.BaseUpdateWithInlinesView.get",
    "يكسترا_عروض_ادفانسيد_إنشاء_ويث_ينلينيس_عرض": "extra_views.advanced.CreateWithInlinesView",
    "يكسترا_عروض_ادفانسيد_بروسيس_فورم_ويث_ينلينيس_عرض": "extra_views.advanced.ProcessFormWithInlinesView",
    "يكسترا_عروض_ادفانسيد_بروسيس_فورم_ويث_ينلينيس_عرض_بوت": "extra_views.advanced.ProcessFormWithInlinesView.put",
    "يكسترا_عروض_ادفانسيد_بروسيس_فورم_ويث_ينلينيس_عرض_بوست": "extra_views.advanced.ProcessFormWithInlinesView.post",
    "يكسترا_عروض_ادفانسيد_بروسيس_فورم_ويث_ينلينيس_عرض_جلب": "extra_views.advanced.ProcessFormWithInlinesView.get",
    "يكسترا_عروض_ادفانسيد_حدّث_ويث_ينلينيس_عرض": "extra_views.advanced.UpdateWithInlinesView",
    "يكسترا_عروض_ادفانسيد_سوكسيس_ميساج_ميكسين": "extra_views.advanced.SuccessMessageMixin",
    "يكسترا_عروض_ادفانسيد_سوكسيس_ميساج_ميكسين_جلب_سوكسيس_ميساج": "extra_views.advanced.SuccessMessageMixin.get_success_message",
    "يكسترا_عروض_ادفانسيد_سوكسيس_ميساج_ميكسين_فورمس_فاليد": "extra_views.advanced.SuccessMessageMixin.forms_valid",
    "يكسترا_عروض_ادفانسيد_فورم_ضبط_سوكسيس_ميساج_ميكسين": "extra_views.advanced.FormSetSuccessMessageMixin",
    "يكسترا_عروض_ادفانسيد_فورم_ضبط_سوكسيس_ميساج_ميكسين_جلب_سوكسيس_ميساج": "extra_views.advanced.FormSetSuccessMessageMixin.get_success_message",
    "يكسترا_عروض_ادفانسيد_فورم_ضبط_سوكسيس_ميساج_ميكسين_فورمسيت_فاليد": "extra_views.advanced.FormSetSuccessMessageMixin.formset_valid",
    "يكسترا_عروض_ادفانسيد_موديل_فورم_ويث_ينلينيس_ميكسين": "extra_views.advanced.ModelFormWithInlinesMixin",
    "يكسترا_عروض_ادفانسيد_موديل_فورم_ويث_ينلينيس_ميكسين_جلب_ينلينيس": "extra_views.advanced.ModelFormWithInlinesMixin.get_inlines",
    "يكسترا_عروض_ادفانسيد_موديل_فورم_ويث_ينلينيس_ميكسين_فورمس_فاليد": "extra_views.advanced.ModelFormWithInlinesMixin.forms_valid",
    "يكسترا_عروض_ادفانسيد_موديل_فورم_ويث_ينلينيس_ميكسين_فورمس_ينفاليد": "extra_views.advanced.ModelFormWithInlinesMixin.forms_invalid",
    "يكسترا_عروض_ادفانسيد_موديل_فورم_ويث_ينلينيس_ميكسين_كونستروكت_ينلينيس": "extra_views.advanced.ModelFormWithInlinesMixin.construct_inlines",
    "يكسترا_عروض_ادفانسيد_ناميد_فورمسيتس_ميكسين": "extra_views.advanced.NamedFormsetsMixin",
    "يكسترا_عروض_ادفانسيد_ناميد_فورمسيتس_ميكسين_جلب_كونتيكست_بيانات": "extra_views.advanced.NamedFormsetsMixin.get_context_data",
    "يكسترا_عروض_ادفانسيد_ناميد_فورمسيتس_ميكسين_جلب_ينلينيس_ناميس": "extra_views.advanced.NamedFormsetsMixin.get_inlines_names",
    "يكسترا_عروض_ادفانسيد_ينلين_فورم_ضبط_فاكتوري": "extra_views.advanced.InlineFormSetFactory",
    "يكسترا_عروض_ادفانسيد_ينلين_فورم_ضبط_فاكتوري_كونستروكت_فورمسيت": "extra_views.advanced.InlineFormSetFactory.construct_formset",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض": "extra_views.dates.BaseCalendarMonthView",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_أول_من_أسبوع": "extra_views.dates.BaseCalendarMonthView.get_first_of_week",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_الو_فوتور": "extra_views.dates.BaseCalendarMonthView.get_allow_future",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_باجينات_حسب": "extra_views.dates.BaseCalendarMonthView.get_paginate_by",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_بدء_تاريخ": "extra_views.dates.BaseCalendarMonthView.get_start_date",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_كونتيكست_بيانات": "extra_views.dates.BaseCalendarMonthView.get_context_data",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_كويريسيت": "extra_views.dates.BaseCalendarMonthView.get_queryset",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_نهاية_تاريخ": "extra_views.dates.BaseCalendarMonthView.get_end_date",
    "يكسترا_عروض_داتيس_أساس_كاليندار_شهر_عرض_جلب_نهاية_تاريخ_فيلد": "extra_views.dates.BaseCalendarMonthView.get_end_date_field",
    "يكسترا_عروض_داتيس_داتيرانج": "extra_views.dates.daterange",
    "يكسترا_عروض_داتيس_كاليندار_شهر_عرض": "extra_views.dates.CalendarMonthView",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_عرض": "extra_views.formsets.BaseFormSetView",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري": "extra_views.formsets.BaseFormSetFactory",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_بريفيكس": "extra_views.formsets.BaseFormSetFactory.get_prefix",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_فاكتوري_كوارجس": "extra_views.formsets.BaseFormSetFactory.get_factory_kwargs",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_فورم_كلاس": "extra_views.formsets.BaseFormSetFactory.get_form_class",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_فورم_كوارجس": "extra_views.formsets.BaseFormSetFactory.get_form_kwargs",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_فورمسيت": "extra_views.formsets.BaseFormSetFactory.get_formset",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_فورمسيت_كلاس": "extra_views.formsets.BaseFormSetFactory.get_formset_class",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_فورمسيت_كوارجس": "extra_views.formsets.BaseFormSetFactory.get_formset_kwargs",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_جلب_ينيتيال": "extra_views.formsets.BaseFormSetFactory.get_initial",
    "يكسترا_عروض_فورمسيتس_أساس_فورم_ضبط_فاكتوري_كونستروكت_فورمسيت": "extra_views.formsets.BaseFormSetFactory.construct_formset",
    "يكسترا_عروض_فورمسيتس_أساس_موديل_فورم_ضبط_عرض": "extra_views.formsets.BaseModelFormSetView",
    "يكسترا_عروض_فورمسيتس_أساس_موديل_فورم_ضبط_عرض_بوست": "extra_views.formsets.BaseModelFormSetView.post",
    "يكسترا_عروض_فورمسيتس_أساس_موديل_فورم_ضبط_عرض_جلب": "extra_views.formsets.BaseModelFormSetView.get",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_عرض": "extra_views.formsets.BaseInlineFormSetView",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_عرض_بوست": "extra_views.formsets.BaseInlineFormSetView.post",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_عرض_جلب": "extra_views.formsets.BaseInlineFormSetView.get",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_فاكتوري": "extra_views.formsets.BaseInlineFormSetFactory",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_فاكتوري_جلب_فاكتوري_كوارجس": "extra_views.formsets.BaseInlineFormSetFactory.get_factory_kwargs",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_فاكتوري_جلب_فورمسيت": "extra_views.formsets.BaseInlineFormSetFactory.get_formset",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_فاكتوري_جلب_فورمسيت_كوارجس": "extra_views.formsets.BaseInlineFormSetFactory.get_formset_kwargs",
    "يكسترا_عروض_فورمسيتس_أساس_ينلين_فورم_ضبط_فاكتوري_جلب_ينلين_موديل": "extra_views.formsets.BaseInlineFormSetFactory.get_inline_model",
    "يكسترا_عروض_فورمسيتس_بروسيس_فورم_ضبط_عرض": "extra_views.formsets.ProcessFormSetView",
    "يكسترا_عروض_فورمسيتس_بروسيس_فورم_ضبط_عرض_بوت": "extra_views.formsets.ProcessFormSetView.put",
    "يكسترا_عروض_فورمسيتس_بروسيس_فورم_ضبط_عرض_بوست": "extra_views.formsets.ProcessFormSetView.post",
    "يكسترا_عروض_فورمسيتس_بروسيس_فورم_ضبط_عرض_جلب": "extra_views.formsets.ProcessFormSetView.get",
    "يكسترا_عروض_فورمسيتس_فورم_ضبط_عرض": "extra_views.formsets.FormSetView",
    "يكسترا_عروض_فورمسيتس_فورم_ضبط_ميكسين": "extra_views.formsets.FormSetMixin",
    "يكسترا_عروض_فورمسيتس_فورم_ضبط_ميكسين_جلب_سوكسيس_ورل": "extra_views.formsets.FormSetMixin.get_success_url",
    "يكسترا_عروض_فورمسيتس_فورم_ضبط_ميكسين_فورمسيت_فاليد": "extra_views.formsets.FormSetMixin.formset_valid",
    "يكسترا_عروض_فورمسيتس_فورم_ضبط_ميكسين_فورمسيت_ينفاليد": "extra_views.formsets.FormSetMixin.formset_invalid",
    "يكسترا_عروض_فورمسيتس_موديل_فورم_ضبط_عرض": "extra_views.formsets.ModelFormSetView",
    "يكسترا_عروض_فورمسيتس_موديل_فورم_ضبط_ميكسين": "extra_views.formsets.ModelFormSetMixin",
    "يكسترا_عروض_فورمسيتس_موديل_فورم_ضبط_ميكسين_جلب_فاكتوري_كوارجس": "extra_views.formsets.ModelFormSetMixin.get_factory_kwargs",
    "يكسترا_عروض_فورمسيتس_موديل_فورم_ضبط_ميكسين_جلب_فورمسيت": "extra_views.formsets.ModelFormSetMixin.get_formset",
    "يكسترا_عروض_فورمسيتس_موديل_فورم_ضبط_ميكسين_جلب_فورمسيت_كوارجس": "extra_views.formsets.ModelFormSetMixin.get_formset_kwargs",
    "يكسترا_عروض_فورمسيتس_موديل_فورم_ضبط_ميكسين_فورمسيت_فاليد": "extra_views.formsets.ModelFormSetMixin.formset_valid",
    "يكسترا_عروض_فورمسيتس_ينلين_فورم_ضبط_عرض": "extra_views.formsets.InlineFormSetView",
    "يكسترا_عروض_فورمسيتس_ينلين_فورم_ضبط_ميكسين": "extra_views.formsets.InlineFormSetMixin",
    "يكسترا_عروض_فورمسيتس_ينلين_فورم_ضبط_ميكسين_فورمسيت_فاليد": "extra_views.formsets.InlineFormSetMixin.formset_valid",
    "يكسترا_عروض_كونتريب_ميكسينس_رتّب_هيلبير": "extra_views.contrib.mixins.SortHelper",
    "يكسترا_عروض_كونتريب_ميكسينس_رتّب_هيلبير_جلب_بارامس_فور_فيلد": "extra_views.contrib.mixins.SortHelper.get_params_for_field",
    "يكسترا_عروض_كونتريب_ميكسينس_رتّب_هيلبير_جلب_رتّب": "extra_views.contrib.mixins.SortHelper.get_sort",
    "يكسترا_عروض_كونتريب_ميكسينس_رتّب_هيلبير_هل_مرتب_حسب": "extra_views.contrib.mixins.SortHelper.is_sorted_by",
    "يكسترا_عروض_كونتريب_ميكسينس_سورتابل_قائمة_ميكسين": "extra_views.contrib.mixins.SortableListMixin",
    "يكسترا_عروض_كونتريب_ميكسينس_سورتابل_قائمة_ميكسين_جلب_رتّب_فيلدس": "extra_views.contrib.mixins.SortableListMixin.get_sort_fields",
    "يكسترا_عروض_كونتريب_ميكسينس_سورتابل_قائمة_ميكسين_جلب_رتّب_هيلبير": "extra_views.contrib.mixins.SortableListMixin.get_sort_helper",
    "يكسترا_عروض_كونتريب_ميكسينس_سورتابل_قائمة_ميكسين_جلب_كونتيكست_بيانات": "extra_views.contrib.mixins.SortableListMixin.get_context_data",
    "يكسترا_عروض_كونتريب_ميكسينس_سورتابل_قائمة_ميكسين_جلب_كويريسيت": "extra_views.contrib.mixins.SortableListMixin.get_queryset",
    "يكسترا_عروض_كونتريب_ميكسينس_سوكسيس_ميساج_ويث_ينلينيس_ميكسين": "extra_views.contrib.mixins.SuccessMessageWithInlinesMixin",
    "يكسترا_عروض_كونتريب_ميكسينس_سوكسيس_ميساج_ويث_ينلينيس_ميكسين_جلب_سوكسيس_ميساج": "extra_views.contrib.mixins.SuccessMessageWithInlinesMixin.get_success_message",
    "يكسترا_عروض_كونتريب_ميكسينس_سوكسيس_ميساج_ويث_ينلينيس_ميكسين_فورمس_فاليد": "extra_views.contrib.mixins.SuccessMessageWithInlinesMixin.forms_valid",
    "يكسترا_عروض_كونتريب_ميكسينس_سيرتشابل_قائمة_ميكسين": "extra_views.contrib.mixins.SearchableListMixin",
    "يكسترا_عروض_كونتريب_ميكسينس_سيرتشابل_قائمة_ميكسين_تري_كونفيرت_إلى_تاريخ": "extra_views.contrib.mixins.SearchableListMixin.try_convert_to_date",
    "يكسترا_عروض_كونتريب_ميكسينس_سيرتشابل_قائمة_ميكسين_جلب_سيرتش_فيلدس_ويث_فيلتيرس": "extra_views.contrib.mixins.SearchableListMixin.get_search_fields_with_filters",
    "يكسترا_عروض_كونتريب_ميكسينس_سيرتشابل_قائمة_ميكسين_جلب_سيرتش_كويري": "extra_views.contrib.mixins.SearchableListMixin.get_search_query",
    "يكسترا_عروض_كونتريب_ميكسينس_سيرتشابل_قائمة_ميكسين_جلب_كلمات": "extra_views.contrib.mixins.SearchableListMixin.get_words",
    "يكسترا_عروض_كونتريب_ميكسينس_سيرتشابل_قائمة_ميكسين_جلب_كويريسيت": "extra_views.contrib.mixins.SearchableListMixin.get_queryset",
}

DJANGO_EXTRA_VIEWS_CONSTS = {
}

IMPORT_MODULES = ['extra_views', 'extra_views.advanced', 'extra_views.contrib.mixins', 'extra_views.dates', 'extra_views.formsets']
IMPORT_CHECK = r"(?<![\w.])(?:extra_views)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_EXTRA_VIEWS_HELP = [
    "# django_extra_views - مكتبة extra_views للغة APL",
]

_DJANGO_EXTRA_VIEWS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_extra_views_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_EXTRA_VIEWS_CONSTS:
        return DJANGO_EXTRA_VIEWS_CONSTS[word]
    if word in DJANGO_EXTRA_VIEWS_FUNCS:
        return DJANGO_EXTRA_VIEWS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_EXTRA_VIEWS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_EXTRA_VIEWS_TOKEN.sub(_django_extra_views_replace, text)
