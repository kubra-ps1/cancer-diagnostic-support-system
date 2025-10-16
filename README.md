# Kanser Teşhis Karar Destek Sistemi

Bu proje, klasik Wisconsin Meme Kanseri veri setini kullanarak, bir patoloji raporundaki hücresel özelliklere dayanarak bir kitlenin iyi huylu (Benign) mu yoksa kötü huylu (Malignant) mu olduğunu tahmin eden uçtan uca bir makine öğrenmesi uygulamasıdır. Proje, sadece bir model oluşturmakla kalmaz, aynı zamanda bu modeli Flask tabanlı bir web arayüzü ile doktorların ve asistanların kullanabileceği pratik bir karar destek aracına dönüştürür.

## Projenin Amacı

Bu projenin temel amacı, bir doktorun teşhis koyarken karşılaştığı "gri bölgelerdeki" vakalara ışık tutmaktır. Özellikle bazı hücresel özelliklerin normal, bazılarının ise şüpheli olduğu durumlarda, modelin 9 farklı özelliği aynı anda değerlendirerek **nicel bir olasılık skoru** üretmesi hedeflenmiştir. Bu araç, bir teşhis aracı olmak yerine, uzmanların karar verme sürecini destekleyen objektif bir ikinci görüş sunar.


## Kullanılan Teknolojiler ve Kütüphaneler

- **Backend:** Python, Flask
- **Veri Analizi ve Modelleme:** Pandas, NumPy, Scikit-learn
- **Veri Görselleştirme:** Matplotlib, Seaborn
- **Frontend:** HTML, CSS
