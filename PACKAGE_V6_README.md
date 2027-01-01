# Media Buyer Course — v6 Package (جاهز للصوت والرندر)

الستايل المعتمد من المالك (ep02 v6): صوت إنجليزي Laomedeia/Charon (Gemini TTS) + ترجمة عربية كاملة
على الشاشة + داشبورد HTML/GSAP + CTA اشتركوا في القناة. العرض: كورس $500 مجانًا لفترة محدودة.

## الملفات
| الملف | الوصف |
|---|---|
| `course/videos_v6/epNN/aligned_script.json` | 21 حلقة × 9 مشاهد (8 + CTA)، EN من السكربتات الأصلية + ترجمة عربية مصرية كاملة |
| `course/videos_v6/epNN/episode.json` | نفس المشاهد + عنوان/ملخص/Checklist — مدخل الرندر |
| `course/videos_v6/ratio_report.json` | تحقق نسبة عربي/إنجليزي لكل مشهد وحلقة (بوابة 0.60–1.15) |
| `course/videos_v6/template_v6.html` | تمبلت باراميتري معمّم من `videos_v6_ep02/ep02_v6.html` |
| `course/videos_v6/render_episode_v6.py` | رندر Chromium/GSAP + ffmpeg: كليبات VO → mp4 + SRT + timeline |
| `course/videos_v6/build_aligned.py` + `ar_translations.py` | مولّد السكربتات المتوازية والترجمات |
| `course/videos_v6/build_package.py` + `make_thumbnails.py` | مولّد المانيفست/النشر/الثمبنيلات |
| `VO_ALL_EPISODES.md` | مانيفست توليد الصوت: كل كليب (حلقة/مشهد/صوت/نص بالظبط/مسار حفظ) |
| `OFFER_500_PACKAGE_AR.md` | عرض Hormozi $500 مجانًا لفترة محدودة |
| `publish_package.json` + `publish_package.md` | عناوين/وصف/tags/ثمبنيل/تعليق مثبت لكل جزء + بلاي ليست + توصية قناة |
| `course/thumbnails_v6/partNN.jpg` | 21 ثمبنيل 1280×720 (هوك عربي + PART N/21 + $500 FREE) |

## خطوات الإكمال (الأب/المتصفح)
1. توليد VO في AI Studio Gemini TTS حسب `VO_ALL_EPISODES.md` → `course/videos_v6/epNN/vo/S01.wav..S09.wav`
   (EP02 جاهز: `course/videos_v6_ep02/master_vo.wav` + `part02_v6_proof.mp4`).
2. رندر كل جزء:
   `python3 course/videos_v6/render_episode_v6.py --episode course/videos_v6/epNN/episode.json --vo-dir course/videos_v6/epNN/vo --out course/videos_v6/epNN/partNN_v6.mp4`
3. مراجعة عين/أذن المالك، ثم رفع يوتيوب على **@ClosaEG** حسب `publish_package.md` (لم يُرفع شيء بعد).
