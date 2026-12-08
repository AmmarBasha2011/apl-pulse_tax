# مكتبة pulse_tax للغة APL

مكتبة pulse_tax للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pulse_tax`.

## التثبيت

```
عمار مكتبة تحميل pulse_tax
```

أو من داخل مشروعك:

```apl
استورد pulse_tax
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pulse_tax`، فلازم تكون متسطبة:

```
pip install pulse-tax
```

## الكلمات اللي بتضيفها

**40 عنصراً عربياً** (الدوال: 32، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بولس_تاكس_كلي_بويلد_كوليكتورس` | `pulse_tax.cli.build_collectors` | دالة |
| `بولس_تاكس_كلي_حمّل_إعداد` | `pulse_tax.cli.load_config` | دالة |
| `بولس_تاكس_كلي_كمد_يكسبورت` | `pulse_tax.cli.cmd_export` | دالة |
| `بولس_تاكس_كلي_كمد_ينيت` | `pulse_tax.cli.cmd_init` | دالة |
| `بولس_تاكس_كلي_مين` | `pulse_tax.cli.main` | دالة |
| `بولس_تاكس_كوليكتور_تاكس_كوليكتور` | `pulse_tax.collector.TaxCollector` | دالة |
| `بولس_تاكس_كوليكتور_تاكس_كوليكتور_أضف_يكستشانج` | `pulse_tax.collector.TaxCollector.add_exchange` | دالة |
| `بولس_تاكس_كوليكتور_تاكس_كوليكتور_كوليكت` | `pulse_tax.collector.TaxCollector.collect` | دالة |
| `بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور` | `pulse_tax.collectors.bybit.BybitCollector` | دالة |
| `بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور_جلب_تراديس` | `pulse_tax.collectors.bybit.BybitCollector.get_trades` | دالة |
| `بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور_جلب_ترانسفيرس` | `pulse_tax.collectors.bybit.BybitCollector.get_transfers` | دالة |
| `بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور` | `pulse_tax.collectors.binance.BinanceCollector` | دالة |
| `بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_جلب_تراديس` | `pulse_tax.collectors.binance.BinanceCollector.get_trades` | دالة |
| `بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_جلب_ترانسفيرس` | `pulse_tax.collectors.binance.BinanceCollector.get_transfers` | دالة |
| `بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_جلب_يكستشانج_سيمبولس` | `pulse_tax.collectors.binance.BinanceCollector.get_exchange_symbols` | دالة |
| `بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور` | `pulse_tax.collectors.kraken.KrakenCollector` | دالة |
| `بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور_جلب_تراديس` | `pulse_tax.collectors.kraken.KrakenCollector.get_trades` | دالة |
| `بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور_جلب_ترانسفيرس` | `pulse_tax.collectors.kraken.KrakenCollector.get_transfers` | دالة |
| `بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور` | `pulse_tax.collectors.okx.OKXCollector` | دالة |
| `بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور_جلب_تراديس` | `pulse_tax.collectors.okx.OKXCollector.get_trades` | دالة |
| `بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور_جلب_ترانسفيرس` | `pulse_tax.collectors.okx.OKXCollector.get_transfers` | دالة |
| `بولس_تاكس_موديلس_تاكس_ريبورت` | `pulse_tax.models.TaxReport` | دالة |
| `بولس_تاكس_موديلس_تراد` | `pulse_tax.models.Trade` | دالة |
| `بولس_تاكس_موديلس_تراد_إلى_قاموس` | `pulse_tax.models.Trade.to_dict` | دالة |
| `بولس_تاكس_موديلس_ترانسفير` | `pulse_tax.models.Transfer` | دالة |
| `بولس_تاكس_موديلس_ترانسفير_إلى_قاموس` | `pulse_tax.models.Transfer.to_dict` | دالة |
| `بولس_تاكس_يكسبورتيرس_جسون_يكسبورت_JSON_يكسبورتير` | `pulse_tax.exporters.json_export.JSONExporter` | دالة |
| `بولس_تاكس_يكسبورتيرس_جسون_يكسبورت_JSON_يكسبورتير_يكسبورت` | `pulse_tax.exporters.json_export.JSONExporter.export` | دالة |
| `بولس_تاكس_يكسبورتيرس_كوينتراكير_كوين_تراكير_يكسبورتير` | `pulse_tax.exporters.cointracker.CoinTrackerExporter` | دالة |
| `بولس_تاكس_يكسبورتيرس_كوينتراكير_كوين_تراكير_يكسبورتير_يكسبورت` | `pulse_tax.exporters.cointracker.CoinTrackerExporter.export` | دالة |
| `بولس_تاكس_يكسبورتيرس_كوينلي_كوينلي_يكسبورتير` | `pulse_tax.exporters.koinly.KoinlyExporter` | دالة |
| `بولس_تاكس_يكسبورتيرس_كوينلي_كوينلي_يكسبورتير_يكسبورت` | `pulse_tax.exporters.koinly.KoinlyExporter.export` | دالة |
| `بولس_تاكس_كوليكتورس_بيبيت_BYBIT_BASE` | `pulse_tax.collectors.bybit.BYBIT_BASE` | ثابت |
| `بولس_تاكس_كوليكتورس_بيبيت_بيبيت_كوليكتور_يكستشانج` | `pulse_tax.collectors.bybit.BybitCollector.EXCHANGE` | ثابت |
| `بولس_تاكس_كوليكتورس_بينانك_بينانك_BASE` | `pulse_tax.collectors.binance.BINANCE_BASE` | ثابت |
| `بولس_تاكس_كوليكتورس_بينانك_بينانك_كوليكتور_يكستشانج` | `pulse_tax.collectors.binance.BinanceCollector.EXCHANGE` | ثابت |
| `بولس_تاكس_كوليكتورس_كراكين_كراكين_BASE` | `pulse_tax.collectors.kraken.KRAKEN_BASE` | ثابت |
| `بولس_تاكس_كوليكتورس_كراكين_كراكين_كوليكتور_يكستشانج` | `pulse_tax.collectors.kraken.KrakenCollector.EXCHANGE` | ثابت |
| `بولس_تاكس_كوليكتورس_وكس_OKX_BASE` | `pulse_tax.collectors.okx.OKX_BASE` | ثابت |
| `بولس_تاكس_كوليكتورس_وكس_OKX_كوليكتور_يكستشانج` | `pulse_tax.collectors.okx.OKXCollector.EXCHANGE` | ثابت |
