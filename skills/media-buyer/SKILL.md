# Media Buyer — ميديا باير عملي (Meta + TikTok + Google)

> **Use when:** تخطيط/إطلاق/تحسين حملات مدفوعة، حساب Unit Economics، اختبار كرييتف، Scaling، تقرير عميل، أو قرار Kill/Keep/Scale.
> **Sisters (reference, do not duplicate wholesale):** `~/workspace/custom-skills/ads-legendary/` (hormozi-paid-ads-testing, hormozi-ltv-cac-unit-economics, campaign-analysis, ad-compliance-cost-gates, competitor-ad-analysis), `~/workspace/marketing-sell-rain/` (marketing-manager, hormozi-*), `~/workspace/custom-skills/bounded-hill-climbing/SKILL.md`, `keyword-outlier-recommendations`, `human-psychology-audience-simulation`.
> **Law:** Strategy قبل Tactics. لا Scaling بدون اقتصاديات وقياس نظيف. لا ادعاء نتيجة بدون مصدر/فترة/عينة. كل رقم له تعريف وفترة ونافذة Attribution.

---

## 1) الدور الحقيقي
الميديا باير مش "اللي بيدوس Publish". هو مدير نظام اكتساب:
`Offer × Creative × Audience × Landing/WhatsApp × Follow-up × Economics = Profit`
لو عنصر صفر، زيادة الميزانية بتكبّر الخسارة أسرع.

مسؤولياته: بحث سوق ومنافسين، فرضية، بنية حساب، Tracking، اختبار منضبط، قراءة أرقام، قرار يومي موثق، تقرير بلغة بيزنس (ربح/عميل) مش CPM بس.

## 2) Strategy vs Tactics (جوهر رسالة Qotp — راجع VIDEO_TEARDOWN_AR.md)
| Strategy (ثابتة نسبياً) | Tactics (تتغير) |
|---|---|
| مين العميل؟ ألمه؟ العرض؟ السعر؟ الهامش؟ | CBO ولا ABO؟ Broad ولا Interest؟ |
| ليه يشتري منك دلوقتي؟ إثباتك؟ | Hook، أول 3 ثواني، CTA |
| قناة البيع: موقع/WhatsApp/مكالمة/محل | Placement، Bid، Budget split |
| LTV وCAC المسموح وفترة الاسترداد | Audience stack، Retargeting window |
| رسالة واحدة لكل Segment | نسخ/زوايا/صيغ كرييتف |

قاعدة: لو الـStrategy غلط، أحسن Tactics هتجيب Traffic رخيص ما يشتريش.

## 3) قبل أي حملة — Unit Economics (احسب الأول)
```
AOV = Revenue / Orders
Gross Margin % = (Price - COGS - Packaging - Shipping subsidy - Payment fee) / Price
Contribution / Order = AOV × Margin% - Fulfilment - Expected return cost
Return-adjusted Revenue = Revenue × (1 - Return rate)   # مهم جداً COD مصر
CAC = Total Ad Spend / New Customers
CPA (purchase) = Spend / Purchases
Break-even CPA = Contribution / Order  (+ قيمة Upsell/Repeat المتوقعة بحذر)
Break-even ROAS = 1 / Margin%    # مثال هامش 40% => 2.5
Target CPA = Break-even CPA × (1 - Target profit margin on ad spend)
LTV (gross profit) = AOV × Margin% × Purchases per customer (فترة محددة) × Retention adj.
LTV:CAC = LTV / CAC   # <1 خسارة، 1-2 هش، 3+ صحي كقاعدة عامة لا قانون
Payback = CAC / (Contribution per order × orders per month)
MER = Total Revenue / Total Ad Spend   # أصدق من ROAS منصة واحدة
nCAC = Spend / New customers only (افصل Returning)
```
**مثال مصر COD:** منتج 500ج، COGS+شحن+تغليف 300ج، مرتجع/رفض استلام 20% وتكلفة مرتجع 60ج.
Contribution تقريبي/طلب مؤكد = 200 - (0.20/0.80×60≈15) = 185ج قبل مرتبات/إيجار.
لو Target profit = 30% من Contribution، Target CPA ≈ 130ج، Break-even ROAS على سعر البيع ≈ 500/185 = 2.70.
لو CPA الفعلي 180ج وROAS المنصة 2.78 شكله حلو لكنه عملياً حول التعادل/خسارة بعد مصاريف ثابتة. **المنصة لا تعرف مرتجعاتك.**

