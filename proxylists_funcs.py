"""مولّد تلقائياً — مكتبة proxylists لـ APL.

مكتبة proxylists للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية proxylists، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PROXYLISTS_FUNCS = {
    "باي_موجة_ثالثة_بروكسي_قائمة": "proxylists.proxy_list",
    "باي_موجة_ثالثة_بروكسيس_بروكسيدب_بروكسي_DB": "proxylists.proxies.proxydb.ProxyDB",
    "باي_موجة_ثالثة_بروكسيس_بروكسيدب_بروكسي_DB_جلب_بروكسيس": "proxylists.proxies.proxydb.ProxyDB.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_بروكسيورلد_بروكسي_ورلد": "proxylists.proxies.proxyworld.ProxyWorld",
    "باي_موجة_ثالثة_بروكسيس_بروكسيورلد_بروكسي_ورلد_جلب_بروكسيس": "proxylists.proxies.proxyworld.ProxyWorld.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_جيونود_جيونود": "proxylists.proxies.geonode.Geonode",
    "باي_موجة_ثالثة_بروكسيس_جيونود_جيونود_جلب_قائمة": "proxylists.proxies.geonode.Geonode.get_list",
    "باي_موجة_ثالثة_بروكسيس_جيونود_جيونود_فري": "proxylists.proxies.geonode.GeonodeFree",
    "باي_موجة_ثالثة_بروكسيس_جيونود_جيونود_فري_جلب_بروكسيس": "proxylists.proxies.geonode.GeonodeFree.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_ديكودو_ديكودو": "proxylists.proxies.decodo.Decodo",
    "باي_موجة_ثالثة_بروكسيس_ديكودو_ديكودو_تشيك_بروكسي": "proxylists.proxies.decodo.Decodo.check_proxy",
    "باي_موجة_ثالثة_بروكسيس_ديكودو_ديكودو_جلب_بروكسيس": "proxylists.proxies.decodo.Decodo.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_ديكودو_ديكودو_جلب_قائمة": "proxylists.proxies.decodo.Decodo.get_list",
    "باي_موجة_ثالثة_بروكسيس_سبيس_سبيس_واحد": "proxylists.proxies.spys.SpysOne",
    "باي_موجة_ثالثة_بروكسيس_سبيس_سبيس_واحد_جلب_بروكسيس": "proxylists.proxies.spys.SpysOne.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_سمارت_سمارت_بروكسي": "proxylists.proxies.smart.SmartProxy",
    "باي_موجة_ثالثة_بروكسيس_سمارت_سمارت_بروكسي_جلب_قائمة": "proxylists.proxies.smart.SmartProxy.get_list",
    "باي_موجة_ثالثة_بروكسيس_سيرفير_بروكسي_سيرفير": "proxylists.proxies.server.ProxyServer",
    "باي_موجة_ثالثة_بروكسيس_سيرفير_بروكسي_سيرفير_جلب_بروكسي_قائمة": "proxylists.proxies.server.ProxyServer.get_proxy_list",
    "باي_موجة_ثالثة_بروكسيس_سيرفير_بروكسي_سيرفير_جلب_بروكسيس": "proxylists.proxies.server.ProxyServer.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_سيرفير_بروكسي_سيرفير_جلب_قائمة": "proxylists.proxies.server.ProxyServer.get_list",
    "باي_موجة_ثالثة_بروكسيس_فريبروكسي_فري_بروكسي": "proxylists.proxies.freeproxy.FreeProxy",
    "باي_موجة_ثالثة_بروكسيس_فريبروكسي_فري_بروكسي_جلب_بروكسيس": "proxylists.proxies.freeproxy.FreeProxy.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_كونيكتيونس_تشيك_ادريس": "proxylists.proxies.connections.check_address",
    "باي_موجة_ثالثة_بروكسيس_كونيكتيونس_تشيك_هوست": "proxylists.proxies.connections.check_host",
    "باي_موجة_ثالثة_بروكسيس_هيديمي_هيديمي": "proxylists.proxies.hidemy.Hidemy",
    "باي_موجة_ثالثة_بروكسيس_هيديمي_هيديمي_جلب_بروكسيس": "proxylists.proxies.hidemy.Hidemy.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_وكسيلابس_وكسيلابس": "proxylists.proxies.oxylabs.Oxylabs",
    "باي_موجة_ثالثة_بروكسيس_وكسيلابس_وكسيلابس_جلب_بروكسيس": "proxylists.proxies.oxylabs.Oxylabs.get_proxies",
    "باي_موجة_ثالثة_بروكسيس_وكسيلابس_وكسيلابس_جلب_قائمة": "proxylists.proxies.oxylabs.Oxylabs.get_list",
    "باي_موجة_ثالثة_جلب_بروكسيس": "proxylists.get_proxies",
}

PROXYLISTS_CONSTS = {
}

IMPORT_MODULES = ['proxylists', 'proxylists.proxies.connections', 'proxylists.proxies.decodo', 'proxylists.proxies.freeproxy', 'proxylists.proxies.geonode', 'proxylists.proxies.hidemy', 'proxylists.proxies.oxylabs', 'proxylists.proxies.proxydb', 'proxylists.proxies.proxyworld', 'proxylists.proxies.server', 'proxylists.proxies.smart', 'proxylists.proxies.spys']
IMPORT_CHECK = r"(?<![\w.])(?:proxylists)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PROXYLISTS_HELP = [
    "# proxylists - مكتبة proxylists للغة APL",
]

_PROXYLISTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _proxylists_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PROXYLISTS_CONSTS:
        return PROXYLISTS_CONSTS[word]
    if word in PROXYLISTS_FUNCS:
        return PROXYLISTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PROXYLISTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PROXYLISTS_TOKEN.sub(_proxylists_replace, text)
