<p align="center"><img alt="AI Creator Studio" src="assets/readme-hero-ar.png" width="100%"></p>

<p align="center"><a href="README.md"><b>English</b></a></p>

<div dir="rtl">

# AI Creator Studio

**سجّل صوتك، وخد فيديو جاهز وكاروسيل وبوستات.** إنت بتتكلم، والـ AI يكتب الخطة، ويظبط الكابشن على كلامك، ويصمم الغلاف بألوانك، ويراجع الملف النهائي، ويجهز كلام 7 منصات. **إنت اللي بتنشر.**

<p align="center"><img alt="مثال" src="assets/readme-demo.gif" width="100%"></p>

## التثبيت

اختار الأداة اللي بتستخدمها.


<details open>
<summary><b>Claude Code أو تبويب Code في تطبيق Claude</b></summary>

الصق السطر ده وهو هينزّل لوحده:

```
Install the plugin from https://github.com/itsmahmoodfathi/ai-creator-studio
```

وبعدها افتح session جديدة وقول **"set up my studio"**.

**على الويب (claude.ai/code):** الـ session الجديدة مش بتحتفظ بالإضافة لو ثبّتها جوه session تانية. ضيفها مرة واحدة لحسابك: افتح [claude.ai/customize/plugins](https://claude.ai/customize/plugins)، وضيف الـ marketplace ده: `itsmahmoodfathi/plugins`، وبعدها **ai-creator-studio**، وافتح session جديدة.

</details>

<details>
<summary><b>Codex وتطبيق ChatGPT على الكمبيوتر</b></summary>

```
codex plugin marketplace add itsmahmoodfathi/plugins
codex plugin add ai-creator-studio@itsmahmoodfathi
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

```
gemini extensions install https://github.com/itsmahmoodfathi/ai-creator-studio
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

```
copilot plugin marketplace add itsmahmoodfathi/plugins
copilot plugin install ai-creator-studio@itsmahmoodfathi
```

</details>

<details>
<summary><b>Cursor وأي أداة تانية</b></summary>

محتاج [Node.js](https://nodejs.org):

```
npx skills@latest add itsmahmoodfathi/ai-creator-studio
```

</details>

<details>
<summary><b>ChatGPT على الويب أو تطبيق Gemini</b></summary>

1. نزّل ملفات الـ skills من [آخر إصدار](https://github.com/itsmahmoodfathi/ai-creator-studio/releases/latest).
2. **ChatGPT:** فك الضغط، واعمل Project، وضيف ملفات `SKILL.md` ومعاها `guided-setup.md` من ملف الـ setup. **تطبيق Gemini** (حساب شخصي، من الكمبيوتر): افتح **Skills** وبعدها **Create** وبعدها **Upload** واختار الـ zip زي ما هو.
3. قول: **"امشي على ملف SKILL.md المناسب لطلبي"**.

</details>

## أول مرة تستخدم Claude Code؟

مش محتاج تعرف الـ terminal، ومش محتاج تعمل أي فولدر قبلها.

1. نزّل [تطبيق Claude](https://claude.com/download) على Windows أو Mac، وادخل بحساب عليه اشتراك مدفوع.
2. **على Windows بس:** نزّل [Git for Windows](https://git-scm.com/download/win)، وسيب كل الاختيارات زي ما هي، واقفل تطبيق Claude وافتحه تاني.
3. افتح تبويب **Code** واختار أي فولدر، مثلًا Documents.
4. الصق سطر التثبيت، ووافق لما يطلب يشغّل أمر، وافتح session جديدة لما يخلص.
5. قول **"set up my studio"**. هيعرض عليك كام اختيار، ويجهّز كل حاجة، ويقولك ترجع لها إزاي المرة الجاية.

## اختار مكانه

أول مرة قول **"set up my studio"** واختار اللي يناسبك. وتقدر تغيّره بعدين: قول **"change my setup"**.

| اختيارك | مناسب لمين | اللي بيحصل |
|---|---|---|
| **على جهازي** | أغلب الناس اللي معاها لابتوب | بيعمل فولدر ويشتغل جواه |
| **في مشروع AI** | الويب والموبايل | بيديك ملف واحد تضيفه لمشروع في Claude أو ChatGPT |
| **الاتنين** | لابتوب في البيت وموبايل برّه | الفولدر هو الأصل، والمشروع بياخد الملف |
| **في repository خاص أونلاين** | اللي بيستخدم GitHub أصلًا | بيحفظ الملفات هناك بعد موافقتك |
| **أجرّب بس** | تجربة سريعة | مفيش حاجة بتتحفظ |

الفيديو الجاهز محتاج الكمبيوتر، لأن التسجيلات و ffmpeg عليه. الأفكار والاسكريبتات ونصوص البوستات شغالة في أي مكان.

## تقدر تقول إيه

اتكلم عادي، بالعربي أو الإنجليزي.

| قول | تاخد |
|---|---|
| "جهّز لي الاستوديو" | فولدر فيه ألوانك وأسلوبك ومواضيعك وقواعدك |
| "خطط لي بوست عن ..." | عناوين وهوكات وسكريبت ومعلومات بمصادر |
| "اعمل ريل من التسجيل ده" | فيديو بالطول بكابشن وغلاف |
| "منتج لي الفيديو ده" | القطع اللي توافق عليها وكابشن ولقطات بمصادرها |
| "اعمل كليبات من الفيديو الطويل" | فصول ووصف وكليبات بالطول |
| "حوّل ده لكاروسيل" | صور وPDF بألوانك |
| "راجع الفيديو" | فحص الصوت والصورة وتقرير |
| "جهّز كلام النشر" | نص مناسب لكل منصة وخطوات الرفع |

## أداة مجانية واحدة تنزّلها: ffmpeg

الفيديو محتاج [ffmpeg](https://ffmpeg.org). الـ AI ينزّلها لو وافقت، أو نزّلها بنفسك:

| الجهاز | الأمر |
|---|---|
| Windows | `winget install Gyan.FFmpeg` |
| Mac | `brew install ffmpeg-full` |
| Linux | `sudo apt install ffmpeg` |

ومحتاج كمان [Python 3](https://www.python.org/downloads/). قول "check my tools" وهيقولك إيه اللي ناقص.

## حدوده بصراحة

- محتاج أداة AI بتشتغل على جهازك: تبويب Code في تطبيق Claude، أو Claude Code أو Codex أو Gemini CLI أو Cursor أو Copilot. الشات العادي يخطط ويكتب بس، ومش هيعمل الفيديو.
- عمره ما بينشر. إنت اللي بترفع.
- تسجيلاتك بتفضل على جهازك.

## حاجة مش شغالة؟

- الـ skill مش بتبدأ: افتح شات أو session **جديدة**.
- رسالة عن `git` على Windows: نزّل Git for Windows وافتح التطبيق تاني.
- أي حاجة تانية: [اكتب لي هنا](https://github.com/itsmahmoodfathi/ai-creator-studio/issues/new/choose) الأداة والجهاز والرسالة اللي ظهرت.

التحديث والتفاصيل في [الصفحة الإنجليزي](README.md#update). مجاني برخصة [MIT](LICENSE).

</div>