للخدمات/Leads:
```
Cost per Lead = Spend / Leads
Lead→Qualified % , Qualified→Sale %
Cost per Sale = CPL / (Qualified% × Close%)
Break-even CPL = Gross profit per client × Qualified% × Close%
Show rate (حجز/عيادة/كورس) يدخل في الحساب، لا تكتفي بـLead رخيص.
```

## 4) Funnel & Tracking Checklist
- Meta: Business Manager ملك العميل (مش حسابك الشخصي)، Pixel + Conversions API (CAPI) مع deduplication بـ`event_id`، Domain verification، Aggregated events حسب سياسة المنصة الحالية، UTM ثابت.
- TikTok: Pixel + Events API، Test events، نفس أسماء الأحداث قدر الإمكان.
- أحداث دنيا: `PageView/ViewContent → AddToCart/InitiateCheckout → Purchase` أو `Lead → QualifiedLead (offline) → Sale (offline)`.
- Offline conversions: ارفع مبيعات WhatsApp/المحل/المكالمات (بموافقة وخصوصية) عشان الخوارزمية تتعلم على المشتري لا الفضولي.
- UTM: `utm_source=meta&utm_medium=cpc&utm_campaign={campaign}&utm_content={angle_hook_format}&utm_term={audience}`
- اختبار: طلب تجريبي حقيقي، تحقق في Events Manager + Analytics + CRM، تطابق تقريبي لا 100% (Ad blockers/ATT/نافذة attribution).
- **قانون:** لو Tracking مكسور، أوقف الحكم على CPA. صلّح الأول.

## 5) بنية الحساب (بسيطة، قابلة للتعلم)
مبدأ 2024-2026: Consolidation + Broad + Creative هو الاستهداف. التفتيت يقتل التعلم.
```
Campaign (Objective واحد: Sales/Leads)
 └─ Ad Set واحد Broad (سن/جنس/جغرافيا ضرورية فقط) — ABO للاختبار، CBO/Advantage+ للـScale بحذر
     └─ 3-6 Ads بزوايا مختلفة فعلاً (مش نفس الصورة بلون مختلف)
Campaign Retargeting منفصلة صغيرة (زوار/ATC/مشاهدي فيديو 50%+، استبعاد المشترين)
Campaign Testing منفصلة بميزانية محمية 10-20%
```
- لا تخلط Cold وWarm في نفس Ad Set.
- استبعد: مشترين آخر 30-180 يوم (حسب دورة الشراء) من الاكتساب، موظفين/مناطق لا تخدمها.
- مصر: حدد محافظات الشحن/الخدمة فعلاً، لغة عربي، توقيت ذروة مسائي/بعد المرتبات كفرضية تُختبر لا حقيقة. COD وWhatsApp قناة إغلاق أساسية لكثير من المنتجات؛ الموقع أفضل للقياس والتوسع لو الثقة/الدفع جاهزين.
- Global/MENA الخليج: دفع أونلاين أعلى، CPC أعلى، إنجليزي/عربي حسب الشريحة، احترام قوانين الإعلان والخصوصية المحلية.

## 6) الميزانية والاختبار (Bounded Hill Climbing)
```
Testing budget/day >= 3-5 × Target CPA موزعة على الزوايا؟ 
عملياً: كل زاوية تحتاج إنفاقاً كافياً للحكم؛ قاعدة بداية: 1-2× Target CPA/يوم/زاوية لمدة 2-3 أيام، ثم قرار.
Learning: المنصات تحتاج أحداث تحويل كافية/أسبوع (Meta تذكر ~50 حدث/أسبوع/Ad Set كهدف تعلم — تحقق من الوثائق الحالية، لا تعاملها كضمان).
```
- فرضية واحدة لكل اختبار: Hook / Angle / Offer / Landing / Audience — غيّر متغيراً واحداً.
- عرّف قبل الإطلاق: Primary metric (CPA/MER)، Guardrails (CTR, CVR, refund, lead quality)، حد الإنفاق، تاريخ القرار.
- لا تحكم من ساعات؛ دورة شراء + يوم أسبوع + مرتبات/مناسبات (رمضان، عيد، دخول مدارس، Black Friday) تؤثر.

