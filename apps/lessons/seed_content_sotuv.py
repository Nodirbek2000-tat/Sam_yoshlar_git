"""Tayyor startap darsliklari: «Sotuv va o'sish» bo'limi (`seed_content.curriculum()` ulaydi)."""

from .seed_content import question, step

SOTUV_ASOSLARI = {
    'title': "Sotuv asoslari",
    'icon': 'handshake',
    'summary': "Bosimsiz va halol sotish: tinglash, SPIN savollari, e'tirozlarga javob va qaror so'rash.",
    'steps': [
        step("Ko'pchilik «sotuvchi» so'zini eshitsa, majburlab narsa tiqishtiradigan odamni tasavvur qiladi. "
             "Aslida yaxshi sotuv — odamga muammosini hal qilishda yordam berish. Bugun shunday sotishni "
             "o'rganamiz: bosimsiz, halol va natijali.",
             "Sotuv — bu yordam", "tiqishtirish emas",
             ('handshake', "Yordam berish"), ('x', "Bosim emas")),
        step("Birinchi qoida: ko'proq tinglang, kamroq gapiring. Mijoz o'z muammosi haqida qancha ko'p "
             "gapirsa, siz shuncha aniq yechim taklif qilasiz. Suhbatni mahsulotingiz haqida emas, mijoz "
             "haqida savol bilan boshlang.",
             "Ko'proq tinglang", "mijoz gapirsin",
             ('ear', "Tinglang"), ('message-circle', "Savol bering"), ('user', "Mijoz markazda")),
        step("Sotuv to'rt bosqichdan iborat. Bir: ehtiyojni aniqlash. Ikki: shu ehtiyojga mos yechimni "
             "ko'rsatish. Uch: e'tirozlarga javob berish. To'rt: qaror so'rash. Ko'p yoshlar birinchi "
             "bosqichni tashlab, darhol mahsulotni maqtashga o'tib ketadi.",
             "Sotuvning 4 bosqichi", "ehtiyojdan boshlang",
             ('search', "Ehtiyoj"), ('puzzle', "Yechim"), ('shield-check', "E'tiroz"), ('handshake', "Qaror")),
        step("Ehtiyojni aniqlashda SPIN usuli yordam beradi. S — vaziyat savollari: «Hozir buyurtmalarni "
             "qanday qabul qilasiz?». P — muammo savollari: «Bu jarayonda nima eng ko'p qiynaydi?». Avval "
             "vaziyatni bilib olasiz, keyin muammoga o'tasiz.",
             "SPIN: S va P", "vaziyat → muammo",
             ('map', "S — Vaziyat"), ('flame', "P — Muammo")),
        step("I — oqibat savollari: «Shu sababli oyiga nechta buyurtma yo'qotasiz?». N — foyda savollari: "
             "«Agar bu hal bo'lsa, sizga nima beradi?». Shu savollardan keyin mijoz yechimning qiymatini o'zi "
             "aytadi, siz esa faqat tasdiqlaysiz.",
             "SPIN: I va N", "mijoz qiymatni o'zi aytadi",
             ('zap', "I — Oqibat"), ('gift', "N — Foyda")),
        step("Misol: siz kafelarga onlayn buyurtma botini sotyapsiz. «Buyurtmani qanday olasiz?» — "
             "«Telefonda». «Nima qiynaydi?» — «Tushlikda telefon uzilmaydi, xato yozamiz». «Shu sabab nechta "
             "mijoz ketib qoladi?». Endi bot haqidagi taklifingiz o'z-o'zidan mantiqiy bo'ladi.",
             "Misol: kafe uchun bot", "savol → savol → taklif",
             ('store', "Kafe"), ('phone', "Telefon band"), ('smartphone', "Buyurtma boti")),
        step("E'tiroz — rad javobi emas, savol. «Qimmat» ko'pincha «qiymatini tushunmadim» degani: «Nimaga "
             "solishtirganda?» deb so'rang. «O'ylab ko'raman» desa: «Qaysi qismi haqida?» deb aniqlang. "
             "Bahslashmang — tinglang, keyin mijozning o'z raqamlari bilan qiymatni ko'rsating.",
             "E'tirozlarga javob", "«qimmat» = «tushunmadim»",
             ('coins', "«Qimmat»"), ('brain', "«O'ylab ko'raman»"), ('circle-help', "Aniqlang"),
             ('x', "Bahslashmang")),
        step("Oxirgi qadam — qaror so'rash. Ko'pchilik yaxshi suhbatdan keyin «xo'p, keyin gaplashamiz» deb "
             "ketib qoladi. Aniq so'rang: «Ertadan sinab ko'ramizmi?» yoki «Qaysi tarif sizga mos?». Rad "
             "etishsa ham, keyingi qadamni kelishib oling.",
             "Qaror so'rang", "aniq savol — aniq javob",
             ('handshake', "«Boshlaymizmi?»"), ('calendar', "Keyingi qadam"), ('flag', "Aniq kelishuv")),
        step("Xulosa: sotuv — yordam berish. Tinglang, SPIN savollari bilan ehtiyojni aniqlang, yechimni shu "
             "ehtiyojga bog'lang, e'tirozni savol deb qabul qiling va qaror so'rang. Bugun bitta tanish "
             "tadbirkor bilan shu tartibda o'n daqiqalik mashq suhbatini o'tkazing.",
             "Bugungi mashq", "10 daqiqalik mashq suhbati",
             ('ear', "Tinglang"), ('search', "SPIN"), ('shield-check', "E'tiroz"), ('handshake', "Qaror")),
    ],
    'quiz': [
        question("Yaxshi sotuv nimadan boshlanadi?",
                 ["Mahsulotni maqtashdan", "Mijoz ehtiyojini savollar bilan aniqlashdan",
                  "Chegirma taklif qilishdan", "Narxni aytishdan"], 1,
                 "Ehtiyojni bilmasangiz, qaysi yechim kerakligini ham bilmaysiz."),
        question("SPIN usulidagi «P» harfi qanday savollarni bildiradi?",
                 ["Narx savollari", "Shaxsiy savollar", "Muammo savollari: nima qiynaydi?", "Pitch savollari"], 2,
                 "P — muammo: vaziyatdan keyin mijozni nima qiynashini aniqlaymiz."),
        question("Mijoz «qimmat» desa, eng yaxshi javob qaysi?",
                 ["«Nimaga solishtirganda qimmat?» deb aniqlash", "Darhol narxni yarmiga tushirish",
                  "Mijoz bilan bahslashish", "Suhbatni to'xtatish"], 0,
                 "Avval e'tirozning asl sababini bilib olish kerak."),
        question("Yaxshi suhbat oxirida nima qilish kerak?",
                 ["Hech narsa demay ketish", "Yana bir soat mahsulotni maqtash",
                  "«Keyin gaplashamiz» deb xayrlashish", "Aniq qaror yoki keyingi qadamni so'rash"], 3,
                 "Qaror so'ralmasa, eng yaxshi suhbat ham natijasiz qoladi."),
    ],
}

