import re

with open(r'c:\Users\Ereng\Desktop\maç\script.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

netflix_array = """
let netflixAccounts = [
"mateuszgw91@interia.pl:wilk91", "milosz@interia.pl:miloszmilosz", "threesonslandscaping@outlook.com:Wyatt210!", 
"jurek.chorzow@interia.pl:jurek77", "slawkom@poczta.onet.pl:zala73TATA!", "lysio123@interia.eu:naruto123", 
"myke@poczta.fm:mercedes", "ejpabst@hotmail.com:Ejp96300", "vada@roadrunner.com:Bitchboy67", 
"kun.daniel@analogpixel.hu:counterpartd2gg", "ewelina_rozkosz@interia.pl:xesyjanu", "gerbenharmsen@kpnmail.nl:Zgj180208!", 
"enjsimmons@comcast.net:Prince1999!", "davictus@interia.pl:giceteqi", "arkadiusz71@interia.pl:rzeczpospolita55", 
"jprado.lulu@hotmail.com:Manolo79", "ewelinaanulka@interia.pl:enkh6b", "asiagoldon@poczta.fm:291267Asia", 
"rkrealf@hotmail.com:Kristyrealf1!", "tomekkin@interia.pl:1350810", "deannamyers@windstream.net:Sunrise123!", 
"bsill@comcast.net:CaptainB0b1!", "garyj118@comcast.net:Dumbo@102349", "drewn101@comcast.net:2@Southpaw", 
"martine.renedo@sfr.fr:@Pitchis38780", "jurekjartur@interia.pl:aniolekk", "cpincek@hotmail.com:D0m1n1c5$", 
"geelion@rcn.com:Adivagirl8.", "ewelina.konin@interia.pl:ewela22", "manieczkoc@interia.eu:742411726d", 
"jodej@interia.pl:0com8ychan", "psitwa@poczta.fm:psitwa", "robertocbr900r@hotmail.com:Carmen2006.", 
"beta202@interia.pl:k92b01", "linzmo8691@comcast.net:Nw!097738", "piotr.bielski@interia.pl:raxupofa", 
"mariusz_godek@interia.eu:mario1234", "bemkj@comcast.net:$Kia9weh1", "darcy.shelton@hotmail.com:Maci1818", 
"l.kajewski@interia.eu:leszek62", "norbi96@interia.pl:norbert", "kris1972@hotmail.co.uk:Gratulerer4870!", 
"r_jucha@poczta.fm:zgzmth", "andziaa_8@interia.pl:thedopeshow1969", "rpudelko@poczta.fm:jsl2bs", 
"magda_biegalska@interia.pl:z4rs4h", "dawtyr@interia.pl:v0xab0", "apiedzia@interia.pl:lankxq", 
"espsaved@comcast.net:1@EsP1958", "robin_4ever@live.nl:Robbie11!", "ianlhall@hotmail.co.uk:1964Violent3?", 
"mhoulihan675-5@comcast.net:Naples#1045", "nero80@interia.pl:filip2104", "quedo@interia.pl:parasol123", 
"monianorba@interia.eu:julianna2", "giorgia.cazzaniga@alice.it:Filosophia723!", "cristiancadcam@hotmail.com:Nikolas240700@", 
"alanguedoc@hotmail.com:Myajax01", "builditbest@hotmail.ca:Csabika26", "inmyplace@interia.pl:jadwiga", 
"monikaniemcz@interia.pl:j8t27g", "anula.pl@interia.pl:habusiku", "drozdz91@interia.pl:wiwybecy1991", 
"anetalaufer@interia.pl:olisia27", "carseneau@comcast.net:Orange#33", "mon.mm@interia.pl:5azsp6", 
"kamilonkwolek@interia.eu:Kamilon14", "marzwoj@interia.pl:whyz45", "lindacocks@talktalk.net:Showgirl01?", 
"rsmason2@juno.com:surveyor", "gherzberg@hotmail.com:Abbylone3#", "metropulos@charter.net:Michelle1969", 
"gcelary@interia.pl:celi222", "jp_hussey@outlook.com:Hussbus5!", "krisnmodi@hotmail.com:Barrington1", 
"ronny962@alice.it:$Bobmarley015!", "agi_104@hotmail.com:TTpi00986@", "marta779@interia.pl:270586", 
"ppedzich@interia.pl:leorex", "sylwia_wysocka87@interia.pl:manzana1", "majkrystek@interia.pl:n0lmjg", 
"mareklew@poczta.fm:mareklew", "severson@interia.pl:vohajg", "adamchurchman@btinternet.com:Farmers0n", 
"siara.89@interia.eu:52v852", "cnslangm@bigpond.com:Fomac1b1!@", "r.bartoszewski@poczta.fm:19Widzew10", 
"renatasalik@interia.pl:DZYNDZEL", "jdamazer@interia.eu:wariot90", "lpoppe@interia.eu:dyj05i", 
"katarmstrong@charter.net:Thisisagoodday1", "jenheiney@hotmail.com:Jennifer1!", "rlwalt@iinet.net.au:Classic1965%", 
"karol9921@interia.pl:z09m7g", "mcbub@comcast.net:12!Looie79", "otero0911@telefonica.net:golfetes", 
"piotrekg706@interia.pl:policja11", "simpsonabq@comcast.net:13127#black", "stefitom@interia.pl:11632Stefi", 
"viviantet@hotmail.com:Marcos25", "schweig1@comcast.net:Auhjea!75", "lukosie@interia.pl:nicole", 
"pastamom79@optonline.net:rocky05", "fiinespolo@outlook.com:Epilife1", "piezer@hotmail.com:Brandon1101", 
"kamilzajac1999@interia.pl:kochamole", "elizahenri@hotmail.com:Alfonsina2012", "marzenazaba_89@interia.pl:gp2nkd", 
"bonzai2@charter.net:Orange522", "lilapink@interia.pl:in45m3", "kamilreal123@poczta.fm:hitman12345", 
"giuseppecacici1@alice.it:Aurora10!", "hendrik.wybrich@kpnplanet.nl:@Smoarge5Drol?", "mctw73@interia.pl:gosia222", 
"valeriebrown4@hotmail.com:Vjackson5329*", "olbon@interia.pl:boniek", "pmonic@interia.pl:kuzia123", 
"marekkruppa@interia.pl:2idscj", "pablo2006@interia.pl:123456789012", "jarek152d@interia.pl:jarek152d", 
"cmdonna@comcast.net:Lambeau#31", "dikster@comcast.net:Amador@60", "beata78net@interia.pl:e781qv", 
"madziarka77@interia.pl:01qr4t", "suzieq7@cebridge.net:furst1948", "yokonumasakura103@jcom.zaq.ne.jp:san049672", 
"kasia735@poczta.fm:teresa18", "jtierney2@wi.rr.com:Abigail628!", "vanessayeva@hotmail.com:Evarueda17", 
"adriank86@interia.pl:Nokiae52", "saratt@poczta.fm:ki5ekae", "manonselona@hotmail.fr:Pscppoi39", 
"stanczyk.tomasz@poczta.fm:9imxya", "k_bozenka@interia.pl:laseczka1", "amy.butler94@live.co.uk:Smile4ever!", 
"zielono.mi@interia.eu:lasagne16", "pkocenko@interia.pl:jklefg", "bamar@poczta.fm:ti70py", 
"naydia@interia.pl:6328065", "mac567@poczta.fm:abgp6r", "dorciadorciadorcia@interia.pl:kubatopitol", 
"msm2012@poczta.fm:847fecc3d9", "konsulmarkol@interia.pl:afwhqf", "wakacz@interia.pl:bearshare", 
"miquelvigo@telefonica.net:Marti875", "malgosiakuziora@poczta.fm:kwiatuszki", "bbvb@poczta.fm:Politop13", 
"rfwalton4@netzero.com:faye1954", "m.laniak@poczta.fm:wiktorek22", "kinga.demkiw@interia.pl:dur0de", 
"dominokrzych@interia.pl:dominik", "alicjasmirnow@interia.eu:smirnow0501", "rogas87@interia.pl:rogal87", 
"mbarros19@hotmail.com:Mb32927692@", "thegarrows@windstream.net:Junction27$", "agnieszkazelazny@interia.eu:mikolaj1", 
"tomaszgutkowski@interia.eu:tomaszgutkowski", "marcin@interia.pl:bleble", "krzysiaczek0@interia.pl:wronski29", 
"syrtran@twcny.rr.com:2r28t5ff", "grom154@interia.pl:ramian1", "lampki@interia.pl:Asdjkl", 
"piotrkl10@interia.pl:i709i7", "gambitus@poczta.fm:brakhasla2", "angie94@poczta.fm:mrs9in", 
"yolandadaniel5@comcast.net:15416Norwalk", "506699440@interia.pl:tomala", "crisvickdavi@hotmail.com:Babaloo1!", 
"juanjosemf@telefonica.net:Monte1992", "natywista@interia.pl:Lineage2", "jobriann@hotmail.com:Kolton0311!", 
"margareta75@interia.pl:adrian", "thail@interia.pl:Apokalipsa1983", "leticia_niq@hotmail.com:Le980482@", 
"christel.hankel@t-online.de:fatima10", "eviedemunter@telenet.be:abc123", "sys1993@interia.pl:07081993", 
"ewamo1@interia.eu:8mqxfq", "fotini_416@hotmail.com:Starsky16", "kondzio561@interia.pl:muzyczka1", 
"janusz733@interia.pl:123qwe456", "malgorzatasa@interia.pl:01qrcp", "piotrdefinski@interia.pl:y8ep3x", 
"maly_1720@poczta.fm:vilden", "grzegorznetflix@onet.pl:netflix_502", "w.wardyn@interia.pl:siebek", 
"sallyjd@zoominternet.net:Kylepetty1", "lubaska@poczta.fm:18111979", "bwierzbowski@interia.pl:m38xmv", 
"cn357786@stmbsk.com:64966916", "gaja01@interia.pl:7928gaja", "ruwny@poczta.fm:rkpevs", 
"fluke023@outlook.com:Mirage23", "darkaa1@interia.pl:daronek098", "maricruzalice1@hotmail.com:Renesmee1", 
"mati87@poczta.fm:Dominika87", "jmonclus@telefonica.net:natura", "brudeerat@outlook.co.th:Jennie01", 
"sckeir6@bigpond.com:Jaydelauren1&", "dbwilkowska@interia.pl:aragorn69", "diana333@interia.pl:2adidas20", 
"elizabeth_esga@hotmail.com:Jimena2020$$", "m_brassard@bell.net:418martinb", "mpazdyk@interia.pl:nidedila", 
"cesarsoraggi@hotmail.com:Cesar123789", "andrzejmichalski@interia.pl:tmzoda", "kinia222@interia.pl:we4gl1", 
"silveryarn71@hotmail.com:es85928592!", "ebradley001@comcast.net:204513@aA", "michal.majchrzak1987@interia.eu:michal1987", 
"lemradji.remi@outlook.fr:Yoyococo31", "Swiger@comcast.net:Thebigdog#00", "bierc@interia.eu:piotr2e", 
"hilser5150@hotmail.com:Cathie22!", "simonscz@interia.pl:natasza6511", "an_24@interia.pl:i701qv", 
"joemitchell1@optonline.net:426Hemicuda", "wojtek.bajor@interia.eu:2104623w", "piotrek_fisz@interia.pl:arcturus", 
"tysia3ek@interia.pl:tysia3ek123", "varden22@poczta.fm:kutasek", "wendy791014@hotmail.com:Dnpsel79", 
"rok02@interia.eu:pysiak11", "susan2477@hotmail.com:Vanessa1122!", "at1992@interia.pl:m17a1w", 
"p.sibilski@interia.eu:pibgdq", "andziocha@interia.eu:74tifw", "szarowski@interia.pl:kasanowa6", 
"march@poczta.fm:bluszcz76", "haneczka631@interia.pl:luvk1a", "golomb21@interia.pl:Ptasznik21", 
"irenacywka@interia.pl:d2zk56", "marcos_rsilva80@hotmail.com:Marcos1980*", "wujek@interia.eu:khabk9", 
"asiagolebiowska@interia.eu:koqebovy1", "mateusz.s69@interia.pl:assaru123456789", "anne.lang@netplus.ch:Nicolas7", 
"agniesia1831@poczta.fm:stefanek11", "koverts@bigpond.net.au:Carrington1960$", "soniai@interia.pl:patrycja", 
"sarah.williamson@hotmail.co.uk:Imogen123!!", "yunhohajejungnomono@hotmail.co.jp:Himehime5", "roxonn@interia.pl:1qwerty1qwerty", 
"heather.young@talktalk.net:Purple15**", "james.bryan22@hotmail.com:Jamesbryan123", "kriss_chmiel@interia.pl:mj0xib", 
"jmknight@tds.net:Sherry#1"
];
"""

if "let netflixAccounts" not in js_content:
    js_content = netflix_array + js_content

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
        if (typeof ccsCards !== 'undefined' && ccsCards.length > 0) {
            const randomIndex = Math.floor(Math.random() * ccsCards.length);
            productDetails = ccsCards[randomIndex];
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
    } else if (itemName === "RTX Disney Plus 1 Adet") {
        if (typeof disneyPlusAccounts !== 'undefined' && disneyPlusAccounts.length > 0) {
            const randomIndex = Math.floor(Math.random() * disneyPlusAccounts.length);
            productDetails = disneyPlusAccounts[randomIndex];
            disneyPlusAccounts.splice(randomIndex, 1);
        } else {
            alert('❌ Maalesef bu ürün stoklarda tükenmiştir!');
            return;
        }
    } else if (itemName === "1 Adet RTX Netflix") {
        if (typeof netflixAccounts !== 'undefined' && netflixAccounts.length > 0) {
            const randomIndex = Math.floor(Math.random() * netflixAccounts.length);
            productDetails = netflixAccounts[randomIndex];
            netflixAccounts.splice(randomIndex, 1);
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
        if (itemName === '1 Adet CCS Card' || itemName === 'RTX Hotmail 1 Adet' || itemName === 'RTX Disney Plus 1 Adet' || itemName === '1 Adet RTX Netflix') {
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
