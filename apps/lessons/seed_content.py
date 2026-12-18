"""Tayyor startap darsliklari: «G'oya va mijoz» va «Mahsulot va bozor» bo'limlari.

`seed_darsliklar` buyrug'i `curriculum()` ro'yxatini bazaga yozadi. «Sotuv va o'sish»
bo'limi hajm sababli `seed_content_sotuv.py` faylida.

Har qadam: `narration` — ovozda o'qiladigan 1-3 gap, `board` — doskadagi sarlavha,
qisqa izoh va ikonkali bandlar (ikonkalar `ai.BOARD_ICONS` ro'yxatidan).
"""


def step(narration, heading, note='', *items):
    """Doskadagi bitta qadam; `items` — (ikonka, yozuv) juftliklari."""
    return {
        'narration': narration,
        'board': {
            'heading': heading,
            'note': note,
            'items': [{'icon': icon, 'label': label} for icon, label in items],
        },
    }


def question(text, options, correct, explanation):
    return {'text': text, 'options': options, 'correct': correct, 'explanation': explanation}


# --------------------------------------------------------------------------
# 1-bo'lim: G'oya va mijoz
# --------------------------------------------------------------------------

MUAMMO_VA_GOYA = {
    'title': "Muammo va g'oya",
    'icon': 'lightbulb',
    'summary': "Yaxshi startap chiroyli g'oyadan emas, odamlarni qiynayotgan haqiqiy muammodan boshlanadi.",
    'steps': [
        step("Tasavvur qiling: siz ajoyib ilova o'ylab topdingiz, olti oy ishladingiz, lekin uni hech kim "
             "yuklab olmadi. Nega? Chunki ilova hech kimning muammosini hal qilmagan edi. Bugun aynan shu "
             "xatodan qanday qochishni o'rganamiz.",
             "G'oya yetarlimi?", "6 oy mehnat — 0 ta mijoz",
             ('lightbulb', "Ajoyib g'oya"), ('x', "Mijoz yo'q")),
        step("Startap g'oyadan emas, muammodan boshlanadi. G'oya — bu sizning taxminingiz, muammo esa "
             "odamlar har kuni duch keladigan haqiqat. Avval muammoni toping, yechim keyin o'zi keladi.",
             "Avval muammo", "muammo → yechim, aksincha emas",
             ('flame', "Muammo"), ('lightbulb', "Yechim"), ('users', "Mijoz")),
        step("Qanday muammo yaxshi? Birinchidan, u tez-tez takrorlanadi. Ikkinchidan, odamlarga vaqt yoki "
             "pul yo'qotadi. Uchinchidan, odamlar uni allaqachon qandaydir yo'l bilan hal qilishga urinmoqda. "
             "Urinishmayotgan bo'lsa, demak muammo unchalik og'rimaydi.",
             "Og'riqli muammo", "3 ta belgi",
             ('repeat', "Tez-tez takrorlanadi"), ('coins', "Pul, vaqt yo'qotadi"),
             ('hammer', "Yechim izlashadi")),
        step("Ba'zi g'oyalar vitaminga o'xshaydi: bo'lsa yaxshi, bo'lmasa ham yashasa bo'ladi. Boshqalari "
             "dori: ularsiz og'riq davom etadi. Odamlar dori uchun pul to'laydi, vitaminni esa ko'pincha "
             "unutib qo'yadi. Sizning g'oyangiz qaysi biri?",
             "Vitaminmi yoki dori?", "dori uchun pul to'lashadi",
             ('heart', "Vitamin — yoqimli"), ('shield-check', "Dori — zarur")),
        step("Samarqanddan misol. Bir o'quv markazi har oy o'quvchilar to'lovini daftarga yozadi, kim "
             "qarzdorligini topish uchun soatlab vaqt ketadi. Bu — haqiqiy, takrorlanadigan va vaqt yeydigan "
             "muammo. Mana shunday muammo atrofida startap qurish mumkin.",
             "Misol: o'quv markazi", "to'lovlar daftarda — chalkash",
             ('graduation-cap', "O'quv markazi"), ('file-text', "Daftardagi to'lovlar"),
             ('clock', "Soatlab vaqt")),
        step("Muammolarni qayerdan topasiz? Atrofingizni kuzating: kundalik hayotda nima jahlingizni "
             "chiqaradi? Oila biznesi, bozor, mahalladagi do'konlar, universitet — hammasi muammolarga to'la. "
             "Odamlar «qani endi…» deb boshlagan gaplarni yozib boring.",
             "Muammo qayerda?", "«qani endi…» gaplarini yozing",
             ('eye', "Atrofni kuzating"), ('store', "Bozor va do'konlar"),
             ('building', "Oila biznesi"), ('ear', "Odamlarni tinglang")),
        step("Muammoni bir gapda yozing: kim, qanday vaziyatda, nimadan qiynaladi. Masalan: «Samarqanddagi "
             "kichik o'quv markazlari egalari oylik to'lovlarni kuzatishga har hafta bir necha soat "
             "sarflaydi». Aniq yozilgan muammo — yarim yechim.",
             "Muammo bir gapda", "kim + qachon + nima qiynaydi",
             ('user', "Kim?"), ('map', "Qaysi vaziyatda?"), ('flame', "Nima qiynaydi?")),
        step("Xulosa: g'oyaga emas, muammoga oshiq bo'ling. Muammo tez-tez takrorlansin, og'risin va "
             "odamlar yechim izlayotgan bo'lsin. Bugun atrofingizdan uchta muammoni yozing va har birini "
             "bir gapda ifodalang.",
             "Bugungi vazifa", "3 ta muammo — 3 ta gap",
             ('check', "Muammoga oshiq bo'ling"), ('list-checks', "3 ta muammo yozing"),
             ('pen-tool', "Bir gapda ifodalang")),
    ],
    'quiz': [
        question("Yaxshi startap odatda nimadan boshlanadi?",
                 ["Chiroyli logotipdan", "Katta investitsiyadan", "Haqiqiy, og'riqli muammodan",
                  "Ilova dizaynidan"], 2,
                 "Odamlar muammoni hal qilish uchun pul to'laydi, g'oya esa faqat taxmin."),
        question("Qaysi belgi muammo haqiqatan og'riqli ekanini ko'rsatadi?",
                 ["Odamlar uni allaqachon qandaydir yo'l bilan hal qilishga urinmoqda",
                  "Do'stlaringiz g'oyani maqtadi", "Bu muammo haqida hech kim gapirmaydi",
                  "Muammo yilda bir marta uchraydi"], 0,
                 "Odamlar yechim izlayotgan bo'lsa, muammo ularni chindan qiynaydi."),
        question("«Dori» turidagi mahsulot «vitamin»dan nimasi bilan farq qiladi?",
                 ["Arzonligi bilan", "Usiz og'riq davom etadi, shuning uchun odamlar pul to'laydi",
                  "Faqat yoshlar uchunligi bilan", "Reklamasi ko'pligi bilan"], 1,
                 "Dori zarur narsa — odamlar unga pul to'lashga tayyor."),
        question("Muammo qaysi variantda to'g'ri yozilgan?",
                 ["Odamlarga yaxshi ilova kerak", "Mening ilovam hammaga yoqadi", "Biznes qilish qiyin",
                  "Kichik o'quv markazlari egalari to'lovlarni kuzatishga har hafta soatlab vaqt sarflaydi"], 3,
                 "Unda kim, qanday vaziyatda va nimadan qiynalishi aniq aytilgan."),
    ],
}

