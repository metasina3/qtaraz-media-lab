from pathlib import Path
from PIL import ImageFont
import json
out=[Path('tmp')/str(i) for i in range(1,5)]
plans=[
[(0,'امروز خوب فروختی،|چقدر سود کردی؟'),(3.5,'با فروش بیشتر، همیشه|سود بیشتری نمی‌کنی.'),(7,'قیمت خرید رو کنار|قیمت فروش بذار.'),(10.5,'هزینه‌های فروشگاه رو هم|در نظر بگیر.'),(14,'موجودی اول و آخر دوره رو|هم بررسی کن.'),(18,'تو فروشگاهت سود رو|چطور حساب می‌کنی؟'),(21.5,'تو کامنت‌ها برامون بنویس.')],
[(0,'فقط دو تا مونده؟'),(2.5,'گاهی موجودی ثبت‌شده|با تعداد روی قفسه فرق داره.'),(6.5,'اول، قفسه و انبار رو|جداگانه بشمار.'),(10,'بعد، تعداد هر کالا رو|دقیق ثبت کن.'),(13.5,'شمارش منظم کمک می‌کنه|اختلاف‌ها زودتر پیدا بشن.'),(17.5,'شما چطور انبارگردانی می‌کنید؟|دستی یا دیجیتال؟')],
[(0,'مدیریت فروشگاه|می‌تونه ساده‌تر باشه؟'),(3.5,'از هر کالا...'),(5.5,'چند تا فروختی؟'),(8,'چند تا مونده؟'),(10.5,'کالا، فروش و موجودی'),(13,'این سه تا رو باید|کنار هم دید.'),(16,'کدوم بخش مدیریت فروشگاه|برات سخت‌تره؟')],
[(0,'کالابرگ برای فروشگاهت؟|اول این سه سؤال رو بپرس.'),(3,'شرایط پذیرندگی چیه؟'),(9,'چه تجهیزاتی لازمه؟'),(15,'ثبت و پیگیری تراکنش|چطور انجام می‌شه؟'),(20,'قبل از اقدام، ضوابط روز رو|از منابع رسمی بررسی کن.'),(23,'کدوم سؤال برات مهم‌تره؟')]]
dur=[24,22,20,25]
covers=['فروش خوب،|سود خوب؟','روی قفسه|فقط دو تا مونده؟','یک فروشگاه|در یک قاب','کالابرگ|و سه سؤال مهم']
titles=['فروش و سود','انبارگردانی','نمایش مفهومی','کالابرگ']
def clock(t):return '00:00:%02d,%03d'%(int(t),int(t%1*1000))
def mask(s,size,name,maxw=850):
 def font(size):
  return ImageFont.truetype('/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf' if s!='QTaraz' else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',size)
 f=font(size)
 while f.getlength(s)>maxw:size-=1;f=font(size)
 m=f.getmask(s,mode='L'); w,h=m.size
 Path('tmp/'+str(name)+'.msk').write_bytes(('%d %d\n'%(w,h)).encode()+bytes(m))
 return w,h
mask('QTaraz',46,'brand')
for i,c in enumerate(plans,1):
 mask(titles[i-1],40,'title%d'%i)
 folder=out[i-1]; folder.mkdir(exist_ok=True)
 subt=''; cues=''
 for j,(t,line) in enumerate(c+[(dur[i-1],covers[i-1])]):
  if j<len(c):
   e=c[j+1][0] if j+1<len(c) else dur[i-1]
   subt+=f'{j+1}\n{clock(t)} --> {clock(e)}\n'+line.replace('|','\n')+'\n\n'
  lines=line.split('|')
  cues+=f'{int(t*24)} {len(lines)}\n'
  for r,s in enumerate(lines):
   size=108 if j==len(c) else (87 if j==0 or j==len(c)-1 or (i==4 and j<4) else 72)
   w,h=mask(s,size,f'{i}-{j}-{r}',822)
   print(i,j,r,w,h,s)
 (folder/'subtitles.srt').write_text(subt)
 Path('tmp/cues%d'%i).write_text(cues)
for j,s in enumerate(['پرسش اول','پرسش دوم','پرسش سوم']):mask(s,47,'part%d'%j)
Path('tmp/plans.json').write_text(json.dumps(plans,ensure_ascii=False))
