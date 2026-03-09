import re

with open(r'c:\Users\Ereng\Desktop\maç\script.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

hotmail_array = """
let hotmails = [
"bilinton@hotmail.fr:Ribery070@@@@", "karen_moreirasousa@hotmail.com:LucasAna0507@..", "jimmymg01@hotmail.com:Simecsac2026*", 
"oliver-handschuh@hotmail.de:PeddyuOli2605..", "atis46@hotmail.com:mariateresa3.", "tao_h2o@hotmail.com:Taotao4596$$", 
"chevropatos@hotmail.com:Anisio.12", "lic.cabrera_basurto@hotmail.com:5534Banc?", "apnb2@hotmail.com:anapaz81", 
"andrean018@hotmail.com:Elodie01!", "cafsky@hotmail.com:Qaz4133001", "alex.herdy@hotmail.com:7431272Al@@@", 
"cocohung1@hotmail.com:Mic130406!!!", "r.automata@hotmail.com:Mateo2023.", "tato_schmidt2005@hotmail.com:Tato1982", 
"gese61@outlook.de:Brs141988", "chanchai_boonsuchat@hotmail.com:27092517Ch", "m_taguchi1970@hotmail.co.jp:SoGo110401", 
"a.k_group@hotmail.com:Aa14021402", "angels2805@hotmail.com:Lluna2805", "thiennhanvt@hotmail.com:Kayko19618536@", 
"ultr_a_li@hotmail.com:Z1jzyt7jk1.", "norahs1419j@hotmail.com:Norsa1419", "clau_kath18@hotmail.com:Claudia17", 
"ericvachau@outlook.com:Carine123.", "chinato54@outlook.com:chinato19541", "isa1_tva@hotmail.com:Isadora123*", 
"ahmad.sales.m@hotmail.com:Test1285$", "joseponsal@hotmail.com:Enamorada1", "alessandra-feijo@hotmail.com:F1l2o3r4@", 
"moontea-f@outlook.jp:catmoon28", "bbthom@hotmail.fr:Catherine0508", "jamesedwards377@hotmail.com:Sept1654", 
"mikewthul@hotmail.com:Millermike11", "raikyla@hotmail.com:2397aniraK", "debbies54@hotmail.com:Daycare54!!!", 
"masternissen@hotmail.com:thomas89", "monik_bat@hotmail.com:Monik444", "marianalloret@hotmail.com:roco2027", 
"dlima.34@hotmail.com:2687150David!", "fernanda-mtorres@live.com:kiel1808", "idisbonilla26@hotmail.com:Flakita2610", 
"alfa33q@hotmail.com:Stingray68", "ernestina_diazz@hotmail.com:Ertitina123", "sondurak_can@hotmail.com:Afyon003", 
"suan-1397@hotmail.com:Andreazul13.", "s_a_kimura@hotmail.com:takumi1218", "amandinha140501@hotmail.com:Amanda98708580@@@", 
"maitebayarri@hotmail.com:Maite123", "tati_bu1@hotmail.com:Fabio2010", "lonelldaniels@msn.com:Bluesuede2", 
"aleoba23@hotmail.com:@sergio23", "gracienegla@hotmail.com:G3p7t5o3**", "tamer_taslitepe@hotmail.com:Tamer062634", 
"robson_lionwhite@hotmail.com:250182le", "halit_yasin@hotmail.com:Galatasaray95", "junior_alves.reis@hotmail.com:202383Jr***", 
"panit_gun@hotmail.com:Gun.14092535", "mariane_muniz@hotmail.com:Prasemprefm1!", "oma829@outlook.com:!gunner50!", 
"elainecoliveira200477@hotmail.com:nane100294", "martamdd2009@hotmail.com:mdd241324", "eltrucogang@hotmail.com:Dylandejesus2019*", 
"pumafonta@hotmail.com:51335683MM@", "lenou87@hotmail.com:Tresor0610", "kpavanelli@hotmail.com:Akira186**", 
"edgar.m.carrillo@hotmail.com:1Juanmauricio.", "condor852@hotmail.com:142536as", "cesarofi_1@hotmail.com:3C5E7S8A8r@", 
"iqumane@hotmail.com:Umhamza12", "alison_mu_12@hotmail.com:A180513p@", "adrcordeiro2@hotmail.com:Adr221083", 
"concupiscencias@hotmail.com:Revolucion-1", "chenling_zhang@hotmail.com:Zxy199569!", "yusufkaynar03@hotmail.com:Aa102030..", 
"brendapalmer218@hotmail.com:Taurean6", "joannvk@outlook.com:Russellval12", "wlng76@hotmail.com:Waled@123", 
"daloo3at_ahmed@hotmail.com:Ahmedand3!?", "jnels517@hotmail.com:Terelle1**", "dennis_ladislau@hotmail.com:dennis7003542", 
"moracacau@hotmail.com:@Misael05", "martinlegui178@hotmail.com:Osito_54", "jesuli_1986@hotmail.com:77813838p", 
"wszzg1104@hotmail.com:Xsj19880407", "the.new.fany@hotmail.com:Chikinalita1980$$", "masternissen@hotmail.com:thomas89", 
"jimmythekilleur59211@hotmail.fr:Zikojim59211", "clesiojr@hotmail.com:wav5wil7", "swd7185@hotmail.com:a14725836(", 
"robinson_ken@hotmail.com:Chomper5!!", "raikyla@hotmail.com:2397aniraK", "vilarroig@hotmail.com:albertovila23", 
"muhammed_001990@hotmail.com:Zapata4545.", "jnahivt@hotmail.com:nj27461997", "danielita_b_91@hotmail.com:Daniela.9435", 
"hiroyuki_nkmr@hotmail.com:Hryknkmr8", "p_akpemado@hotmail.com:Denzel68?", "martinlegui178@hotmail.com:Osito_54", 
"koo-kik23@hotmail.com:Mayu123456", "charliefrogg@hotmail.com:Charliepolo101$", "gipamartinez@hotmail.com:Familia2008", 
"halit_cil@hotmail.com:halit1234", "ronaldo.meca@hotmail.com:Ma151298$", "freddy_alf90@hotmail.com:Pollito90.", 
"izacacau@hotmail.com:Izza3010!!", "fabi_f100@hotmail.com:40137739Fabi", "aecioluz@hotmail.com:Ciucapro1989", 
"adamz2004@hotmail.co.uk:Potlondon1206@", "farmaciaplatano@hotmail.com:Chinelonovo12*", "barmantoma@hotmail.com:Hghpeptvc@1", 
"ilacanna@hotmail.com:1175pepa", "damiaomedeiros2009@hotmail.com:antonieta123", "landwehr18@hotmail.com:Charles!", 
"yuu_ri51ho_gonn@hotmail.com:Takasi70307030", "lastoll1@hotmail.com:Kassandra2221*", "rolango12@hotmail.com:Valeria2012*", 
"concupiscencias@hotmail.com:Revolucion-1", "anneggy@hotmail.com:Teddybear12!", "ellenbastos18@hotmail.com:Aeab1206@@@", 
"lidy-456@hotmail.com:Lidy2810*", "greenme221@outlook.com:Ramsss96", "loera_99@hotmail.com:Logr831024.", 
"michely_rosa263@hotmail.com:madagascar1234", "susan_lulu@hotmail.com:Yaolu79810629!!", "rai_rhythmist@hotmail.com:Arceuss12", 
"kimyoobin1001@outlook.com:Yoobin1001$$", "ulisescieri02@hotmail.com:Loscieri538900", "lfreyberger@hotmail.com:Frey@1016", 
"gowthamchakkarawarthi@outlook.com:1925Priya$", "ledaalves02@hotmail.com:Cri4ti2n7", "lehemian@hotmail.com:Fredy1509**", 
"apnb2@hotmail.com:anapaz81", "jon_afriend@hotmail.com:Ralphy@boy1", "vibe5319wcenter@msn.com:0Oiuytrew!", 
"dwdwroch@hotmail.com:Amor081222$$", "javierr20082008@hotmail.com:jerr19651", "jordiguzman@hotmail.com:Unani110para", 
"viviskaue_2009@hotmail.com:Kaue201930*", "jmdris@hotmail.com:Porgys808", "felipe_ss_pba@hotmail.com:felipeSS123.", 
"e_yossy@hotmail.co.jp:ydzmt611ydzmt", "cesar.augustolopes@hotmail.com:Cesa0202*****", "limmoisdaniel@hotmail.fr:Kourou973@", 
"yatin1013@hotmail.com:Gtr2002572000", "fabiennedufabeau@outlook.fr:anohjesusenock1", "fabitau@hotmail.com:250713Jg", 
"data_suresh@hotmail.com:Wud143143@", "lenou87@hotmail.com:Tresor0610", "dpaquin7@hotmail.com:Huey0204$", 
"p.et69@hotmail.com:Eloforte19891989?", "anissa34500@hotmail.com:Beziers34500@", "patakykriszt@hotmail.com:13Pakiki13", 
"bugjammer@hotmail.com:Splity69", "sefer.yilmaz@hotmail.com:Sy37725725..", "kkitabi@hotmail.com:mola@5253", 
"ar-e-osa@hotmail.com:Emigrante86@$", "jussaramtavares@hotmail.com:Vitaju06", "suppersready@live.it:Andrea123!", 
"jeff2753@hotmail.com:Whizman@2753", "ariel_britney_726@hotmail.com:Sh07260826!", "robson_lionwhite@hotmail.com:250182le", 
"evaemarcos@hotmail.com:Theodoro18!", "dacosta97@hotmail.com:Acosfer2907?", "maitebayarri@hotmail.com:Maite123", 
"emilsonneto.neto@hotmail.com:n3t1nh02", "vanesasalami@hotmail.com:LEOsalfer123.", "ekkams00@hotmail.com:azsxdcfv5", 
"jirmar_pina@hotmail.com:Jp27711978**", "oliver-handschuh@hotmail.de:PeddyuOli2605..", "newrom@hotmail.fr:Nele02021996!", 
"natadekokous@hotmail.com:Mayu1emii1", "hernandez-pascal@hotmail.com:Marseille013013", "barriefrench@hotmail.com:Nivek0107", 
"milm34@hotmail.com:*JORGE1996*", "vlady0677@hotmail.com:Cristina06", "danielaceballos79@hotmail.com:Daniela79", 
"dewi1@hotmail.co.uk:Rigger1981.", "siscocastell@hotmail.com:Tavascan25124.", "cherylearnest@hotmail.com:Jcljmnn77$$", 
"gejiahua@hotmail.com:Gjh900131", "adriansmith266@outlook.com:Dockside266", "payne1951@hotmail.com:Crockett1951?", 
"marisa163@hotmail.com:Lupina55", "wszzg1104@hotmail.com:Xsj19880407", "marilakf@hotmail.com:Mary1057", 
"sanjuandellefia@hotmail.com:1207Julio@", "cesarofi_1@hotmail.com:3C5E7S8A8r@", "tania-dali@hotmail.com:Dayandali15", 
"sigi_amaya@hotmail.com:machine1213.", "skeiteris3@hotmail.com:Tomukas123", "moontea-f@outlook.jp:catmoon28", 
"limmoisdaniel@hotmail.fr:Kourou973@", "cactus_6969@hotmail.com:Mnvaco1809", "lucy_gg88@hotmail.com:Lariz1435", 
"jchavez51@hotmail.com:Calamares", "sondurak_can@hotmail.com:Afyon003", "marifelopezgaston@hotmail.com:MARIFEe3108913", 
"lfreyberger@hotmail.com:Frey@1016", "alanmbarnard@live.com:Sabriah7", "swd7185@hotmail.com:a14725836(", 
"edgar.m.carrillo@hotmail.com:1Juanmauricio.", "celia201153@hotmail.com:brasil17", "tstcristianorodrigues@live.com:Junho@2010@", 
"karinralf@msn.com:Joulina12345678", "ar-e-osa@hotmail.com:Emigrante86@$", "mayconbancaabc314@hotmail.com:99786975314Lm*", 
"ledaalves02@hotmail.com:Cri4ti2n7", "chamin.alvarado@hotmail.com:Menores123", "natadekokous@hotmail.com:Mayu1emii1", 
"cafsky@hotmail.com:Qaz4133001", "ekkams00@hotmail.com:azsxdcfv5", "crisberga@hotmail.com:Kika@2012", 
"eathensmith@hotmail.com:Laura331147!", "eric_ivan3@hotmail.com:Gfko4125t..", "kouyamichiko@hotmail.com:Sz53wcrg", 
"iqumane@hotmail.com:Umhamza12", "sefer.yilmaz@hotmail.com:Sy37725725..", "yonosoytonto@hotmail.com:Atodogas@12", 
"cath1995@hotmail.fr:Nicolas17100..", "rodrigo.hfc@hotmail.com:Ro165865**", "yosei_yuki@hotmail.com:Joker2929@", 
"ariel_britney_726@hotmail.com:Sh07260826!", "rolango12@hotmail.com:Valeria2012*", "rocionajera@hotmail.com:Chipi0221", 
"superkdd@hotmail.com:Danielsen200!", "susyhampton@hotmail.com:polly1933!", "adriansmith266@outlook.com:Dockside266", 
"maikiss78@hotmail.com:ALEXISALEXIS26", "adrcordeiro2@hotmail.com:Adr221083", "adamz2004@hotmail.co.uk:Potlondon1206@", 
"donalynevans@hotmail.com:Wheelergirl2", "epi_burguete@hotmail.com:Sabino18*", "geniuss_2056@hotmail.com:1708Miki", 
"robertotenorio@msn.com:Lingua!1956", "jairou14@hotmail.com:Amapola33", "banuakay-@hotmail.com:Banu8989!", 
"dacosta97@hotmail.com:Acosfer2907?", "nelitake@hotmail.com:Ne@270109", "charomedina1234@hotmail.com:Pilas2012", 
"fguimaraes07@hotmail.com:Aps740487", "dave.c.evans@hotmail.co.uk:Linzi8346", "waldemirzelita@hotmail.com:B8w6b8w6...", 
"gejiahua@hotmail.com:Gjh900131", "lana_f.v@hotmail.com:Payaso(L)12", "yatin1013@hotmail.com:Gtr2002572000", 
"lui1250@hotmail.fr:Carlayves28", "cristiano-luis@hotmail.com:Lh124578520@@"
];
"""

if "let hotmails" not in js_content:
    js_content = hotmail_array + js_content

new_buy_item_fn = """
function buyItem(itemName, price) {
    if (!currentUser) {
        alert('Lütfen önce giriş yapın!');
        return;
    }
    
    if (currentUser.balance < price) {
        alert('❌ Yetersiz bakiye! Bu ürünü almak için ' + price + ' TL gerekiyor.');
        return;
    }
    
    let productDetails = "Teslimat için destek talebi açınız.";
    if (itemName === "1 Adet CCS Card") {
        if (ccsCards && ccsCards.length > 0) {
            // Pick a random card or pop
            const randomIndex = Math.floor(Math.random() * ccsCards.length);
            productDetails = ccsCards[randomIndex];
            // Remove it from the list
            ccsCards.splice(randomIndex, 1);
        } else {
            alert('❌ Maalesef bu ürün stoklarda tükenmiştir!');
            return;
        }
    } else if (itemName === "RTX Hotmail 1 Adet") {
        if (typeof hotmails !== 'undefined' && hotmails.length > 0) {
            const randomIndex = Math.floor(Math.random() * hotmails.length);
            productDetails = hotmails[randomIndex];
            hotmails.splice(randomIndex, 1);
        } else {
            alert('❌ Maalesef bu ürün stoklarda tükenmiştir!');
            return;
        }
    }
    
    if (confirm(itemName + ' ürününü ' + price + ' TL karşılığında almak istiyor musunuz?')) {
        currentUser.balance -= price;
        
        // Update LocalStorage
        let users = JSON.parse(localStorage.getItem('users')) || [];
        const userIndex = users.findIndex(u => u.name === currentUser.name);
        if (userIndex !== -1) {
            users[userIndex].balance = currentUser.balance;
            localStorage.setItem('users', JSON.stringify(users));
        }
        localStorage.setItem('currentUser', JSON.stringify(currentUser));
        
        // Update Firebase if available
        if (typeof firebaseInitialized !== 'undefined' && firebaseInitialized && currentUser.id) {
            if (typeof db !== 'undefined') {
                db.collection('users').doc(currentUser.id).update({
                    balance: currentUser.balance
                }).catch(error => console.error('Firebase bakiye güncelleme hatası:', error));
            }
        }
        
        // Update UI
        if(document.getElementById('userBalance')) document.getElementById('userBalance').textContent = currentUser.balance;
        
        // Success Message
        let msg = '✅ Satın alma başarılı!\\n\\nÜrün: ' + itemName;
        if (itemName === '1 Adet CCS Card' || itemName === 'RTX Hotmail 1 Adet') {
            msg += '\\n\\nBİLGİLER:\\n' + productDetails + '\\n\\nKopyalamak için Siparişlerim sekmesini kullanabilirsiniz!';
            alert(msg);
        } else {
            alert(msg + '\\nKodu/Ürünü almak için destek talebi oluşturabilirsiniz.');
        }

        const transactionData = {
            item: itemName,
            price: price,
            date: new Date().toLocaleString('tr-TR'),
            type: 'shop_purchase',
            productDetails: productDetails
        };
        
        // Save to order history
        let betHistory = JSON.parse(localStorage.getItem('betHistory_' + currentUser.name)) || [];
        betHistory.push(transactionData);
        localStorage.setItem('betHistory_' + currentUser.name, JSON.stringify(betHistory));
        
        if (typeof firebaseInitialized !== 'undefined' && firebaseInitialized && currentUser.id) {
            if (typeof db !== 'undefined') {
                db.collection('bets').add({
                    userId: currentUser.id,
                    userName: currentUser.name,
                    ...transactionData,
                    timestamp: new Date()
                });
            }
        }
    }
}
"""

js_content = re.sub(r'function buyItem\(itemName, price\) \{[\s\S]*?(?=\n\}\n(?:function |\Z))', new_buy_item_fn.strip()[:-1], js_content)

with open(r'c:\Users\Ereng\Desktop\maç\script.js', 'w', encoding='utf-8') as f:
    f.write(js_content)