MIJOZ_BILAN_SUHBAT = {
    'title': "Mijoz bilan suhbat",
    'icon': 'message-circle',
    'summary': "G'oyangiz haqida emas, odamning o'tmishdagi tajribasi haqida so'rab, haqiqatni bilib olish.",
    'steps': [
        step("Do'stingizga g'oyangizni aytsangiz, u nima deydi? «Zo'r g'oya, albatta ishlaydi!» Lekin bu gap "
             "hech narsani isbotlamaydi. Odamlar xafa qilmaslik uchun maqtab qo'yishadi. Bugun haqiqatni "
             "bilish uchun qanday savol berishni o'rganamiz.",
             "«Zo'r g'oya!»", "maqtov ≠ isbot",
             ('thumbs-up', "Xushomad maqtov"), ('circle-help', "Haqiqat qayerda?")),
        step("Asosiy qoida oddiy: g'oyangiz haqida emas, odamning hayoti haqida so'rang. Uning fikrini emas, "
             "o'tmishda nima qilganini so'rang. Fikr o'zgarib turadi, qilingan ish esa fakt. Bu usul «Mom "
             "Test» deb ataladi: hatto onangiz ham sizni aldab qo'ya olmaydigan savollar.",
             "Mom Test qoidasi", "fikr emas — o'tmishdagi ish",
             ('x', "G'oya haqida"), ('check', "Hayoti haqida"), ('clock', "O'tmishdagi ish")),
        step("Yomon savollarga misol: «Shunday ilovadan foydalanarmidingiz?», «Bunga qancha to'lagan "
             "bo'lardingiz?», «G'oyam yoqdimi?». Bu savollar kelajak haqida, javob esa faqat xayol. Odam "
             "«ha» deydi-yu, keyin hech narsa sotib olmaydi.",
             "Yomon savollar", "kelajak haqida = xayol",
             ('x', "Foydalanarmidingiz?"), ('x', "Qancha to'lardingiz?"), ('x', "Yoqdimi?")),
        step("Mana uchta yaxshi savol. Birinchi: «Bu muammo oxirgi marta qachon bo'lgan?». Ikkinchi: "
             "«O'shanda uni qanday hal qildingiz?». Uchinchi: «Bunga hozir qancha vaqt yoki pul "
             "sarflayapsiz?». Javoblar muammo haqiqiymi yoki yo'qligini ko'rsatadi.",
             "3 ta yaxshi savol", "o'tmish va raqamlar haqida",
             ('calendar', "Oxirgi marta qachon?"), ('hammer', "Qanday hal qildingiz?"),
             ('coins', "Qancha sarflayapsiz?")),
        step("Suhbatda mahsulotingizni sotishga urinmang. Siz gapirsangiz, faqat o'zingiz bilgan narsani "
             "eshitasiz. Gapning ko'p qismini odamga bering, siz esa tinglang va qo'shimcha so'rang: «Nega?», "
             "«Keyin nima bo'ldi?», «Batafsilroq aytib bering-chi».",
             "Sotmang, tinglang", "ko'proq u gapirsin",
             ('ear', "Ko'proq tinglang"), ('message-circle', "«Nega?» deb so'rang"), ('x', "G'oyani sotmang")),
        step("Misol: siz palov yetkazib berish xizmatini o'ylayapsiz. Ofis xodimidan «Palov yetkazib bersak "
             "buyurtma berasizmi?» deb so'ramang. O'rniga so'rang: «O'tgan hafta tushlikni qayerda yedingiz? "
             "Qancha vaqt ketdi? Nima yoqmadi?». Javoblar haqiqiy muammoni ochadi.",
             "Misol: palov yetkazish", "o'tgan hafta tushlik qanday o'tdi?",
             ('briefcase', "Ofis xodimi"), ('clock', "Tushlikka ketgan vaqt"), ('truck', "Yetkazib berish")),
        step("Kim bilan gaplashasiz? Muammo aynan kimda bo'lsa, o'sha odamlar bilan: do'stlaringiz emas, "
             "haqiqiy potensial mijozlar. Kamida 10-15 ta suhbat qiling va har birini darhol yozib oling: "
             "nima dedi, nimadan qiynaladi, hozir nima qilyapti.",
             "Kim bilan gaplashish?", "do'stlar emas — mijozlar",
             ('users', "Haqiqiy mijozlar"), ('list-checks', "10-15 ta suhbat"), ('pen-tool', "Darhol yozing")),
        step("Suhbat yaxshi o'tganini qanday bilasiz? Eng kuchli signal — maqtov emas, harakat. Odam yana "
             "vaqt ajratadi, sizni boshqa odamga tanishtiradi yoki oldindan to'lashga rozi bo'ladi. Shunday "
             "qadam bo'lmasa, demak qiziqish hali kuchsiz.",
             "Haqiqiy signal", "maqtov emas — harakat",
             ('calendar', "Vaqt ajratdi"), ('handshake', "Tanishtirdi"), ('wallet', "Oldindan to'ladi")),
        step("Xulosa: g'oya haqida emas, hayot haqida so'rang; kelajak haqida emas, o'tmish haqida so'rang; "
             "gapirmang, tinglang. Bu hafta muammongizga duch keladigan beshta odam bilan suhbatlashing va "
             "uchta yaxshi savolni bering.",
             "Bu haftaga vazifa", "5 ta suhbat",
             ('check', "Hayot haqida"), ('clock', "O'tmish haqida"), ('ear', "Tinglang"),
             ('flag', "5 ta suhbat")),
    ],
    'quiz': [
        question("Qaysi savol Mom Test qoidasiga mos keladi?",
                 ["Mening ilovamdan foydalanarmidingiz?",
                  "Bu muammo oxirgi marta qachon bo'lgan va uni qanday hal qildingiz?",
                  "G'oyam sizga yoqdimi?", "Bunga qancha to'lagan bo'lardingiz?"], 1,
                 "U kelajakdagi xayol emas, o'tmishdagi haqiqiy harakat haqida so'raydi."),
        question("Nega «G'oyam yoqdimi?» savoli yomon?",
                 ["Odamlar xafa qilmaslik uchun shunchaki maqtab qo'yishi mumkin", "Juda uzun savol",
                  "Uni faqat investorga berish mumkin", "Bu savolga hech kim javob bermaydi"], 0,
                 "Fikr va maqtov hech narsani isbotlamaydi — faqat qilingan ish fakt."),
        question("Suhbat davomida siz nima qilishingiz kerak?",
                 ["Mahsulotni iloji boricha ko'proq maqtash", "Darhol narxni aytish",
                  "Ko'proq tinglash va «Nega?» deb qo'shimcha so'rash", "Suhbatni 2 daqiqada tugatish"], 2,
                 "Mijoz qancha ko'p gapirsa, muammo haqida shuncha ko'p bilib olasiz."),
        question("Qaysi biri qiziqishning eng kuchli signali?",
                 ["«Zo'r g'oya» degan gap", "Postga «like» bosish", "«Keyin ko'ramiz» degan javob",
                  "Oldindan to'lashga rozi bo'lish"], 3,
                 "Pul yoki vaqt berish — har qanday maqtovdan kuchliroq dalil."),
    ],
}