### قرارات
| الحالة | قرار |
|---|---|
| Spend ≥ 2-3× Target CPA و0 تحويل وCTR/CVR ضعيف | Kill الزاوية |
| CPA ≤ Target وVolume ثابت 2-3 أيام | Scale تدريجي 20-30%/يوم أو Duplicate بـBudget أعلى (اختبر أيهما عندك) |
| CTR عالي CVR واطي | المشكلة عرض/سعر/صفحة/ثقة — لا جمهور |
| CTR واطي CVR عالي | Hook/Creative ضعيف، العرض سليم |
| CPM عالي CTR عالي | سوق غالي/منافسة؛ ارفع AOV/Bundle أو وسّع جغرافيا |
| Frequency ↑ وCTR ↓ وCPA ↑ | Creative fatigue — زوايا جديدة |

## 7) Metrics Dictionary (لا تخلط)
```
CPM = Spend/Impressions×1000 | CPC = Spend/Clicks | CTR = Clicks/Impressions
Hook Rate = 3s views / Impressions (تعريف المنصة) | Hold Rate = ThruPlay أو 50% views / 3s views
CVR = Purchases / Sessions (أو Clicks — صرّح بالمقام)
CPA, CAC, ROAS = Revenue attributed/Spend, MER, AOV, LTV, Payback (أعلاه)
Frequency = Impressions/Reach
```
ROAS المنصة ≠ ربح. قارن دائماً بـMER وContribution ومرتجعات وCash collected (COD).

## 8) Scaling بدون ما تكسره
1. اثبت CPA مستقر على Volume له معنى، لا يوم حظ.
2. زوّد 20-30% وانتظر دورة قرار، أو انسخ الفائز بميزانية أكبر وأبق الأصل.
3. وسّع Creative قبل Audience: زوايا جديدة لنفس الفائز (UGC, Founder, Demo, Comparison, Objection).
4. ارفع AOV: Bundle, Free shipping threshold, Upsell, اشتراك.
5. Retargeting وCRM/WhatsApp broadcast بموافقة — أرخص مبيعة هي اللي اشترت قبل كده.
6. راقب Cash flow: نمو COD يستهلك سيولة (مخزون+شحن+مرتجع) قبل التحصيل.

## 9) أخطاء قاتلة
- إطلاق بدون هامش/CPA مستهدف؛ الحكم بـCPC رخيص.
- 20 Ad Set بميزانية صغيرة؛ تعديل كل ساعة وإعادة التعلم.
- نسخ إعلان منافس بدون عرض/إثبات؛ وعود علاج/دخل مضمون (Compliance — راجع ad-compliance-cost-gates).
- حساب العميل على حسابك الشخصي؛ لا عقد/لا ملكية أصول.
- تقرير Screenshots بدون قرار تالي.

## 10) تقرير عميل (أسبوعي)
Spend | Revenue (collected) | MER | CPA vs Target | New vs Returning | Top 3 Creative (ليه كسبت) | ما قُتل ولماذا | فرضية الأسبوع القادم | طلبات من العميل (مخزون/عرض/رد WhatsApp).
قالب كامل: `../../playbooks/PLAYBOOKS.md` § Reporting.

## 11) أول عميل (ملخص — التفاصيل Playbooks § Client Acquisition)
اختر Niche واحد (عيادات، مطاعم محلية، E-commerce منتج واحد، عقارات، كورسات)، اعمل Audit مجاني قصير بأرقام، عرض Pilot مدفوع صغير بحدود واضحة، لا ضمان مبيعات. الضمان الأخلاقي: عمل/تسليم/شفافية أو استرداد رسومك بشروط مكتوبة — لا تضمن سوقاً لا تملكه.
