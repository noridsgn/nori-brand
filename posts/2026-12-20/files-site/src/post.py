from slides import *
fan=rd('fan.png')
b,M=place(fan,.92,0,96)
b=grad(b,.92,560,.9,470)
# liquid glass address bar: bends the pages and their reflection behind it
x,y,w,h=150,1058,780,128
b=glass(b,x,y,w,h,64,depth=38,tint=.08)
body='<h1>كل الملفات<br><b>صارت بالموقع</b></h1>'
body+='<p class=sub style="top:404px">كل ملف وعدناكم فيه بفيديو، تحصلونه بمكان واحد.</p>'
body+=T(x,y,w,h,'<span class="en g" style="font-size:58px;letter-spacing:.5px">noridsgn.com</span>')
body+='<p class=sub style="top:1214px;text-align:center;font-weight:600;color:#F6F2EA;font-size:40px">ادخل قسم «الملفات»، وحمّل اللي تبيه. <b>ببلاش.</b></p>'
body+=FT('احفظ وشارك')
shoot('out/files-1',b,body)