BIRINCHI_MIJOZLAR = {
    'title': "Birinchi 10 ta mijoz",
    'icon': 'users',
    'summary': "Reklamasiz, o'z qo'lingiz bilan Samarqandda birinchi o'nta mijozni topishning aniq rejasi.",
    'steps': [
        step("Birinchi o'nta mijoz — eng qiyin va eng qimmatli mijozlar. Ularni reklama bilan emas, o'z "
             "qo'lingiz bilan topasiz. Bugun Samarqandda birinchi mijozlarni topishning aniq, "
             "bosqichma-bosqich rejasini tuzamiz.",
             "Birinchi 10 ta mijoz", "reklama emas — qo'l mehnati",
             ('users', "10 ta mijoz"), ('hammer', "Qo'l mehnati")),
        step("Startapchilar orasida mashhur maslahat bor: «Kattalashmaydigan ishlarni qiling». Ya'ni har bir "
             "mijozga shaxsan yozing, o'zingiz yetkazib bering, o'zingiz o'rgating. Bu ming kishi uchun "
             "ishlamaydi, lekin birinchi o'ntasi uchun eng yaxshi yo'l.",
             "Kattalashmaydigan ishlar", "har biriga shaxsan",
             ('mail', "Shaxsan yozing"), ('truck', "O'zingiz yetkazing"), ('heart', "G'amxo'rlik")),
        step("Birinchi qadam — ro'yxat. Muammongizga duch kelishi mumkin bo'lgan 50 ta odam yoki biznesni "
             "yozing: tanishlar, tanishlarning tanishlari, kursdoshlar, qarindoshlar, mahalladagi do'konlar. "
             "Har birining yoniga qanday bog'lanishni yozib qo'ying.",
             "50 kishilik ro'yxat", "har biriga — aloqa yo'li",
             ('list-checks', "50 ta kontakt"), ('users', "Tanishlarning tanishlari"),
             ('store', "Mahalla do'konlari")),
        step("Ikkinchi kanal — Telegram guruhlar. Samarqanddagi ota-onalar, tadbirkorlar, talabalar va mahalla "
             "guruhlariga qo'shiling. Darhol reklama tashlamang: avval foydali maslahat bering, savollarga "
             "javob bering. Sizni tanishgach, taklifingiz ham yaxshi qabul qilinadi.",
             "Telegram guruhlar", "avval foyda, keyin taklif",
             ('message-circle', "Guruhlarga qo'shiling"), ('gift', "Foydali maslahat"), ('x', "Spam emas")),
        step("Uchinchi kanal — mahalliy bizneslar. Mahsulotingiz bizneslar uchun bo'lsa, o'zingiz boring. "
             "Siyob bozori atrofidagi do'konlar, kafelar, o'quv markazlariga kirib, egasi bilan besh daqiqa "
             "gaplashing. Yuzma-yuz suhbat ko'pincha xabardan kuchliroq ta'sir qiladi.",
             "Mahalliy bizneslar", "o'zingiz borib gaplashing",
             ('store', "Do'kon va kafelar"), ('map', "Siyob bozori atrofi"), ('handshake', "Yuzma-yuz")),
        step("Shaxsiy xabar shabloni: ismi bilan murojaat qiling, kim tavsiya qilganini ayting, muammoni bir "
             "gapda yozing va kichik narsa so'rang. Masalan: «Assalomu alaykum, Dilshod aka! Sizni Anvar "
             "tavsiya qildi. Kafelarda telefon buyurtmalari chalkashar ekan. Besh daqiqa ko'rsatsam "
             "bo'ladimi?»",
             "Shaxsiy xabar", "qisqa, aniq, kichik so'rov",
             ('user', "Ism bilan"), ('handshake', "Kim tavsiya qildi"), ('flame', "Muammo bir gapda"),
             ('clock', "5 daqiqa so'rang")),
        step("Javob kelmasa, xafa bo'lmang — odamlar band. Ikki-uch kundan keyin muloyim eslatma yozing. "
             "Ba'zan kelishuv birinchi xabardan emas, ikkinchi yoki uchinchi eslatmadan keyin bo'ladi. Har "
             "bir kontakt holatini oddiy jadvalda kuzatib boring.",
             "Eslatma yuboring", "2-3 kundan keyin — muloyim",
             ('repeat', "Eslatma"), ('calendar', "2-3 kun"), ('list-checks', "Kontaktlar jadvali")),
        step("Birinchi mijoz rozi bo'lsa, eng muhim savolni bering: «Yana kimga bu foydali bo'lishi mumkin?». "
             "Mamnun mijozning tavsiyasi — eng ishonchli reklama. Tavsiya uchun kichik rahmat ham taklif "
             "qilishingiz mumkin: chegirma yoki bepul xizmat.",
             "Tavsiya so'rang", "«Yana kimga foydali?»",
             ('users', "Tavsiya"), ('gift', "Kichik rahmat"), ('star', "Mamnun mijoz")),
        step("Xulosa: 50 kishilik ro'yxat tuzing, shaxsiy xabar yozing, Telegram guruhlarda foyda bering, "
             "mahalliy bizneslarga boring, eslatma yuboring va tavsiya so'rang. Bugun ro'yxatdagi birinchi "
             "o'n kishiga shaxsiy xabar yuboring va natijani jadvalga yozing.",
             "Bugungi vazifa", "10 ta shaxsiy xabar",
             ('list-checks', "Ro'yxat"), ('mail', "10 ta xabar"), ('repeat', "Eslatma"), ('users', "Tavsiya")),
    ],
    'quiz': [
        question("«Kattalashmaydigan ishlarni qiling» maslahati nimani anglatadi?",
                 ["Hech qachon o'smaslik", "Faqat katta kompaniyalar bilan ishlash",
                  "Darhol katta reklama berish", "Birinchi mijozlar bilan shaxsan, qo'lda ishlash"], 3,
                 "Boshida har bir mijozga shaxsiy e'tibor eng yaxshi natija beradi."),
        question("Telegram guruhda o'zingizni qanday tutish kerak?",
                 ["Avval foydali maslahat berish, keyin taklif qilish", "Har kuni reklama tashlash",
                  "Hammaga shaxsiy xabarda reklama yuborish", "Faqat jim kuzatib turish"], 0,
                 "Odamlar avval foyda ko'rsatgan odamga ishonadi."),
        question("Shaxsiy xabarga javob kelmasa nima qilasiz?",
                 ["Kontaktni darhol o'chirasiz", "Har soatda xabar yozasiz",
                  "Ikki-uch kundan keyin muloyim eslatma yuborasiz", "Loyihani to'xtatasiz"], 2,
                 "Odamlar band bo'ladi — muloyim eslatma ko'pincha suhbatni tiklaydi."),
        question("Mamnun birinchi mijozdan nima so'rash kerak?",
                 ["Kattaroq chegirma", "Yana kimga mahsulot foydali bo'lishi mumkinligini",
                  "Bepul ishlab berishni", "Raqobatchilar haqida g'iybat"], 1,
                 "Mamnun mijozning tavsiyasi — eng ishonchli yangi mijoz manbai."),
    ],
}

