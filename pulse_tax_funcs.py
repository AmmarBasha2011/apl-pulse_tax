"""مولّد تلقائياً — مكتبة pulse_tax لـ APL.

مكتبة pulse_tax للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pulse_tax، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PULSE_TAX_FUNCS = {
    "بولس_تاكس_كلي_بويلد_كوليكتورس": "pulse_tax.cli.build_collectors",
    "بولس_تاكس_كلي_حمّل_إعداد": "pulse_tax.cli.load_config",
    "بولس_تاكس_كلي_كمد_يكسبورت": "pulse_tax.cli.cmd_export",
    "بولس_تاكس_كلي_كمد_ينيت": "pulse_tax.cli.cmd_init",
    "بولس_تاكس_كلي_مين": "pulse_tax.cli.main",
    "بولس_تاكس_كوليكتور_تاكس_كوليكتور": "pulse_tax.collector.TaxCollector",
    "بولس_تاكس_كوليكتور_تاكس_كوليكتور_أضف_يكستشانج": "pulse_tax.collector.TaxCollector.add_exchange",
    "بولس_تاكس_كوليكتور_تاكس_كوليكتور_كوليكت": "pulse_tax.collector.TaxCollector.collect",
    "بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور": "pulse_tax.collectors.bybit.BybitCollector",
    "بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور_جلب_تراديس": "pulse_tax.collectors.bybit.BybitCollector.get_trades",
    "بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور_جلب_ترانسفيرس": "pulse_tax.collectors.bybit.BybitCollector.get_transfers",
    "بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور": "pulse_tax.collectors.binance.BinanceCollector",
    "بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_جلب_تراديس": "pulse_tax.collectors.binance.BinanceCollector.get_trades",
    "بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_جلب_ترانسفيرس": "pulse_tax.collectors.binance.BinanceCollector.get_transfers",
    "بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_جلب_يكستشانج_سيمبولس": "pulse_tax.collectors.binance.BinanceCollector.get_exchange_symbols",
    "بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور": "pulse_tax.collectors.kraken.KrakenCollector",
    "بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور_جلب_تراديس": "pulse_tax.collectors.kraken.KrakenCollector.get_trades",
    "بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور_جلب_ترانسفيرس": "pulse_tax.collectors.kraken.KrakenCollector.get_transfers",
    "بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور": "pulse_tax.collectors.okx.OKXCollector",
    "بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور_جلب_تراديس": "pulse_tax.collectors.okx.OKXCollector.get_trades",
    "بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور_جلب_ترانسفيرس": "pulse_tax.collectors.okx.OKXCollector.get_transfers",
    "بولس_تاكس_موديلس_تاكس_ريبورت": "pulse_tax.models.TaxReport",
    "بولس_تاكس_موديلس_تراد": "pulse_tax.models.Trade",
    "بولس_تاكس_موديلس_تراد_إلى_قاموس": "pulse_tax.models.Trade.to_dict",
    "بولس_تاكس_موديلس_ترانسفير": "pulse_tax.models.Transfer",
    "بولس_تاكس_موديلس_ترانسفير_إلى_قاموس": "pulse_tax.models.Transfer.to_dict",
    "بولس_تاكس_يكسبورتيرس_جسون_يكسبورت_JSON_يكسبورتير": "pulse_tax.exporters.json_export.JSONExporter",
    "بولس_تاكس_يكسبورتيرس_جسون_يكسبورت_JSON_يكسبورتير_يكسبورت": "pulse_tax.exporters.json_export.JSONExporter.export",
    "بولس_تاكس_يكسبورتيرس_كوينتراكير_كوين_تراكير_يكسبورتير": "pulse_tax.exporters.cointracker.CoinTrackerExporter",
    "بولس_تاكس_يكسبورتيرس_كوينتراكير_كوين_تراكير_يكسبورتير_يكسبورت": "pulse_tax.exporters.cointracker.CoinTrackerExporter.export",
    "بولس_تاكس_يكسبورتيرس_كوينلي_كوينلي_يكسبورتير": "pulse_tax.exporters.koinly.KoinlyExporter",
    "بولس_تاكس_يكسبورتيرس_كوينلي_كوينلي_يكسبورتير_يكسبورت": "pulse_tax.exporters.koinly.KoinlyExporter.export",
}

PULSE_TAX_CONSTS = {
    "بولس_تاكس_كوليكتورس_بيبيت_BYBIT_BASE": "pulse_tax.collectors.bybit.BYBIT_BASE",
    "بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور_يكستشانج": "pulse_tax.collectors.bybit.BybitCollector.EXCHANGE",
    "بولس_تاكس_كوليكتورس_بينانك_بينانك_BASE": "pulse_tax.collectors.binance.BINANCE_BASE",
    "بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_يكستشانج": "pulse_tax.collectors.binance.BinanceCollector.EXCHANGE",
    "بولس_تاكس_كوليكتورس_كراكين_كراكين_BASE": "pulse_tax.collectors.kraken.KRAKEN_BASE",
    "بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور_يكستشانج": "pulse_tax.collectors.kraken.KrakenCollector.EXCHANGE",
    "بولس_تاكس_كوليكتورس_وكس_OKX_BASE": "pulse_tax.collectors.okx.OKX_BASE",
    "بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور_يكستشانج": "pulse_tax.collectors.okx.OKXCollector.EXCHANGE",
}

IMPORT_MODULES = ['pulse_tax', 'pulse_tax.cli', 'pulse_tax.collector', 'pulse_tax.collectors.binance', 'pulse_tax.collectors.bybit', 'pulse_tax.collectors.kraken', 'pulse_tax.collectors.okx', 'pulse_tax.exporters.cointracker', 'pulse_tax.exporters.json_export', 'pulse_tax.exporters.koinly', 'pulse_tax.models']
IMPORT_CHECK = r"(?<![\w.])(?:pulse_tax)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PULSE_TAX_HELP = [
    "# pulse_tax - مكتبة pulse_tax للغة APL",
]

_PULSE_TAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pulse_tax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PULSE_TAX_CONSTS:
        return PULSE_TAX_CONSTS[word]
    if word in PULSE_TAX_FUNCS:
        return PULSE_TAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PULSE_TAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PULSE_TAX_TOKEN.sub(_pulse_tax_replace, text)
