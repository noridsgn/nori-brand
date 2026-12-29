import subprocess,html,shutil,json
for i in range(1,6):
    subprocess.run(['convert',f'out/{i}.png','-quality','95','-sampling-factor','4:4:4',f'pub/{i}.jpg'])
subprocess.run(['python3','guide.py']); shutil.copy('دليل-5-خطوط.pdf','pub/khotoot-guide.pdf')
CAP='''علّق «خطوط» وتوصلك روابط الخمسة بالخاص 👇

كل بوستر عربي صار بنفس الخطين 😅
هذي 5 خطوط أغلب الناس ما تعرفها، وكل واحد يشيل العنوان بروحه:

1. Rubbama: ثقيل وعريض
2. Momken: للجو الهادي
3. Zafran: للحركة والرياضة
4. Zaatar: سطره مايل
5. Najma 212: زوايا حادة

التنزيل مجاني من مواقعهم الرسمية. وإذا بتستعمل واحد لعميل، شيّك على رخصته أول.

شكراً لمصمميهم: Hey Porter! و K.Mrghani و Boharat و Salah Eddine Lachkar

أي واحد بتجربه أول؟

#خطوط_عربية #تصميم_جرافيك #مصمم_جرافيك #فوتوشوب #خط_عربي'''
open('caption.txt','w').write(CAP)
N=['الغلاف','قهوة','الفريج','بيت','كشتة']
rows=''.join(f'<figure><img src="{i}.jpg" width="1080" height="1440" alt="سلايد {i}: {n}"><figcaption><span>{i}. {n}</span><button type="button" data-f="{i}.jpg" data-n="khotoot-{i}.jpg">نزّل السلايد</button></figcaption></figure>' for i,n in enumerate(N,1))
open('pub/index.html','w').write(f'''<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>كاروسيل 5 خطوط</title>
<meta name="claude:search" content="كاروسيل من 5 سلايدات عن خطوط عربية للعناوين، بصور سينمائية كويتية، ومعاه الكابشن وملف الروابط اللي يوصل بالخاص.">
<meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap">
<style>:root{{color-scheme:dark}}*{{box-sizing:border-box;min-width:0}}body{{margin:0;background:#0C0C0E;color:#F2F0EB;font:17px/1.7 "IBM Plex Sans Arabic",system-ui,sans-serif}}main{{max-width:1180px;margin:auto;padding:40px 20px 64px}}h1{{font-size:clamp(34px,6vw,52px);line-height:1.25;margin:0 0 6px}}h2{{font-size:28px;line-height:1.4;margin:56px 0 12px}}.l{{margin:0 0 28px;color:#C2B69F}}
.g{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:32px 24px}}figure{{margin:0}}img{{width:100%;height:auto;display:block;border-radius:18px}}figcaption{{display:flex;justify-content:space-between;align-items:center;gap:12px;padding-top:12px;font-weight:600}}
a,button{{font:inherit;font-weight:600;min-height:48px;padding:8px 24px;border:0;border-radius:99px;background:#F2F0EB;color:#0C0C0E;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center;justify-content:center}}[hidden]{{display:none!important}}button.ok{{background:#E6B84C}}:focus-visible{{outline:3px solid #E6B84C;outline-offset:3px}}
pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit;background:#19191C;border-radius:18px;padding:24px;margin:0 0 16px;max-width:680px}}</style></head><body><main><h1>5 خطوط عربية</h1><p class="l">مقترح النشر: الأربعاء 30 ديسمبر، 3 العصر</p><div class="g">{rows}</div>
<h2>الكابشن</h2><pre id="c">{html.escape(CAP)}</pre><button type="button" id="b">انسخ الكابشن</button><h2>الملف اللي يوصل بالخاص</h2><p>صفحتين: روابط الخطوط الخمسة، وشلون ينزلونهم، والرخصة.</p><button type="button" data-f="khotoot-guide.pdf" data-n="khotoot-guide.pdf">نزّل الملف</button></main>
<script>const b=document.getElementById('b'),e=document.getElementById('c');b.onclick=async()=>{{let ok=true;try{{await navigator.clipboard.writeText(e.textContent)}}catch{{const r=document.createRange();r.selectNodeContents(e);const s=getSelection();s.removeAllRanges();s.addRange(r);ok=document.execCommand('copy')}}b.textContent=ok?'✓ تم النسخ':'النص محدد، انسخه بيدك';b.classList.add('ok');setTimeout(()=>{{b.textContent='انسخ الكابشن';b.classList.remove('ok')}},2000)}}
claude: {{const d=[...document.querySelectorAll('[data-f]')];(async()=>{{const s=window.claude&&await window.claude.use('downloads');if(!s){{d.forEach(x=>x.hidden=true);return}}d.forEach(x=>x.onclick=async()=>{{const o=x.textContent;x.textContent='لحظة…';try{{const r=await fetch(x.dataset.f);await s.save({{filename:x.dataset.n,data:await r.blob()}});x.textContent='✓ تم';}}catch{{x.textContent='ما تنزّل'}}setTimeout(()=>x.textContent=o,2000)}})}})()}}</script></body></html>''')
