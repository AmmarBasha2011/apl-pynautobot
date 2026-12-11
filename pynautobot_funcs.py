"""مولّد تلقائياً — مكتبة pynautobot لـ APL.

مكتبة pynautobot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pynautobot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYNAUTOBOT_FUNCS = {
    "بيناوتوبوت_كور_اب_اب": "pynautobot.core.app.App",
    "بيناوتوبوت_كور_اب_اب_إعداد": "pynautobot.core.app.App.config",
    "بيناوتوبوت_كور_اب_اب_تشويسيس": "pynautobot.core.app.App.choices",
    "بيناوتوبوت_كور_اب_اب_جلب_كوستوم_فيلد_تشويسيس": "pynautobot.core.app.App.get_custom_field_choices",
    "بيناوتوبوت_كور_اب_اب_جلب_كوستوم_فيلدس": "pynautobot.core.app.App.get_custom_fields",
    "بيناوتوبوت_كور_اب_بلوجينس_اب": "pynautobot.core.app.PluginsApp",
    "بيناوتوبوت_كور_اب_بلوجينس_اب_ينستاليد_بلوجينس": "pynautobot.core.app.PluginsApp.installed_plugins",
    "بيناوتوبوت_كور_اب_كور_اب": "pynautobot.core.app.CoreApp",
    "بيناوتوبوت_كور_اب_كور_اب_ريندير_جينجا_تيمبلات": "pynautobot.core.app.CoreApp.render_jinja_template",
    "بيناوتوبوت_كور_اب_وي_اب": "pynautobot.core.app.UiApp",
    "بيناوتوبوت_كور_ابي_ابي": "pynautobot.core.api.Api",
    "بيناوتوبوت_كور_ابي_ابي_ستاتوس": "pynautobot.core.api.Api.status",
    "بيناوتوبوت_كور_ابي_ابي_وبينابي": "pynautobot.core.api.Api.openapi",
    "بيناوتوبوت_كور_جرافقل_جراف_QL_استثناء": "pynautobot.core.graphql.GraphQLException",
    "بيناوتوبوت_كور_جرافقل_جراف_QL_ريكورد": "pynautobot.core.graphql.GraphQLRecord",
    "بيناوتوبوت_كور_جرافقل_جراف_QL_كويري": "pynautobot.core.graphql.GraphQLQuery",
    "بيناوتوبوت_كور_جرافقل_جراف_QL_كويري_كويري": "pynautobot.core.graphql.GraphQLQuery.query",
    "بيناوتوبوت_كور_ريسبونس_جسون_فيلد": "pynautobot.core.response.JsonField",
    "بيناوتوبوت_كور_ريسبونس_جلب_ريتورن": "pynautobot.core.response.get_return",
    "بيناوتوبوت_كور_ريسبونس_ريكورد": "pynautobot.core.response.Record",
    "بيناوتوبوت_كور_ريسبونس_ريكورد_احذف": "pynautobot.core.response.Record.delete",
    "بيناوتوبوت_كور_ريسبونس_ريكورد_حدّث": "pynautobot.core.response.Record.update",
    "بيناوتوبوت_كور_ريسبونس_ريكورد_ساف": "pynautobot.core.response.Record.save",
    "بيناوتوبوت_كور_ريسبونس_ريكورد_سيرياليز": "pynautobot.core.response.Record.serialize",
    "بيناوتوبوت_كور_ريسبونس_ريكورد_فول_ديتيلس": "pynautobot.core.response.Record.full_details",
    "بيناوتوبوت_كور_ريسبونس_ريكورد_وبداتيس": "pynautobot.core.response.Record.updates",
    "بيناوتوبوت_كور_كويري_الوكاتيون_خطأ": "pynautobot.core.query.AllocationError",
    "بيناوتوبوت_كور_كويري_ريتريس_يكسهاوستيد_خطأ": "pynautobot.core.query.RetriesExhaustedError",
    "بيناوتوبوت_كور_كويري_ريكويست": "pynautobot.core.query.Request",
    "بيناوتوبوت_كور_كويري_ريكويست_احذف": "pynautobot.core.query.Request.delete",
    "بيناوتوبوت_كور_كويري_ريكويست_باتش": "pynautobot.core.query.Request.patch",
    "بيناوتوبوت_كور_كويري_ريكويست_بوت": "pynautobot.core.query.Request.put",
    "بيناوتوبوت_كور_كويري_ريكويست_بوست": "pynautobot.core.query.Request.post",
    "بيناوتوبوت_كور_كويري_ريكويست_جلب": "pynautobot.core.query.Request.get",
    "بيناوتوبوت_كور_كويري_ريكويست_جلب_ستاتوس": "pynautobot.core.query.Request.get_status",
    "بيناوتوبوت_كور_كويري_ريكويست_جلب_عدد": "pynautobot.core.query.Request.get_count",
    "بيناوتوبوت_كور_كويري_ريكويست_جلب_فيرسيون": "pynautobot.core.query.Request.get_version",
    "بيناوتوبوت_كور_كويري_ريكويست_جلب_وبينابي": "pynautobot.core.query.Request.get_openapi",
    "بيناوتوبوت_كور_كويري_ريكويست_خطأ": "pynautobot.core.query.RequestError",
    "بيناوتوبوت_كور_كويري_ريكويست_خطأ_فروم_استثناء": "pynautobot.core.query.RequestErrorFromException",
    "بيناوتوبوت_كور_كويري_ريكويست_خيارات": "pynautobot.core.query.Request.options",
    "بيناوتوبوت_كور_كويري_ريكويست_كونكورينت_جلب": "pynautobot.core.query.Request.concurrent_get",
    "بيناوتوبوت_كور_كويري_ريكويست_نورماليز_ورل": "pynautobot.core.query.Request.normalize_url",
    "بيناوتوبوت_كور_كويري_كالك_باجيس": "pynautobot.core.query.calc_pages",
    "بيناوتوبوت_كور_كويري_كونتينت_خطأ": "pynautobot.core.query.ContentError",
    "بيناوتوبوت_كور_معدل_حد_معدل_حد": "pynautobot.core.rate_limit.RateLimit",
    "بيناوتوبوت_كور_معدل_حد_معدل_حد_فروم_هيديرس": "pynautobot.core.rate_limit.RateLimit.from_headers",
    "بيناوتوبوت_كور_وتيل_هاشابليديكت": "pynautobot.core.util.Hashabledict",
    "بيناوتوبوت_كور_يندبوينت_RO_ديتيل_يندبوينت": "pynautobot.core.endpoint.RODetailEndpoint",
    "بيناوتوبوت_كور_يندبوينت_RO_ديتيل_يندبوينت_إنشاء": "pynautobot.core.endpoint.RODetailEndpoint.create",
    "بيناوتوبوت_كور_يندبوينت_جرافقل_يندبوينت": "pynautobot.core.endpoint.GraphqlEndpoint",
    "بيناوتوبوت_كور_يندبوينت_جرافقل_يندبوينت_شغّل": "pynautobot.core.endpoint.GraphqlEndpoint.run",
    "بيناوتوبوت_كور_يندبوينت_جوبس_يندبوينت": "pynautobot.core.endpoint.JobsEndpoint",
    "بيناوتوبوت_كور_يندبوينت_جوبس_يندبوينت_شغّل": "pynautobot.core.endpoint.JobsEndpoint.run",
    "بيناوتوبوت_كور_يندبوينت_جوبس_يندبوينت_شغّل_اند_انتظار": "pynautobot.core.endpoint.JobsEndpoint.run_and_wait",
    "بيناوتوبوت_كور_يندبوينت_ديتيل_يندبوينت": "pynautobot.core.endpoint.DetailEndpoint",
    "بيناوتوبوت_كور_يندبوينت_ديتيل_يندبوينت_إنشاء": "pynautobot.core.endpoint.DetailEndpoint.create",
    "بيناوتوبوت_كور_يندبوينت_ديتيل_يندبوينت_قائمة": "pynautobot.core.endpoint.DetailEndpoint.list",
    "بيناوتوبوت_كور_يندبوينت_ريسبونس_لودير": "pynautobot.core.endpoint.response_loader",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت": "pynautobot.core.endpoint.Endpoint",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_إنشاء": "pynautobot.core.endpoint.Endpoint.create",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_احذف": "pynautobot.core.endpoint.Endpoint.delete",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_بولك_حدّث": "pynautobot.core.endpoint.Endpoint.bulk_update",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_تشويسيس": "pynautobot.core.endpoint.Endpoint.choices",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_جلب": "pynautobot.core.endpoint.Endpoint.get",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_حدّث": "pynautobot.core.endpoint.Endpoint.update",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_صفّي": "pynautobot.core.endpoint.Endpoint.filter",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_عدد": "pynautobot.core.endpoint.Endpoint.count",
    "بيناوتوبوت_كور_يندبوينت_يندبوينت_كل": "pynautobot.core.endpoint.Endpoint.all",
    "بيناوتوبوت_موديلس_دسيم_R_وس": "pynautobot.models.dcim.RUs",
    "بيناوتوبوت_موديلس_دسيم_بلاتفورمس": "pynautobot.models.dcim.Platforms",
    "بيناوتوبوت_موديلس_دسيم_بوير_اوتليتس": "pynautobot.models.dcim.PowerOutlets",
    "بيناوتوبوت_موديلس_دسيم_بوير_بورتس": "pynautobot.models.dcim.PowerPorts",
    "بيناوتوبوت_موديلس_دسيم_تراسيبل_ريكورد": "pynautobot.models.dcim.TraceableRecord",
    "بيناوتوبوت_موديلس_دسيم_تراسيبل_ريكورد_تراك": "pynautobot.models.dcim.TraceableRecord.trace",
    "بيناوتوبوت_موديلس_دسيم_تيرميناتيون": "pynautobot.models.dcim.Termination",
    "بيناوتوبوت_موديلس_دسيم_ديفيسيس": "pynautobot.models.dcim.Devices",
    "بيناوتوبوت_موديلس_دسيم_ديفيك_أنواع": "pynautobot.models.dcim.DeviceTypes",
    "بيناوتوبوت_موديلس_دسيم_راك_ريسيرفاتيونس": "pynautobot.models.dcim.RackReservations",
    "بيناوتوبوت_موديلس_دسيم_راكس": "pynautobot.models.dcim.Racks",
    "بيناوتوبوت_موديلس_دسيم_رير_بورتس": "pynautobot.models.dcim.RearPorts",
    "بيناوتوبوت_موديلس_دسيم_فرونت_بورتس": "pynautobot.models.dcim.FrontPorts",
    "بيناوتوبوت_موديلس_دسيم_فيرتوال_تشاسيس": "pynautobot.models.dcim.VirtualChassis",
    "بيناوتوبوت_موديلس_دسيم_كابليس": "pynautobot.models.dcim.Cables",
    "بيناوتوبوت_موديلس_دسيم_كونترولير_ماناجيد_ديفيك_جراوبس": "pynautobot.models.dcim.ControllerManagedDeviceGroups",
    "بيناوتوبوت_موديلس_دسيم_كونتروليرس": "pynautobot.models.dcim.Controllers",
    "بيناوتوبوت_موديلس_دسيم_كونسول_بورتس": "pynautobot.models.dcim.ConsolePorts",
    "بيناوتوبوت_موديلس_دسيم_كونسول_سيرفير_بورتس": "pynautobot.models.dcim.ConsoleServerPorts",
    "بيناوتوبوت_موديلس_دسيم_كونيكتيد_يندبوينت": "pynautobot.models.dcim.ConnectedEndpoint",
    "بيناوتوبوت_موديلس_دسيم_ينتيرفاسيس": "pynautobot.models.dcim.Interfaces",
    "بيناوتوبوت_موديلس_دسيم_ينتيرفاك_كونيكتيون": "pynautobot.models.dcim.InterfaceConnection",
    "بيناوتوبوت_موديلس_دسيم_ينتيرفاك_كونيكتيونس": "pynautobot.models.dcim.InterfaceConnections",
    "بيناوتوبوت_موديلس_سيركويتس_سيركويت_تيرميناتيونس": "pynautobot.models.circuits.CircuitTerminations",
    "بيناوتوبوت_موديلس_سيركويتس_سيركويتس": "pynautobot.models.circuits.Circuits",
    "بيناوتوبوت_موديلس_فيرتواليزاتيون_فيرتوال_ماتشينيس": "pynautobot.models.virtualization.VirtualMachines",
    "بيناوتوبوت_موديلس_كلاود_كلاود_ريساورك_أنواع": "pynautobot.models.cloud.CloudResourceTypes",
    "بيناوتوبوت_موديلس_كلاود_كلاود_سيرفيسيس": "pynautobot.models.cloud.CloudServices",
    "بيناوتوبوت_موديلس_كلاود_كلاود_نيتوركس": "pynautobot.models.cloud.CloudNetworks",
    "بيناوتوبوت_موديلس_وسيرس_بيرميسيونس": "pynautobot.models.users.Permissions",
    "بيناوتوبوت_موديلس_وسيرس_وسيرس": "pynautobot.models.users.Users",
    "بيناوتوبوت_موديلس_يبام_بريفيكسيس": "pynautobot.models.ipam.Prefixes",
    "بيناوتوبوت_موديلس_يبام_يب_ادريسيس": "pynautobot.models.ipam.IpAddresses",
    "بيناوتوبوت_موديلس_يكستراس_إعداد_كونتيكستس": "pynautobot.models.extras.ConfigContexts",
    "بيناوتوبوت_موديلس_يكستراس_جرافقل_كويريس": "pynautobot.models.extras.GraphqlQueries",
    "بيناوتوبوت_موديلس_يكستراس_جرافقل_كويريس_شغّل": "pynautobot.models.extras.GraphqlQueries.run",
    "بيناوتوبوت_موديلس_يكستراس_جوب_ريسولتس": "pynautobot.models.extras.JobResults",
    "بيناوتوبوت_موديلس_يكستراس_جوبس": "pynautobot.models.extras.Jobs",
    "بيناوتوبوت_موديلس_يكستراس_جوبس_شغّل": "pynautobot.models.extras.Jobs.run",
    "بيناوتوبوت_موديلس_يكستراس_جيت_ريبوسيتوريس": "pynautobot.models.extras.GitRepositories",
    "بيناوتوبوت_موديلس_يكستراس_ديناميك_جراوبس": "pynautobot.models.extras.DynamicGroups",
    "بيناوتوبوت_موديلس_يكستراس_ريلاتيونشيبس": "pynautobot.models.extras.Relationships",
    "بيناوتوبوت_موديلس_يكستراس_سافيد_عروض": "pynautobot.models.extras.SavedViews",
    "بيناوتوبوت_موديلس_يكستراس_سيكريتس": "pynautobot.models.extras.Secrets",
    "بيناوتوبوت_موديلس_يكستراس_كوستوم_فيلد_تشويسيس": "pynautobot.models.extras.CustomFieldChoices",
    "بيناوتوبوت_موديلس_يكستراس_كوستوم_فيلدس": "pynautobot.models.extras.CustomFields",
    "بيناوتوبوت_موديلس_يكستراس_وبجيكت_تشانجيس": "pynautobot.models.extras.ObjectChanges",
    "بيناوتوبوت_موديلس_يكستراس_يكستيرنال_ينتيجراتيونس": "pynautobot.models.extras.ExternalIntegrations",
}

PYNAUTOBOT_CONSTS = {
}

IMPORT_MODULES = ['pynautobot', 'pynautobot.core.api', 'pynautobot.core.app', 'pynautobot.core.endpoint', 'pynautobot.core.graphql', 'pynautobot.core.query', 'pynautobot.core.rate_limit', 'pynautobot.core.response', 'pynautobot.core.util', 'pynautobot.models.circuits', 'pynautobot.models.cloud', 'pynautobot.models.dcim', 'pynautobot.models.extras', 'pynautobot.models.ipam', 'pynautobot.models.users', 'pynautobot.models.virtualization']
IMPORT_CHECK = r"(?<![\w.])(?:pynautobot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYNAUTOBOT_HELP = [
    "# pynautobot - مكتبة pynautobot للغة APL",
]

_PYNAUTOBOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pynautobot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYNAUTOBOT_CONSTS:
        return PYNAUTOBOT_CONSTS[word]
    if word in PYNAUTOBOT_FUNCS:
        return PYNAUTOBOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYNAUTOBOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYNAUTOBOT_TOKEN.sub(_pynautobot_replace, text)