QIYMAT_TAKLIFI = {
    'title': "Qiymat taklifi",
    'icon': 'gift',
    'summary': "Mijoz nima uchun aynan sizni tanlashi kerakligini bitta aniq gapda aytishni o'rganamiz.",
    'steps': [
        step("Sizda mijozni qiziqtirish uchun bir necha soniya bor. Agar u mahsulotingiz nima uchun "
             "kerakligini darhol tushunmasa, keyingi postga o'tib ketadi. Shu soniyalarda aytiladigan gap — "
             "qiymat taklifi. Bugun uni yozishni o'rganamiz.",
             "Bir necha soniya", "tushunmasa — ketadi",
             ('clock', "Bir necha soniya"), ('eye', "Birinchi taassurot")),
        step("Qiymat taklifi — mijozga nima uchun aynan sizni tanlashi kerakligini aytadigan va'da. U "
             "funksiyalar ro'yxati emas. U mijoz hayotida nima o'zgarishini aytadi: qaysi og'riqni "
             "kamaytirasiz va qanday foyda berasiz.",
             "Qiymat taklifi nima?", "funksiya emas — o'zgarish",
             ('gift', "Va'da"), ('heart', "Mijoz foydasi"), ('x', "Funksiyalar ro'yxati emas")),
        step("Avval mijozning og'riqlarini yozing. Og'riq — uni bezovta qiladigan, vaqt yoki pul "
             "yo'qotadigan narsa. Masalan, Samarqandga kelgan turist uchun: gid qimmat, ma'lumot tushunarsiz "
             "tilda, qaysi yodgorlik qachon ochiqligini bilmaydi.",
             "Mijoz og'riqlari", "nima bezovta qiladi?",
             ('flame', "Gid qimmat"), ('circle-help', "Ma'lumot tushunarsiz"), ('clock', "Ish vaqti noma'lum")),
        step("Endi foydalarni yozing: mijoz nimaga erishmoqchi, nima uni xursand qiladi? Turist uchun: "
             "tarixni qiziqarli tinglash, vaqtni tejash, chiroyli suratga tushish joylarini topish. Yaxshi "
             "mahsulot og'riqni kamaytiradi va foydani oshiradi.",
             "Mijoz foydalari", "nima xursand qiladi?",
             ('star', "Qiziqarli tarix"), ('clock', "Vaqt tejash"), ('map', "Eng yaxshi joylar")),
        step("Oddiy formula: «Biz [kim]ga [qaysi muammo]ni [qanday usul bilan] hal qilishga yordam beramiz, "
             "[alternativa]dan farqli ravishda». Har bir bo'sh joyni umumiy so'zlar bilan emas, aniq so'zlar "
             "bilan to'ldiring.",
             "Bir gap formulasi", "kim + muammo + usul + farq",
             ('user', "Kimga?"), ('flame', "Qaysi muammo?"), ('zap', "Qanday usul?"), ('star', "Farqingiz?")),
        step("Misol: «Samarqandga kelgan turistlarga Registon va Shohi Zinda tarixini o'z telefonida, o'z "
             "tilida audio gid orqali tinglashga yordam beramiz — qimmat gid yollamasdan, o'zlariga qulay "
             "vaqtda». Qarang: kim, muammo, usul va farq — hammasi bitta gapda.",
             "Misol: audio gid", "turistga — o'z tilida, o'z vaqtida",
             ('smartphone', "Telefonda audio gid"), ('globe', "O'z tilida"), ('coins', "Qimmat gidsiz")),
        step("Ko'p uchraydigan xatolar: «eng yaxshi», «sifatli», «zamonaviy» kabi bo'sh so'zlar; hammaga "
             "birdan murojaat qilish; texnologiya haqida gapirib, foydani unutish. Mijozga «sun'iy intellekt» "
             "emas, «har kuni bir soat tejaysiz» kabi aniq natija qiziq.",
             "Ko'p xatolar", "«eng yaxshi» — bo'sh so'z",
             ('x', "Bo'sh so'zlar"), ('x', "Hammaga birdan"), ('x', "Faqat texnologiya")),
        step("Qiymat taklifini sinab ko'ring: loyihangizni bilmagan odamga o'qib bering va mahsulot nima "
             "qilishini o'z so'zlari bilan aytib berishini so'rang. To'g'ri aytib bersa — gapingiz tushunarli. "
             "Chalkashsa, soddalashtiring.",
             "Sinab ko'ring", "o'z so'zlari bilan aytib bersin",
             ('users', "Begona odamga o'qing"), ('repeat', "Qaytarib aytsin"), ('pen-tool', "Soddalashtiring")),
        step("Xulosa: og'riq va foydalarni yozing, formula bo'yicha bitta gap tuzing va uni begona odamda "
             "sinab ko'ring. Bugun o'z loyihangiz uchun qiymat taklifining uchta variantini yozing va eng "
             "tushunarlisini tanlang.",
             "Bugungi vazifa", "3 variant → 1 ta eng aniq",
             ('flame', "Og'riqlar"), ('star', "Foydalar"), ('pen-tool', "3 ta variant"),
             ('trophy', "Eng aniqini tanlang")),
    ],
    'quiz': [
        question("Qiymat taklifi nima?",
                 ["Mahsulot funksiyalarining to'liq ro'yxati",
                  "Mijoz nima uchun aynan sizni tanlashi kerakligini aytadigan va'da",
                  "Kompaniya logotipi", "Narxlar jadvali"], 1,
                 "U mijoz hayotida nima o'zgarishini qisqa va aniq aytadi."),
        question("Quyidagilardan qaysi biri turistning «og'rig'i»?",
                 ["Gid xizmati qimmatligi", "Chiroyli suratga tushish istagi", "Tarixni qiziqarli tinglash",
                  "Do'stlariga sayohatini ko'rsatish"], 0,
                 "Og'riq — mijozni bezovta qiladigan yoki pul, vaqt yo'qotadigan narsa; qolganlari foyda."),
        question("Qiymat taklifi formulasida qaysi qism yo'q?",
                 ["Kim uchun", "Qaysi muammo", "Alternativadan farq", "Jamoa a'zolarining ismlari"], 3,
                 "Formula mijoz, muammo, usul va farq haqida — jamoa bu yerda kerak emas."),
        question("Qiymat taklifi tushunarli ekanini qanday tekshirasiz?",
                 ["Faqat o'zingiz qayta o'qiysiz", "Unga ko'proq «eng yaxshi» so'zini qo'shasiz",
                  "Begona odamga o'qib, uni o'z so'zlari bilan aytib berishini so'raysiz",
                  "Ingliz tiliga tarjima qilasiz"], 2,
                 "Begona odam to'g'ri aytib bersa, gapingiz haqiqatan tushunarli."),
    ],
}

