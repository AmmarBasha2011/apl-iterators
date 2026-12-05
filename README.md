# مكتبة iterators للغة APL

مكتبة iterators للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `iterators`.

## التثبيت

```
عمار مكتبة تحميل iterators
```

أو من داخل مشروعك:

```apl
استورد iterators
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `iterators`، فلازم تكون متسطبة:

```
pip install iterators
```

## الكلمات اللي بتضيفها

**18 عنصراً عربياً** (الدوال: 16، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يتيراتورس_مكرر_بيب_اسينك_مكرر_بيب` | `iterators.iterator_pipe.AsyncIteratorPipe` | دالة |
| `يتيراتورس_مكرر_بيب_اسينك_مكرر_بيب_أغلق` | `iterators.iterator_pipe.AsyncIteratorPipe.close` | دالة |
| `يتيراتورس_مكرر_بيب_اسينك_مكرر_بيب_بوت` | `iterators.iterator_pipe.AsyncIteratorPipe.put` | دالة |
| `يتيراتورس_مكرر_بيب_مكرر_بيب` | `iterators.iterator_pipe.IteratorPipe` | دالة |
| `يتيراتورس_مكرر_بيب_مكرر_بيب_أغلق` | `iterators.iterator_pipe.IteratorPipe.close` | دالة |
| `يتيراتورس_مكرر_بيب_مكرر_بيب_بوت` | `iterators.iterator_pipe.IteratorPipe.put` | دالة |
| `يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر` | `iterators.timeout_iterator.AsyncTimeoutIterator` | دالة |
| `يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_جلب_سينتينيل` | `iterators.timeout_iterator.AsyncTimeoutIterator.get_sentinel` | دالة |
| `يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ضبط_ريسيت_عند_التالي` | `iterators.timeout_iterator.AsyncTimeoutIterator.set_reset_on_next` | دالة |
| `يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ضبط_مهلة` | `iterators.timeout_iterator.AsyncTimeoutIterator.set_timeout` | دالة |
| `يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ينتيروبت` | `iterators.timeout_iterator.AsyncTimeoutIterator.interrupt` | دالة |
| `يتيراتورس_مهلة_مكرر_مهلة_مكرر` | `iterators.timeout_iterator.TimeoutIterator` | دالة |
| `يتيراتورس_مهلة_مكرر_مهلة_مكرر_جلب_سينتينيل` | `iterators.timeout_iterator.TimeoutIterator.get_sentinel` | دالة |
| `يتيراتورس_مهلة_مكرر_مهلة_مكرر_ضبط_ريسيت_عند_التالي` | `iterators.timeout_iterator.TimeoutIterator.set_reset_on_next` | دالة |
| `يتيراتورس_مهلة_مكرر_مهلة_مكرر_ضبط_مهلة` | `iterators.timeout_iterator.TimeoutIterator.set_timeout` | دالة |
| `يتيراتورس_مهلة_مكرر_مهلة_مكرر_ينتيروبت` | `iterators.timeout_iterator.TimeoutIterator.interrupt` | دالة |
| `يتيراتورس_مهلة_مكرر_اسينك_مهلة_مكرر_ZERO_مهلة` | `iterators.timeout_iterator.AsyncTimeoutIterator.ZERO_TIMEOUT` | ثابت |
| `يتيراتورس_مهلة_مكرر_مهلة_مكرر_ZERO_مهلة` | `iterators.timeout_iterator.TimeoutIterator.ZERO_TIMEOUT` | ثابت |
