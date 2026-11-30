---
type: research
created: 2026-11-11
author: Agent tax-fees
---

# Israel tax and fees for the mother's exit sale (researched 2026-11-11)

Confidence tags: **high** = primary text read (statute, regulation, Supreme Court decision). **medium** = professional secondary source read, or primary text relayed second-hand. **low** = single blog, forum, or inference.
Raw downloads: `C:\Users\jep\.claude\jobs\4828e83c\tmp\taxdl\` (text copies of every page cited). ONE ZERO detail: `C:\Users\jep\.claude\jobs\4828e83c\tmp\onezero-fees-raw.md`.

## 0. Three facts that change today's plan

0.1 **The dollar ROSE since purchase, on the rate the tax uses.** Bank of Israel representative rate (שער יציג), fetched today from the BOI public API: 2026-01-29 = 3.086. 2026-09-10 = 3.023. 2026-10-20 = 3.106. 2026-11-10 = 3.161 (latest published). The account's "about 3.07" and "about 3.097" look like conversion rates paid, which include the bank's spread; the tax computation uses the representative rate (source 2.5). So the live case is "rate up", and the shekel-strengthening case applies only if today's rate prints below 3.023 (Sept lots) or 3.086 (GOOGL January lot). Confidence: high on the BOI numbers, medium on which day's rate ONE ZERO picks for an evening US trade.
- Source: https://boi.org.il/PublicApi/GetExchangeRate?key=USD and https://edge.boi.gov.il/FusionEdgeServer/sdmx/v2/data/dataflow/BOI.STATISTICS/EXR/1.0/RER_USD_ILS (fetched 2026-11-11).

0.2 **Today is Veterans Day in the US.** Meitav Trade's site notice: "ביום רביעי ה-11.11.26 יחול יום הווטרנים בארה"ב. ביום זה לא תבוצענה המרות ומשיכות במטבע דולר ארה"ב ... המסחר בוולסטריט יתקיים כרגיל" = "On Wednesday 11.11.26, US Veterans Day, no conversions or withdrawals in US dollars will be executed; Wall Street trading runs as usual." Whether ONE ZERO also blocks USD conversion today: unverified. Expect the USD to ILS leg on 2026-11-12 or later.
- Source: https://www.meitav.co.il/trade/financial_info/stock-exchange-tax-return/ (site banner, live 2026-11-11). Confidence: medium for Meitav, low for ONE ZERO.

0.3 **The $24 / 0.30% charge is the list price of ONE ZERO's ZERO track; the +ONE track gives 10 free trades a month and 0% conversion.** Details in section 6. Unverified against the bank's own PDF (Cloudflare blocks scripted reads).

## 1. Capital gains tax rate, 2026

1.1 25% on the real gain (רווח הון ריאלי) for an individual on listed securities, foreign included; 30% for a substantial shareholder (10%+). Confidence: high.
- Regulation 2(a), תקנות מס הכנסה (ניכוי מתמורה, מתשלום או מרווח הון במכירת נייר ערך...), התשס"ג-2002: "חייב המשלם למוכר שהוא יחיד תמורה במכירת ניירות ערך, ינכה מס בשיעור של 25% מרווח ההון הריאלי" = "A payer paying an individual seller proceeds from a securities sale shall withhold 25% of the real capital gain." https://he.wikisource.org/wiki/תקנות_מס_הכנסה_(ניכוי_מתמורה,_מתשלום_או_מרווח_הון_במכירת_נייר_ערך,_במכירת_יחידה_בקרן_נאמנות_או_בעסקה_עתידית) (text current to the 2018 amendment; page edited 2026-02-19).
- 2026 rate table, Efraty CPA: capital gain 25% / 28% / 30% by income band. https://www.efraty.com/?p=5368 (2026).

1.2 Surtax (מס יסף): 3% on taxable income above ₪721,560 a year; from 2025 an extra 2% on capital-source income above the threshold (5% total); threshold frozen 2025 to 2027. Confidence: medium (three secondary sources; no Tax Authority page could be read, gov.il and Kol Zchut returned 403).
- "תקרת 721,560 שקל הוקפאה לשנים 2025-2027" = "the ₪721,560 threshold was frozen for 2025-2027." https://moneyplan.co.il/?p=36548 (2026).
- "החל מ-2025 חל מס יסף נוסף בשיעור 2% החל על הכנסה חייבת ממקור הוני העולה על סכום תקרת הפטור" https://protocol.co.il/high-income-tax/ (2026 edition).
- Conflict, unresolved: Efraty's 2026 table puts the 30% band at capital-source income above about ₪1.44M, the other two put the full 5% right above ₪721,560.
- Effect today: none unless the account holder's 2026 taxable income passes ₪721,560. Banks do not withhold surtax.

## 2. How the taxable gain is computed on a USD security

2.1 Statute. Gain is computed in ILS. Tax applies to the real gain = nominal gain minus the inflationary amount, and for an individual's foreign-currency security the "index" is the exchange rate. Confidence: high.
- Section 88, definition of "מדד": "על אף האמור, לענין נייר ערך בידי יחיד, הנקוב במטבע חוץ או שערכו צמוד למטבע חוץ, יראו את שער המטבע כמדד" = "for a security held by an individual, denominated in or linked to foreign currency, the currency rate is treated as the index." Quoted in Supreme Court decision דנ"א 7517/16 (below) and in the Ordinance copy at https://www.efraty.com/?p=706.
- Section 91: tax only on "ריווח ההון הריאלי". "סכום אינפלציוני" = "חלק ריווח ההון השווה לסכום שבו עולה יתרת המחיר המקורי המתואם על יתרת המחיר המקורי" (the part of the gain by which the rate-adjusted cost exceeds the cost).

2.2 Rate ROSE between purchase and sale (the live case today). FX gain is exempt. Real gain = nominal ILS gain minus cost x (R1 - R0) = (USD proceeds - USD cost) x R1. Confidence: high.
- Meitav worked example: bought $10,000 at 4.00, sold $12,000 at 4.10. Nominal gain ₪9,200, FX part ₪1,000, real gain ₪8,200, tax ₪2,050. Same source: USD loss with rate up (sold $9,000 at 4.2): "מאחר שנוצר הפסד לכן לא ישולם מס, והרווח משינוי בשער החליפין פטור ממס" (no tax; the FX gain is exempt). https://www.meitav.co.il/trade/financial_info/stock-exchange-tax-return/ (undated guide, live 2026-11-11).
- USD loss with rate up: the recognised loss is the nominal ILS loss (Supreme Court summary: "במציאות של הפסד הון בזמן עליית מדד ההפסד המוכר בקיזוז ... הוא הנומינלי"). It is smaller than USD loss x R1, and it is zero when the FX rise outweighs the USD loss.

2.3 Rate FELL (shekel strengthened), stock UP in USD. **The FX decline does reduce the taxable gain: tax falls on the nominal ILS gain, proceeds x R1 minus cost x R0. The gain is NOT floored at the USD gain x R1.** No "negative inflationary amount" is added. If the nominal ILS result is a loss while the USD result is a gain: no tax and no deductible loss. Confidence: high.
- Supreme Court, דנ"א 7517/16 and 7524/16 מוזס נ' פקיד שומה למפעלים גדולים, President Naor, 3.8.2017, para 17: "מקרה של ירידת מדד ורווח הון, שבו הרווח הממוסה הוא הרווח הנומינלי המצומצם יותר (הסכום השקלי שבו עולה התמורה על המחיר המקורי), שכן ... אין להתחשב ב'סכום אינפלציוני שלילי' בעת חישוב הרווח" = "index down and a gain: the taxed gain is the smaller nominal gain (the shekel amount by which proceeds exceed original cost), since a 'negative inflationary amount' is not taken into account." Para 8 (district court, same result): "אין תיאום של יתרת המחיר המקורי כלפי מטה ... (למעשה חישוב נומינלי)". The ruling under review is ע"א 3555/15, 12.9.2016, Justice Amit, unanimous. PDF: http://www.CapiTax.co.il/Attachments/7517-16.pdf (also https://www.rsm.global/israel/sites/default/files/media/publication_files/27.8.17_dna.pdf).
- Worked example, Alex Shapira & Co. tax flash 18.10.2009: bought $10,000 at 4.6 (₪46,000), sold $12,000 at 4.4 (₪52,800). "רווח ההון (הנומינלי) בסך 6,800 שקלים חדשים ייחשב לרווח הון ריאלי" = "the nominal gain of ₪6,800 counts as the real gain." (USD gain x R1 would have been ₪8,800.) https://www.capitax.co.il/content/1/print/479
- Second example, Ben-Shushan CPA, 01.07.2024: bought $100 at 5.0, sold $200 at 3.0: tax on ₪100. https://www.bshcpa.co.il/מיסוי-השקעות-צמודות-דולר
- Conflicting source, discounted: Meitav's guide computes this case as nominal gain minus the FX loss again (₪5,600 minus ₪2,000 = ₪3,600). That contradicts the Supreme Court text and both CPA sources; treated as an error in the guide.

2.4 Rate FELL, stock DOWN in USD. Only the USD-driven part of the loss is deductible; the FX-driven part is not. Allowed loss = (USD cost - USD proceeds) x R1. Confidence: high.
- Supreme Court, same decision, opening: "סכום הפסד הון שמקורו בשינוי שער החליפין שאליו מוצמד נייר ערך אינו בר קיזוז כנגד רווח הון" = "a capital loss amount originating in the exchange-rate change is not offsettable against a capital gain." Basis: section 92(a)(1), a loss is offsettable only if "אילו היה ריווח הון היה מתחייב עליו במס".
- Example, Ben-Shushan 2024: bought $150 at 4.0 (₪600), sold $100 at 3.5 (₪350). Nominal loss ₪250, FX part ₪75, allowed loss ₪175. Shapira 2009: $100,000 at 4.5, sold $80,000 at 4.4: nominal loss ₪98,000, allowed ₪88,000.

2.5 One rule covering all four cases (Ben-Shushan CPA, 2024 and 06.01.2025). Convert proceeds at the sale-day representative rate. Convert cost twice: at the sale-day rate (result A) and at the purchase-day rate (result B). "אם ההפרש חיובי בשתיהן, הרווח הריאלי לצורכי מס יהיה הנמוך מבינהן ... אם ההפרש שלילי בשתיהן, ההפסד לצורכי מס יהיה הנמוך מבינהן ... אם ההפרש באחת הוא שלילי ובאחרת חיובי, אין חבות מס ואין הפסד לקיזוז" = both positive: tax the lower; both negative: the smaller loss; mixed signs: no tax, no loss. Rates: "לפי השער היציג ביום המכירה ... לפי השער היציג ביום הקנייה". Confidence: medium-high (CPA restatement; consistent with the Supreme Court's four cases).
- https://www.bshcpa.co.il/מיסוי-רווחים-בשוק-ההון/ (06.01.2025).

2.6 Lot order: FIFO. "נמכרו ניירות ערך זהים שנרכשו במועדים שונים, יראו אותם ... כנמכרים על פי סדר רכישתם, מהראשון עד האחרון" (identical securities bought on different dates are deemed sold in purchase order). Selling GOOGL sells the 2026-01-29 lot first. Confidence: high.
- תקנות מס הכנסה (חישוב רווח הון במכירת נייר ערך הנסחר בבורסה או יחידה בקרן נאמנות), התשס"ג-2002: https://he.wikisource.org/wiki/תקנות_מס_הכנסה_(חישוב_רווח_הון_במכירת_נייר_ערך_הנסחר_בבורסה_או_יחידה_בקרן_נאמנות)

2.7 Unverified: whether ONE ZERO's system applies the min-of-two rule exactly, and which day's representative rate it uses for a trade executed after the 15:30 publication. Check: the 2026-10-20 sells (R0 3.023, R1 3.106) should show tax = 25% x USD gain x 3.106 if the rule in 2.2 is applied.

## 3. Withholding at source by the bank

3.1 The bank must withhold 25% of the real gain when it pays the proceeds. Confidence: high (regulation 2(a), quoted in 1.1).

3.2 Netting inside the tax year, same institution: mandatory, in both directions. Regulation 9(a): "יקזז החייב הפסד הון מניירות ערך ... ובלבד ... (1) ההפסד נוצר ממכירת נייר ערך שהיה בניהולו של החייב ... (2) הרווח נוצר באותה שנת מס שבה נוצר ההפסד, בין לפני מועד יצירת ההפסד ובין לאחר המועד האמור" = "the payer shall offset a securities capital loss, provided the loss arose on a security it managed, and the gain arose in the same tax year as the loss, whether before or after the loss." In force for losses from 1.1.2012. Confidence: high.
- Regulation text: wikisource link in 1.1. History: https://www.capitax.co.il/content/2/print/714 (31.8.2011) and https://www.capitax.co.il/content/2/print/862 (2012; ת"מ 138-07).
- So the 2026-10-20 results count: an earlier net gain means a loss today produces a refund of tax already withheld; an earlier net loss shields a gain today.
- Level: "ניכוי המס מתבצע ברמת פיקדון ולא ברמת נישום" (withholding runs per securities deposit, per account). Ben-Shushan 2025.

3.3 Timing and refund mechanics are set by each institution's software (regulation 9(d): "באמצעות תוכנה שאישר המנהל"). ONE ZERO's mechanics: NOT FOUND in any ONE ZERO text. Confidence on the below: medium for the named institution, low as a prediction for ONE ZERO.
- Meitav: "במיטב המס מחושב מדי יום ... נרשם בחשבון הלקוח מס לשלם או מגן מס (הפסד שלא קוזז)" (tax computed daily; the account shows tax payable or a tax shield); a "future tax" line appears the day after the sale and becomes payable after settlement, about two days. https://www.meitav.co.il/trade/financial_info/stock-exchange-tax-return/
- Leumi: optimisation runs twice a year (1/7 and 1/11) plus March, refund credited to the account (search-engine relay of https://www.leumi.co.il/he/tax-optimization; page not read directly).
- Financa 2026 guide: after a gain then a loss "הבנק יבצע קיזוז אוטומטי ויחזיר ... תוך מספר ימים" (automatic offset, refund within a few days). https://financa.co.il/מגן-מס-בשוק-ההון/
- Same-day loss plus gain: the law requires the net result for the year either way, so the year's tax is the same. Whether cash is withheld on the gain first and refunded later depends on execution order and the bank's batch. Safe order: sell the loser first, then the winner. Low confidence on immediacy at ONE ZERO.

3.4 Year end: the bank's counters reset on 31 December; an unused loss carries forward only through an annual return (3.2 sources, section 92(b)). Form 867 issued by the bank by March.

## 4. Loss rules

4.1 Section 92(a)(1), (3), (4), text read (Ordinance copy at https://www.efraty.com/?p=706). Confidence: high.
- Loss offsets real capital gains from any asset, same year. A loss on a foreign asset offsets foreign gains first.
- Same-year securities loss also offsets (a) dividend or interest from the same security, (b) dividend or interest from other securities when the tax rate on them is at most 25% for an individual.
- 92(b): unused loss carries forward "כנגד ריווח הון בלבד" (against capital gains only), "ובלבד שהוגש לפקיד השומה דוח לשנת המס שבה היה ההפסד" (only if an annual return was filed for the loss year).
- Only the part of the loss that would have been taxed as a gain counts (2.4).

4.2 Wash sales. No statutory wash-sale rule found. A sell-and-rebuy "עשויה להיחשב, במקרים מסוימים, לעסקה מלאכותית שפקיד-השומה רשאי להתעלם ממנה" (may in some cases be treated as an artificial transaction the assessing officer may disregard, section 86). No Tax Authority circular setting a waiting period was found; searched and not located. Confidence: medium on "no formal rule", low on enforcement practice.
- Alex Shapira, TheMarker column, 12.12.2008: https://www.capitax.co.il/content/1/print/425
- Loss must be realised by an actual sale ("על-בסיס מימוש בלבד").
- Not relevant to the mother's exit unless the son sells his own losers to shield her gains and rebuys.

## 5. Are commissions and conversion fees deductible

5.1 Buy and sell commissions: yes in the gain computation (added to cost, subtracted from proceeds). Confidence: medium.
- "עמלות מסחר מהוות הוצאה מוכרת בחישוב רווח הון מניירות ערך ... העמלות ... מצטרפות לעלות הרכישה או מופחתות ממחיר המכירה" = "trading commissions are a recognised expense in computing the gain; they are added to purchase cost or deducted from the sale price." Ben-Shushan CPA 06.01.2025: https://www.bshcpa.co.il/מיסוי-רווחים-בשוק-ההון/
- In the bank's withholding: regulation 19(1)(c) (2003 transition rule) says that under that special regime "לא יותר ... ניכוי הוצאות ועמלות ... בשלב ניכוי המס במקור", which implies commissions are deducted at the withholding stage under the regular regime. Inference from primary text, medium. Check against the 2026-10-20 confirmations.
- Custody and management fees ("דמי ניהול ודמי משמורת") are deductible "הוצאות" in the year paid (calculation regulations, link in 2.6). ONE ZERO charges none.

5.2 FX conversion fee and spread: no source found that lets it into the securities gain. Conversion is a separate currency transaction after the sale. Assume not deductible. Confidence: low (absence of evidence).

## 6. ONE ZERO fees (detail and Hebrew quotes in onezero-fees-raw.md)

All figures below come from search-index snippets of bank pages or from press. **No ONE ZERO document was opened directly** (403 on every onezerobank.com URL). Treat as medium at best.

| Item | ZERO track (list price, matches the account's charges) | ONE / +ONE |
|---|---|---|
| US stock trade | 0.30%, min $24; max unverified ($1,500 / $500 / $120 in different sources) | ONE: 0.1%, min $8. +ONE: trades 1 to 10 each month free (third-party costs still charged), then 0.1% min $8 |
| USD/ILS conversion | 0.15%, min $5 (since 16.07.2026; before: 0.2%, min $10) | 0% in account and card |
| Custody fee | 0 | 0 |
| ILS transfer to another bank | regular transfer: not found. RTGS above ₪1,000,000: ₪25 since 16.07.2026 | exempt |
| Monthly price | 0 | ONE ₪49 (free with ₪5,000 a month transferred in). +ONE ₪89 (free with salary or ₪10,000 a month transferred in) |

- Sources: bank securities page https://www.onezerobank.com/special/5539 (snippet); Calcalist 24.06.2026 https://www.calcalist.co.il/market/article/egkxoxhys; ice 06.01.2026 https://www.ice.co.il/finance/news/article/1098852 and 02.09.2026 https://www.ice.co.il/finance/news/article/1128300; Wise blog 31.07.2026 https://wise.com/il/blog/open-one-zero-account; newest full tariff seen in the index: 23.02.2026, plus a "main fees" PDF dated 26.7.26.
- The ₪60.01 on ₪40,000 in the account records = 0.15%. The ₪15 minimum = about $5. Both fit the ZERO row.
- Spread over the representative rate: not published anywhere found. Sept purchase at about 3.07 against a 3.023 representative rate suggests a spread of roughly 1.5%, or a conversion made on another day. Unverified.
- Cheaper routes:
  1. Fewer, larger trades. On ZERO the $24 minimum binds below $8,000 per trade. One $10,500 sale costs about $31.50; four sales of $2,600 cost $96.
  2. Upgrade to +ONE first. Upgrade "takes effect immediately", fee prorated by days (bank legal-terms PDF, search-engine paraphrase, no verbatim line). Foreign trades count among the 10 free ones (two sources). Saves the commissions plus the conversion fee (about ₪50 on ₪33,000) for at most ₪89 prorated. Whether same-day trades get the new price: not found.
  3. Zero Startrade (0.1%, min $2, no conversion fee on dollars): one snippet says closed to joiners from 1.9.2026. Unverified.
- Tax-shield mechanics at ONE ZERO: not found.

## 7. Pooled ownership, gifts, buyout

7.1 Gift tax: Israel has none. A gift of an asset to a relative is exempt from capital gains tax under section 97(a)(5), and the recipient inherits the donor's cost and purchase date (section 88: "יתרת המחיר המקורי של הנכס בעת שניתן במתנה על ידי הרוכש האחרון שרכשו שלא במתנה פטורה ממס"). A parent or child is a "קרוב". A gift of a non-cash asset (shares) carries a 30-day report by the donor. Confidence: medium-high.
- Ordinance copy https://www.efraty.com/?p=706; Shapira flash 21.9.2011 https://www.capitax.co.il/content/1/print/722 ("מתן נכס במתנה גורר עִמו דיווח ... תוך 30 יום").
- Handing ILS proceeds to the mother: money moving between first-degree relatives, no tax event found in any source. Confidence: medium.

7.2 Attribution of the gain. The bank withholds per account and reports on form 867 under the account holder's ID (3.2). No source found that addresses an informal family pool in one person's account. Legal characterisation is open: nominee or trust (son holds 36% for her; income would be hers), loan (all gains his), or gift. Regulation 10 (equal split between account partners) covers joint accounts only. **Needs an accountant** if anyone wants the gains taxed in her name, for example to use her unused credit points or low income (refund guides mention unused credit points as a refund ground; whether they offset 25% capital gains tax was not confirmed: https://financa.co.il/מדריך-החזרי-מס-בשוק-ההון/). Confidence: low.
- Practical position: tax is withheld at 25% inside the account whoever owns the units, so nothing further is due from either unless one of them files a return.

7.3 Buyout with no market sale (son pays her ILS from his own funds, keeps the shares).
- Costs avoided today: sale commissions, conversion fee and spread, withholding, the Veterans Day conversion delay.
- Bank view: no transaction, no withholding, cost basis unchanged. The son later pays 25% on the whole embedded gain of her share when he sells. A fair buyout price therefore deducts that latent tax, or the family accepts the transfer of it.
- Strict legal view, if she is the beneficial owner of 36%: her units pass to him for consideration = a sale ("מכירה" in section 88 includes transfer and waiver), taxable to her on her real gain, self-reported within 30 days with an advance payment (section 91(d)(1): "יגיש המוכר לפקיד השומה, בתוך 30 ימים מיום המכירה, דוח ... וישלם מקדמה"). He would then hold a stepped-up basis the bank does not know about and could recover it only by annual return.
- If characterised as her loan to him being repaid: no tax event for her.
- No source rules on which view applies. **Needs an accountant.** The amount at stake is 25% of her share of the embedded real gain; compute it with the formula card, and if it is near zero the question is academic. Confidence: low.

## 8. Dividends, W-8BEN, US estate tax

No effect on today's numbers. Dividends on US stocks are taxed at 25% (withheld by the bank; same-year securities losses can offset them, 4.1). US estate tax exposure starts above $60,000 of US-situs assets for a non-US person (Ben-Shushan 2025), a holding-size issue for the son. W-8BEN is handled by the bank. Confidence: medium.

## Formula card

Inputs per lot (FIFO within a ticker): N shares; P0 buy price USD; c0 buy commission USD for the lot; R0 representative rate on purchase day; P1 sale price USD; c1 sale commission USD; R1 representative rate on sale day; Rc the bank's actual conversion rate.

1. `cost_usd = N*P0 + c0` and `proceeds_usd = N*P1 - c1`
2. `A = (proceeds_usd - cost_usd) * R1` (cost at the sale-day rate)
3. `B = proceeds_usd*R1 - cost_usd*R0` (nominal ILS result)
4. Taxable result G: `A>0 and B>0 -> G = min(A,B)`. `A<0 and B<0 -> G = max(A,B)` (the smaller loss). Mixed signs -> `G = 0`.
5. Year pot: `tax_2026 = 0.25 * max(0, sum of G over every 2026 sale in the account, 2026-10-20 included)`.
6. `withheld_now = tax_2026 - tax already withheld in 2026` (negative = refund).
7. `net_ILS = proceeds_usd*Rc - conversion_fee - withheld_now - transfer_fee`, with `conversion_fee = max(0.15% * amount, $5 in ILS)` on ZERO or 0 on ONE / +ONE, and `c1 = max(0.30% * N*P1, $24)` on ZERO.

Reference rates (BOI): 2026-01-29 3.086; 2026-09-10 3.023; 2026-10-20 3.106; 2026-11-10 3.161.
With R1 above R0 (today, unless the rate drops below 3.023): gains -> `G = A = USD gain * R1`; USD losers -> `G = B`, zero or small when the USD loss is under about 4.4% (Sept lots) or 2.4% (GOOGL January lot).

## What remains unverified

- ONE ZERO's own tariff lines, read directly (all figures are snippets or press).
- ONE ZERO's withholding mechanics: timing, same-day netting, refund date, which day's representative rate, commissions inside the computation. The 2026-10-20 confirmations can settle all of these.
- Whether ONE ZERO blocks USD conversion on Veterans Day.
- Whether a +ONE upgrade prices trades placed the same day.
- Surtax band detail (no effect below ₪721,560 of income).
- Attribution and buyout treatment (accountant).
- The Supreme Court's own numeric examples (para 26 of ע"א 3555/15) were not read; the four-case rule here comes from President Naor's 2017 decision and two CPA restatements.