BIZNES_MODEL = {
    'title': "Biznes model",
    'icon': 'layers',
    'summary': "Lean Canvas yordamida biznesingiz qanday ishlashi va pul qayerdan kelishini bir sahifada ko'ramiz.",
    'steps': [
        step("Mijoz ham bor, mahsulot ham bor. Lekin pul qayerdan keladi va qayerga ketadi? Biznes model "
             "shu savolga javob beradi. Uni bir varaq qog'ozda chizish mumkin — bu vosita Lean Canvas deb "
             "ataladi.",
             "Pul qayerdan keladi?", "hammasi bir varaqda",
             ('file-text', "Bir varaq"), ('layers', "Lean Canvas")),
        step("Lean Canvas to'qqizta katakdan iborat va har bir katak — bitta savol. Uzun biznes-reja yozish "
             "shart emas, bir sahifa yetadi. Asosiysi — taxminlaringizni bir joyda ko'rish va keyin ularni "
             "birma-bir tekshirish.",
             "9 ta katak", "uzun reja emas — bir sahifa",
             ('layers', "9 ta savol"), ('file-text', "Bir sahifa"), ('search', "Taxminlarni ko'rish")),
        step("Dastlabki kataklar: Muammo va Mijozlar segmenti. Eng muhim uchta muammoni va ularga duch "
             "keladigan aniq guruhni yozing. Masalan, Samarqanddagi novvoyxona uchun mijozlar — atrofdagi "
             "oilalar, kafelar va to'yxonalar.",
             "Muammo va mijozlar", "aniq guruh — «hamma» emas",
             ('flame', "Muammo"), ('users', "Mijozlar segmenti"), ('store', "Novvoyxona misoli")),
        step("Keyingi kataklar: Qiymat taklifi, Yechim va Raqobat ustunligi. Yechim — muammoni hal qiladigan "
             "eng muhim uchta imkoniyat. Raqobat ustunligi — boshqalar oson nusxa ko'chira olmaydigan narsa: "
             "masalan, sodiq mijozlar yoki o'zingizga xos retsept.",
             "Yechim va ustunlik", "nusxa ko'chirib bo'lmaydigan narsa",
             ('gift', "Qiymat taklifi"), ('puzzle', "Yechim"), ('crown', "Raqobat ustunligi")),
        step("Kanallar katagi: mijozlarga qanday yetib borasiz? Telegram kanal, Instagram, tanishlar "
             "tavsiyasi, mahalladagi e'lon yoki borib yuzma-yuz gaplashish. Boshida bitta-ikkita kanal "
             "tanlang va ularni yaxshi ishlating.",
             "Kanallar", "1-2 kanal — lekin yaxshi",
             ('smartphone', "Telegram, Instagram"), ('handshake', "Tavsiyalar"), ('store', "Yuzma-yuz savdo")),
        step("Daromad va Xarajatlar kataklari. Kim, nima uchun va qancha to'laydi? Pul nimaga ketadi? "
             "Novvoyxona misolida daromad — non va pishiriqlar sotuvi, xarajatlar esa un, gaz, ijara va "
             "ishchilar maoshi.",
             "Daromad va xarajat", "pul kirishi va chiqishi",
             ('coins', "Daromad"), ('wallet', "Xarajatlar"), ('package', "Un, gaz, ijara")),
        step("Asosiy ko'rsatkichlar katagi: biznes yaxshi ketayotganini qaysi raqam ko'rsatadi? Novvoyxona "
             "uchun — kunlik sotilgan non soni va qaytib kelgan mijozlar. Ilova uchun — haftalik faol "
             "foydalanuvchilar. Bir-ikkita raqam tanlang va har hafta kuzating.",
             "Asosiy ko'rsatkichlar", "har hafta kuzating",
             ('chart-column', "Kunlik sotuv"), ('repeat', "Qaytgan mijozlar"), ('trending-up', "O'sish")),
        step("Xulosa: Lean Canvas — taxminlaringiz xaritasi. Uni qalam bilan to'ldiring, eng xavfli taxminni "
             "belgilang va mijozlar bilan suhbatda tekshiring. Bugun o'z loyihangiz uchun to'qqizta katakni "
             "to'ldiring va eng shubhali katakni qizil bilan belgilang.",
             "Bugungi vazifa", "eng shubhali katakni belgilang",
             ('pen-tool', "9 katakni to'ldiring"), ('target', "Xavfli taxmin"), ('search', "Suhbatda tekshiring")),
    ],
    'quiz': [
        question("Lean Canvas nima?",
                 ["100 sahifalik biznes-reja", "Buxgalteriya dasturi", "Reklama turi",
                  "Biznes modelni bir sahifada ko'rsatadigan 9 katakli jadval"], 3,
                 "U taxminlarni bir sahifada jamlab, ularni tekshirishni osonlashtiradi."),
        question("«Raqobat ustunligi» katagiga nima yoziladi?",
                 ["Boshqalar oson nusxa ko'chira olmaydigan narsa", "Eng arzon narx", "Ofis manzili",
                  "Logotip rangi"], 0,
                 "Narxni yoki dizaynni nusxalash oson, sodiq mijozlar va noyob tajribani esa yo'q."),
        question("Novvoyxona uchun qaysi biri «Xarajatlar» katagiga tegishli?",
                 ["Non sotuvidan tushum", "To'yxonalar — mijozlar", "Un, gaz va ishchilar maoshi",
                  "Telegram kanal"], 2,
                 "Xarajatlar — biznesni yuritish uchun ketadigan pul."),
        question("Lean Canvas to'ldirilgandan keyin nima qilish kerak?",
                 ["Uni javonga qo'yib unutish", "Eng xavfli taxminni topib, mijozlar bilan tekshirish",
                  "Darhol katta kredit olish", "Faqat dizaynini chiroyli qilish"], 1,
                 "Canvas — tekshirilishi kerak bo'lgan taxminlar ro'yxati."),
    ],
}