UNIT_EKONOMIKA = {
    'title': "Pul va unit-ekonomika",
    'icon': 'coins',
    'summary': "Narx, tannarx, mijoz jalb qilish narxi (CAC) va mijoz qiymati (LTV) — so'mdagi oddiy misolda.",
    'steps': [
        step("Ba'zi bizneslar savdosi yaxshi bo'lsa ham, pulsiz qoladi. Sababi — har bir sotuvda aslida zarar "
             "ko'rishadi va buni bilishmaydi. Bugun bitta sotuv va bitta mijozdan qancha foyda qolishini "
             "hisoblashni o'rganamiz. Buni unit-ekonomika deyishadi.",
             "Savdo bor, pul yo'q?", "har bir sotuvni hisoblang",
             ('shopping-cart', "Savdo ko'p"), ('wallet', "Pul yo'q")),
        step("Unit — bu bitta birlik: bitta sotilgan porsiya, bitta o'quvchi yoki bitta obuna. Bitta birlikda "
             "foyda bo'lsa, o'sish sizni boyitadi. Bitta birlikda zarar bo'lsa, o'sish faqat zararni "
             "ko'paytiradi.",
             "Unit nima?", "bitta birlik — bitta sotuv",
             ('package', "Bitta porsiya"), ('graduation-cap', "Bitta o'quvchi"), ('repeat', "Bitta obuna")),
        step("Palov yetkazish xizmatini olamiz, raqamlar shartli. Bir porsiya narxi — 35 ming so'm. "
             "Xarajatlar: masalliqlar 18 ming, idish 2 ming, yetkazib berish 5 ming, jami 25 ming. Demak, har "
             "porsiyadan 10 ming so'm yalpi foyda qoladi.",
             "Narx va tannarx", "35 000 − 25 000 = 10 000 so'm",
             ('coins', "Narx: 35 000"), ('package', "Tannarx: 25 000"), ('wallet', "Foyda: 10 000")),
        step("Endi mijoz jalb qilish narxi — CAC. Faraz qiling, reklama va listovkalarga 300 ming so'm "
             "sarfladingiz va 20 ta yangi mijoz keldi. 300 mingni 20 ga bo'lamiz: bitta mijozni jalb qilish "
             "15 ming so'mga tushdi.",
             "Mijoz jalb qilish narxi", "CAC = 300 000 ÷ 20 = 15 000",
             ('megaphone', "Reklama: 300 000"), ('users', "20 ta mijoz"), ('target', "CAC: 15 000")),
        step("Qarang: bitta buyurtmadan 10 ming foyda qoladi, mijozni jalb qilish esa 15 ming turadi. Mijoz "
             "faqat bir marta buyurtma bersa, har bir yangi mijozda 5 ming so'm zarar ko'rasiz. Demak, mijoz "
             "qaytib kelishi juda muhim.",
             "Bir martalik mijoz — zarar", "10 000 − 15 000 = −5 000",
             ('x', "Bir marta buyurtma"), ('repeat', "Qaytib kelishi kerak")),
        step("Mijozning umrboqiy qiymati — LTV: mijoz siz bilan bo'lgan butun davrda keltiradigan foyda. "
             "Faraz qilaylik, mijoz oyiga ikki marta, olti oy davomida buyurtma beradi — bu 12 ta buyurtma. "
             "12 ni 10 mingga ko'paytirsak, LTV 120 ming so'm.",
             "Mijoz umrboqiy qiymati", "LTV = 12 × 10 000 = 120 000",
             ('calendar', "6 oy"), ('repeat', "12 ta buyurtma"), ('trending-up', "LTV: 120 000")),
        step("Endi taqqoslang: LTV 120 ming, CAC 15 ming. Mijoz uni jalb qilishga ketgan puldan ancha ko'p "
             "foyda keltiradi — bu yaxshi belgi. LTV CAC dan kichik bo'lsa, reklamani ko'paytirish faqat "
             "zararni oshiradi. Avval mijozni qaytaradigan sabab yarating.",
             "LTV va CAC", "LTV > CAC bo'lishi shart",
             ('scale', "Taqqoslang"), ('check', "LTV katta — yaxshi"), ('x', "LTV kichik — xavf")),
        step("Raqamlarni qanday yaxshilash mumkin? Qo'shimcha mahsulot taklif qiling, masalan salat va choy. "
             "Tannarxni kamaytiring: masalliqni ulgurji oling. CAC ni pasaytiring: tavsiyalar orqali. LTV ni "
             "oshiring: sifatni saqlang va doimiy mijozga bonus bering.",
             "Raqamlarni yaxshilash", "har bir raqamga bitta harakat",
             ('coins', "Qo'shimcha mahsulot"), ('package', "Ulgurji xarid"), ('users', "Tavsiyalar"),
             ('gift', "Doimiy mijozga bonus")),
        step("Xulosa: bitta sotuvdan qancha foyda qolishini, bitta mijoz qanchaga tushishini va u jami qancha "
             "foyda keltirishini biling. Bugun o'z loyihangiz uchun narx, tannarx, CAC va LTV ni oddiy "
             "jadvalda hisoblang — taxminiy raqamlar bilan bo'lsa ham.",
             "Bugungi vazifa", "4 ta raqam — 1 ta jadval",
             ('coins', "Narx"), ('package', "Tannarx"), ('target', "CAC"), ('trending-up', "LTV")),
    ],
    'quiz': [
        question("Porsiya narxi 35 000 so'm, tannarxi 25 000 so'm. Bir porsiyadan qancha yalpi foyda qoladi?",
                 ["60 000 so'm", "10 000 so'm", "25 000 so'm", "35 000 so'm"], 1,
                 "Narxdan tannarx ayiriladi: 35 000 − 25 000 = 10 000 so'm."),
        question("Reklamaga 300 000 so'm sarflandi va 20 ta yangi mijoz keldi. CAC qancha?",
                 ["6 000 so'm", "20 000 so'm", "15 000 so'm", "300 000 so'm"], 2,
                 "Xarajat mijozlar soniga bo'linadi: 300 000 ÷ 20 = 15 000 so'm."),
        question("LTV nima?",
                 ["Mijoz siz bilan bo'lgan butun davrda keltiradigan foyda", "Bitta porsiya narxi",
                  "Reklama byudjeti", "Ishchilar soni"], 0,
                 "LTV mijozning barcha buyurtmalaridan qolgan foydani ko'rsatadi."),
        question("LTV CAC dan kichik bo'lsa, nima bo'ladi?",
                 ["Reklamani ko'paytirish kerak", "Biznes albatta tez o'sadi", "Hech narsa o'zgarmaydi",
                  "Har bir yangi mijoz zarar keltiradi"], 3,
                 "Mijoz jalb qilish undan olinadigan foydadan qimmatga tushadi."),
    ],
}

