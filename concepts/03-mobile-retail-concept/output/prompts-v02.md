# دستورهای تولید | فروشگاه در یک قاب

تصویر و افکت‌های محیطی عین نسخهٔ اولیه‌اند. [پرامپت‌های تصویر و صدای محیط](prompts-v01.md)

## طراحی صدای زنانه در OpenAI Sound

An original fictional Iranian woman in her early thirties speaking fluent native colloquial Iranian Persian (Farsi, fa-IR), a contemporary, neutral, educated Tehran accent. Warm, conversational and clear, naturally bright mid register, close and intimate studio sound, confident lightly smiling delivery as if speaking directly to a shopkeeper friend. Moderate pace, crisp and unforced, natural pauses, no theatrical delivery. Entirely in Persian.

## دستور و عبارت‌های گفتار

عبارت‌های مرتبط با برش‌های انتخابی آمده‌اند. شمارهٔ برداشت محلی است. زمان‌های برش و مقصد برحسب ثانیه‌اند. متن زیرنویس بدون اعراب کمکی ثبت شده است.

### 3b

گویندگی فارسی معیار ایران. خودمانی و روان، کلمات دقیق و واضح، با لحن طبیعی و صمیمی. جمله‌ها را دقیق بخوان، در فاصلهٔ بین جمله‌ها سکوت کن. ضبط استودیویی، صدای شفاف و بدون موسیقی.

Seed 2803

- `0.20–3.40` مدیریّتِ فُروشگاه می‌تونه ساده‌تر باشه؟
- `3.80–5.75` کالا، فُروش و موجودی.
- `6.10–8.95` این سه تا رو باید کنارِ هم دید.
- `9.50–13.80` کدوم بخشِ مدیریّتِ فُروشگاه برات سخت‌تره؟

### 3

Clean, dry, close studio speech, in fluent colloquial Iranian Persian. Explain directly to one shopkeeper with gentle confidence, friendly inflection, normal speaking pace. Natural brief rests between phrases. Ask the final question with genuine curiosity. Speak only the exact Persian lines, no background sounds.

- `3.63–5.28` از هر کالا...
- `5.63–7.78` چند تا فروختی؟
- `8.13–10.28` چند تا مونده؟

| برداشت | شروع | پایان | مقصد | ضریب سرعت | تنظیم سطح dB |
|---|---|---|---|---|---|
| 3b | 0 | 3.47 | 0 | 1 | 0 |
| 3 | 3.47 | 10.22 | 3.47 | 1 | 0 |
| 3b | 3.6 | 8.95 | 10.54 | 1 | 0 |
| 3b | 9.44 | 14.01 | 16.01 | 1.15 | 0 |