# --------------------------------------------------------------------------
# 2-bo'lim: Mahsulot va bozor
# --------------------------------------------------------------------------

MVP = {
    'title': "MVP: eng kichik mahsulot",
    'icon': 'package',
    'summary': "Bir yil qurishdan oldin eng xavfli taxminni eng arzon tajriba bilan tekshirish.",
    'steps': [
        step("Ba'zi yosh tadbirkorlar bir yil davomida mukammal ilova yasaydi, keyin bilib qolishadi: unga "
             "hech kim muhtoj emas ekan. Bu vaqtni tejashning yo'li bor — MVP. Bugun eng kichik qadam bilan "
             "eng katta savolga javob topishni o'rganamiz.",
             "Bir yil — behuda?", "avval tekshir, keyin qur",
             ('clock', "Bir yil mehnat"), ('x', "Kerak emas ekan")),
        step("MVP — minimal ishlaydigan mahsulot. Bu yarim tayyor ilova emas, balki eng xavfli taxminingizni "
             "tekshiradigan eng kichik narsa. Savol oddiy: odamlar bunga haqiqatan muhtojmi va pul to'lashga "
             "tayyormi?",
             "MVP nima?", "eng kichik tajriba",
             ('package', "Eng kichik mahsulot"), ('target', "Xavfli taxmin"), ('circle-help', "Muhtojmi?")),
        step("Avval eng xavfli taxminni toping: u noto'g'ri bo'lsa, butun loyiha qulaydi. Palov yetkazish "
             "xizmati uchun bu — «ofis xodimlari tushlikka palovni oldindan buyurtma qiladi». Texnologiya "
             "emas, aynan shu taxmin birinchi tekshiriladi.",
             "Eng xavfli taxmin", "noto'g'ri bo'lsa — hammasi qulaydi",
             ('flame', "Xavfli taxmin"), ('truck', "Palov yetkazish"), ('search', "Birinchi tekshiring")),
        step("Birinchi MVP turi — landing sahifa. Bitta sahifada qiymat taklifi, narx va «Buyurtma berish» "
             "tugmasi. Kim bosib, kontaktini qoldiradi — shuni o'lchaysiz. Mahsulot hali yo'q, lekin qiziqish "
             "bor-yo'qligini bilib olasiz.",
             "1. Landing sahifa", "tugmani kim bosadi?",
             ('globe', "Bitta sahifa"), ('mail', "Kontakt qoldiradi"), ('chart-column', "Qiziqishni o'lchang")),
        step("Ikkinchi tur — Telegram bot. Telegram bizda juda keng tarqalgan, shuning uchun oddiy bot orqali "
             "buyurtma qabul qilish tez va arzon. Masalan, repetitorlik markazi botda dars jadvali va yozilish "
             "tugmasini beradi — alohida ilova yasash shart emas.",
             "2. Telegram bot", "ilova yasash shart emas",
             ('smartphone', "Oddiy bot"), ('calendar', "Jadval va yozilish"), ('zap', "Tez va arzon")),
        step("Uchinchi tur — qo'lda xizmat. Avtomatlashtirishdan oldin hammasini o'zingiz qiling. Palov "
             "xizmati uchun: ertalab ofislarga yozasiz, buyurtmalarni daftarga yozasiz, tushlikda o'zingiz olib "
             "borasiz. Mijozlar ko'paysa, keyin dastur yozasiz.",
             "3. Qo'lda xizmat", "avval qo'lda, keyin dastur",
             ('hammer', "O'zingiz bajarasiz"), ('file-text', "Daftarda buyurtma"), ('truck', "O'zingiz yetkazasiz")),
        step("MVP bitta sikl ichida ishlaydi: Qur — O'lcha — O'rgan. Kichik narsa qurasiz, odamlar nima "
             "qilishini o'lchaysiz va xulosa chiqarasiz. Keyin yaxshilaysiz yoki yo'nalishni o'zgartirasiz. "
             "Sikl qanchalik tez aylansa, shunchalik tez o'rganasiz.",
             "Qur — O'lcha — O'rgan", "sikl qancha tez — shuncha yaxshi",
             ('hammer', "Qur"), ('chart-column', "O'lcha"), ('brain', "O'rgan"), ('repeat', "Takrorla")),
        step("Tajribadan oldin muvaffaqiyat mezonini yozib qo'ying. Masalan: «Bir hafta ichida 20 ta ofisga "
             "yozaman, kamida 5 tasi buyurtma bersa — davom etaman». Raqamni oldindan belgilamasangiz, har "
             "qanday natijani o'zingizga qulay talqin qilib yuborasiz.",
             "Mezonni oldindan yozing", "20 ta taklif → 5 ta buyurtma?",
             ('target', "Aniq raqam"), ('calendar', "Muddat"), ('scale', "Davom etish yoki to'xtash")),
        step("Xulosa: MVP — eng xavfli taxminni eng arzon yo'l bilan tekshirish. Landing sahifa, Telegram bot "
             "yoki qo'lda xizmat — birini tanlang. Bugun eng xavfli taxminingizni yozing, MVP turini tanlang va "
             "bir haftalik tajriba rejasini tuzing.",
             "Bugungi vazifa", "1 taxmin — 1 tajriba — 1 hafta",
             ('target', "Xavfli taxmin"), ('package', "MVP turi"), ('calendar', "Bir haftalik reja")),
    ],
    'quiz': [
        question("MVP ning asosiy maqsadi nima?",
                 ["Mukammal ilova yasash", "Eng xavfli taxminni eng arzon yo'l bilan tekshirish",
                  "Investorga chiroyli ko'rinish", "Raqobatchilarni qo'rqitish"], 1,
                 "MVP vaqt va pulni behuda sarflamasdan asosiy savolga javob beradi."),
        question("Qaysi biri MVP bo'la olmaydi?",
                 ["Buyurtma tugmasi bor landing sahifa", "Oddiy Telegram bot", "Buyurtmalarni qo'lda bajarish",
                  "Bir yil davomida barcha funksiyalari bilan yasalgan katta ilova"], 3,
                 "MVP — eng kichik tajriba, bir yillik katta ish emas."),
        question("Build-Measure-Learn siklining to'g'ri tartibi qaysi?",
                 ["Qur — O'lcha — O'rgan", "O'rgan — Sot — Unut", "O'lcha — Qur — Sot", "Reklama — Qur — Kut"], 0,
                 "Avval kichik narsa quriladi, natija o'lchanadi, keyin xulosa chiqariladi."),
        question("Nega muvaffaqiyat mezonini tajribadan oldin yozish kerak?",
                 ["Shunday qonun bor", "Investor shuni talab qiladi",
                  "Aks holda har qanday natijani o'zingizga qulay talqin qilib yuborasiz",
                  "Mezon reklama uchun kerak"], 2,
                 "Oldindan belgilangan raqam halol qaror qabul qilishga yordam beradi."),
    ],
}