PITCH_VA_INVESTOR = {
    'title': "Pitch va investor",
    'icon': 'presentation',
    'summary': "10 slaydli pitch, bir daqiqalik taqdimot, investor nimaga qarashi va qanday mashq qilish.",
    'steps': [
        step("Investor bilan uchrashuv. Sizda bir necha daqiqa bor, u esa ko'plab loyihalarni ko'rgan. Qanday "
             "qilib aynan sizni eslab qoladi? Javob — aniq, qisqa va dalilga asoslangan pitch. Bugun uni "
             "qadamma-qadam tuzamiz.",
             "Bir necha daqiqa", "aniq, qisqa, dalilli",
             ('presentation', "Pitch"), ('clock', "Vaqt kam"), ('eye', "Esda qolish")),
        step("O'n slaydli pitchning birinchi yarmi: bir — loyiha nomi va bir gaplik tavsif; ikki — muammo; "
             "uch — yechim; to'rt — bozor: kimlar va qancha; besh — mahsulot qanday ishlaydi, iloji bo'lsa "
             "jonli ko'rsating.",
             "Slaydlar 1-5", "5. Mahsulot — jonli ko'rsating",
             ('flag', "1. Nom va tavsif"), ('flame', "2. Muammo"), ('puzzle', "3. Yechim"), ('globe', "4. Bozor")),
        step("Ikkinchi yarmi: olti — biznes model, qanday pul topasiz; yetti — natijalar: mijozlar, sotuv, "
             "o'sish; sakkiz — raqobat va farqingiz; to'qqiz — jamoa; o'n — qancha mablag' so'rayapsiz va uni "
             "nimaga sarflaysiz.",
             "Slaydlar 6-10", "10. So'rov — qancha va nimaga",
             ('coins', "6. Biznes model"), ('trending-up', "7. Natijalar"), ('swords', "8. Raqobat"),
             ('users', "9. Jamoa")),
        step("Eng kuchli slayd — natijalar. Chiroyli rejalar emas, haqiqiy raqamlar: nechta mijoz pul to'ladi, "
             "sotuv oyma-oy qanday o'zgaryapti, nechta odam qaytib keldi. Kichik bo'lsa ham haqiqiy natija "
             "katta va'dadan kuchliroq.",
             "Natijalar — eng kuchli", "kichik fakt > katta va'da",
             ('chart-column', "Haqiqiy raqamlar"), ('users', "To'lagan mijozlar"), ('trending-up', "Oyma-oy")),
        step("Bir daqiqalik pitch ham tayyorlab qo'ying — tadbirda yoki tasodifiy uchrashuvda kerak bo'ladi. "
             "Tuzilma: kimning qanday muammosi bor, siz uni qanday hal qilasiz, qanday natijaga erishdingiz va "
             "sizga nima kerak. To'rt gap — bir daqiqa.",
             "Bir daqiqalik pitch", "4 gap — 1 daqiqa",
             ('flame', "Muammo"), ('puzzle', "Yechim"), ('trophy', "Natija"), ('handshake', "So'rov")),
        step("Shunday pitch bo'lishi mumkin: «Samarqanddagi o'quv markazlari to'lovlarni daftarda yuritadi, "
             "qarzdorlarni topishga soatlab vaqt ketadi. Biz Telegram bot yasadik: to'lov va eslatmalar "
             "avtomatik. Uch oyda o'n ikki markaz pullik foydalanmoqda. Endi butun shaharni qamrash uchun "
             "hamkor izlayapmiz».",
             "Pitch misoli", "muammo → yechim → natija → so'rov",
             ('graduation-cap', "O'quv markazlari"), ('smartphone', "Telegram bot"), ('check', "12 ta markaz")),
        step("Investor nimalarni tekshiradi? Birinchi — jamoa: bu odamlar ishni oxiriga yetkaza oladimi? "
             "Ikkinchi — muammo va bozor yetarlicha kattami. Uchinchi — natijalar va mijozlar dalili. "
             "To'rtinchi — raqamlarni bilasizmi: CAC, LTV, xarajatlar.",
             "Investor nimaga qaraydi?", "g'oyaga emas — dalilga",
             ('users', "Jamoa"), ('globe', "Bozor hajmi"), ('chart-column', "Natijalar"), ('coins', "Raqamlar")),
        step("Pitchni kamida o'n marta ovoz chiqarib mashq qiling, vaqtni o'lchang va o'zingizni videoga yozib "
             "ko'ring. Do'stlaringizdan qiyin savollar berishni so'rang. Javobini bilmagan savolga «Bilmayman, "
             "aniqlab xabar beraman» deyish — to'qib gapirishdan yaxshiroq.",
             "Mashq qiling", "«bilmayman» — to'qishdan yaxshi",
             ('repeat', "10 marta mashq"), ('clock', "Vaqtni o'lchang"), ('smartphone', "Videoga yozing"),
             ('circle-help', "Qiyin savollar")),
        step("Xulosa: o'n slayd, bir daqiqalik pitch, haqiqiy natijalar va raqamlarni bilish. Investor "
             "g'oyaga emas, dalil va jamoaga ishonadi. Bugun bir daqiqalik pitchingizni yozing, uch marta "
             "ovoz chiqarib ayting va bir do'stingizdan fikr so'rang.",
             "Bugungi vazifa", "1 daqiqa — 3 marta",
             ('pen-tool', "Pitchni yozing"), ('repeat', "3 marta ayting"), ('ear', "Fikr so'rang")),
    ],
    'quiz': [
        question("Pitchdagi eng kuchli slayd odatda qaysi?",
                 ["Logotip slaydi", "Haqiqiy natijalar va raqamlar slaydi", "Rahmat slaydi", "Rangli fon slaydi"], 1,
                 "Haqiqiy natija — loyiha ishlayotganining eng yaxshi dalili."),
        question("Bir daqiqalik pitch tuzilmasi qaysi?",
                 ["Muammo — yechim — natija — so'rov", "Salom — tarix — xayr", "Narx — chegirma — aksiya",
                  "Jamoa — ofis — mebel"], 0,
                 "To'rt gapda eng muhim narsalar aytiladi."),
        question("Investor nimani birinchilardan bo'lib tekshiradi?",
                 ["Ofis qayerda joylashganini", "Slayd ranglarini", "Jamoani: ishni oxiriga yetkaza oladimi",
                  "Pitch necha sahifa ekanini"], 2,
                 "G'oyani jamoa amalga oshiradi, shuning uchun jamoa juda muhim."),
        question("Investor javobini bilmagan savol bersa, nima qilish kerak?",
                 ["Ishonch bilan to'qib gapirish", "Savolni eshitmaganga olish", "Mavzuni o'zgartirish",
                  "«Bilmayman, aniqlab xabar beraman» deyish"], 3,
                 "Halollik ishonch uyg'otadi, to'qilgan javob esa uni yo'qotadi."),
    ],
}

SALES_LESSONS = [SOTUV_ASOSLARI, BIRINCHI_MIJOZLAR, UNIT_EKONOMIKA, PITCH_VA_INVESTOR]