RAQOBATCHILAR = {
    'title': "Raqobatchilar tahlili",
    'icon': 'swords',
    'summary': "To'g'ridan-to'g'ri, bilvosita raqobatchilar va odatiy yechimlarni o'rganib, o'z farqingizni topish.",
    'steps': [
        step("«Bizning raqobatchimiz yo'q» — yosh tadbirkorlardan tez-tez eshitiladigan, lekin deyarli har "
             "doim noto'g'ri gap. Muammo haqiqiy bo'lsa, odamlar uni allaqachon qandaydir yo'l bilan hal "
             "qilyapti. O'sha yo'l — sizning raqobatchingiz.",
             "«Raqobatchimiz yo'q»?", "raqobatchi har doim bor",
             ('swords', "Raqobat"), ('eye', "Atrofga qarang")),
        step("To'g'ridan-to'g'ri raqobatchilar — xuddi shu muammoni xuddi shunday usulda hal qiladiganlar. "
             "Masalan, siz Samarqandda repetitorlik markazi ochsangiz, shahardagi boshqa o'quv markazlari "
             "to'g'ridan-to'g'ri raqobatchingiz bo'ladi. Mijoz sizni aynan ular bilan solishtiradi.",
             "To'g'ridan-to'g'ri", "xuddi shu yechim",
             ('graduation-cap', "Boshqa o'quv markazlari"), ('target', "Bir xil mijoz")),
        step("Bilvosita raqobatchilar — muammoni boshqacha yo'l bilan hal qiladiganlar. O'quv markazi uchun "
             "bular: YouTube'dagi bepul darslar, onlayn kurslar, xususiy repetitor yoki maktabdagi qo'shimcha "
             "dars. Mijoz ular orasidan ham tanlaydi.",
             "Bilvosita", "boshqa yo'l — o'sha muammo",
             ('smartphone', "YouTube darslar"), ('globe', "Onlayn kurslar"), ('user', "Xususiy repetitor")),
        step("Eng kuchli raqobatchi ko'pincha — odatiy yechim. Masalan, «Excel va Telegram guruh» yoki "
             "«daftarga yozib qo'yish». Ko'p kichik biznes maxsus dastur o'rniga shunday ishlaydi. Yana bir "
             "raqobatchi — hech narsa qilmaslik: odam muammoga ko'nikib yashaydi.",
             "Odatiy yechimlar", "«Excel + Telegram» ham raqobatchi",
             ('file-text', "Excel jadval"), ('message-circle', "Telegram guruh"), ('pen-tool', "Daftar"),
             ('x', "Hech narsa qilmaslik")),
        step("Raqobatchilar haqida qayerdan bilasiz? Ularning saytlari, Instagram va Telegram kanallari, "
             "xaritadagi sharhlar. Eng yaxshisi — o'zingiz mijoz bo'lib ko'ring: qo'ng'iroq qiling, buyurtma "
             "bering, xizmatni sinab ko'ring va nima yoqmaganini yozing.",
             "Ma'lumot qayerda?", "o'zingiz mijoz bo'lib ko'ring",
             ('search', "Sayt va kanallar"), ('star', "Sharhlar"), ('phone', "Qo'ng'iroq qiling"),
             ('shopping-cart', "Sinab ko'ring")),
        step("Endi taqqoslash jadvalini tuzing. Qatorlarga raqobatchilarni, ustunlarga mijoz uchun muhim "
             "mezonlarni yozing: narx, qulaylik, tezlik, sifat, til. Har bir katakka oddiy baho qo'ying. Jadval "
             "kim qayerda kuchsiz ekanini darhol ko'rsatadi.",
             "Taqqoslash jadvali", "mezonlar — mijoz nigohidan",
             ('list-checks', "Raqobatchilar"), ('scale', "Mezonlar"), ('coins', "Narx"), ('clock', "Tezlik")),
        step("Jadvaldan bo'sh joyni qidiring: mijozga muhim, lekin hech kim yaxshi qilmayotgan narsa. Faraz "
             "qiling, siz ko'rgan turistik gid ilovalari faqat bitta tilda ishlaydi. Siz turistlar so'raydigan "
             "boshqa tillarni qo'shsangiz — bu sizning farqingiz bo'lishi mumkin.",
             "Farqingizni toping", "muhim, lekin hech kim qilmayapti",
             ('search', "Bo'sh joy"), ('globe', "Ko'p tilli gid"), ('star', "Sizning farqingiz")),
        step("Ikki xatodan saqlaning. Birinchisi — raqobatchini ko'r-ko'rona nusxalash. Ikkinchisi — faqat "
             "narxni tushirish: kichik startapda bu pulni tez tugatadi. Yaxshisi — tor guruhni tanlab, unga "
             "hammadan yaxshi xizmat ko'rsating.",
             "Ikki xato", "arzonlik — yagona ustunlik emas",
             ('x', "Ko'r-ko'rona nusxa"), ('x', "Faqat narx tushirish"), ('target', "Tor guruhga e'tibor")),
        step("Xulosa: raqobatchi har doim bor — to'g'ridan-to'g'ri, bilvosita yoki odatiy yechim shaklida. "
             "Ularni o'rganing, jadval tuzing va mijozga muhim bo'sh joyni toping. Bugun beshta raqobatchi yoki "
             "alternativani yozing va taqqoslash jadvalini to'ldiring.",
             "Bugungi vazifa", "5 raqobatchi + 1 jadval",
             ('swords', "5 ta raqobatchi"), ('list-checks', "Taqqoslash jadvali"), ('star', "Farqingiz")),
    ],
    'quiz': [
        question("Repetitorlik markazi uchun YouTube'dagi bepul darslar qanday raqobatchi?",
                 ["To'g'ridan-to'g'ri", "Bilvosita", "Raqobatchi emas", "Hamkor"], 1,
                 "Ular o'sha muammoni boshqacha yo'l bilan hal qiladi."),
        question("«Excel + Telegram guruh» nima uchun raqobatchi hisoblanadi?",
                 ["Mijoz muammoni hozir shu odatiy yo'l bilan hal qilyapti", "Ular katta kompaniya",
                  "Ular ko'p reklama qiladi", "Ular davlat tashkiloti"], 0,
                 "Mijoz sizni odatiy yechimi bilan solishtiradi va o'zgarish uchun sabab izlaydi."),
        question("Taqqoslash jadvalida ustunlarga nima yoziladi?",
                 ["Jamoa a'zolari ismlari", "Raqobatchilar manzillari",
                  "Mijoz uchun muhim mezonlar: narx, qulaylik, tezlik", "Sevimli ranglaringiz"], 2,
                 "Taqqoslash mijoz nigohidan qilinadi — unga nima muhim bo'lsa, shu."),
        question("Kichik startap uchun qaysi strategiya xavfli?",
                 ["Tor guruhga eng yaxshi xizmat ko'rsatish", "Raqobatchilar xizmatini sinab ko'rish",
                  "Mijozlar sharhlarini o'qish", "Faqat narxni tushirib raqobatlashish"], 3,
                 "Faqat narx bilan kurashish kichik startapning pulini tez tugatadi."),
    ],
}


def curriculum():
    """Barcha bo'limlar tartib bilan: [{title, description, icon, lessons: [...]}, ...]."""
    from .seed_content_sotuv import SALES_LESSONS

    return [
        {
            'title': "G'oya va mijoz",
            'description': "Muammoni topish, mijoz bilan to'g'ri suhbat, qiymat taklifi va biznes model.",
            'icon': 'lightbulb',
            'lessons': [MUAMMO_VA_GOYA, MIJOZ_BILAN_SUHBAT, QIYMAT_TAKLIFI, BIZNES_MODEL],
        },
        {
            'title': "Mahsulot va bozor",
            'description': "Eng kichik mahsulot bilan g'oyani sinash va raqobatchilardan farqni topish.",
            'icon': 'rocket',
            'lessons': [MVP, RAQOBATCHILAR],
        },
        {
            'title': "Sotuv va o'sish",
            'description': "Sotuv asoslari, birinchi mijozlar, unit-ekonomika va investorga pitch.",
            'icon': 'megaphone',
            'lessons': SALES_LESSONS,
        },
    ]
