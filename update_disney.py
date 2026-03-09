import re

with open(r'c:\Users\Ereng\Desktop\maç\script.js', 'r', encoding='utf-8') as f:
    js_content = f.read()

disney_array = """
let disneyPlusAccounts = [
"jerrinjms@gmail.com:pressFtopayrespect$", "losreynoso@gmail.com:Vict0ria", "losreynoso@gmail.com:TUT3W1T3RP0n", 
"jerrinjms@gmail.com:7938", "jerrinjms@gmail.com:kiran@3397", "thays.sc.98@gmail.com:Anabia@16", 
"thayscunha98@icloud.com:Anabia@16", "13.skm.4@ezweb.ne.jp:1719291o", "ningenkadomatu@docomo.ne.jp:0172ningen", 
"13skm4@gmail.com:1719291o", "diiegocoutolima@gmail.com:mad:Nologa26", "supansa.rojb@gmail.com:Supansa39", 
"saratourviaggi@gmail.com:Cristiano24", "saratourviaggi@gmail.com:Cristiano24@", "n.nitthakarn.n@gmail.com:paLita2562", 
"pereiraporlavida@yahoo.com:4577449Aa", "pereiraporlavida@yahoo.com:Elregato100", "jfm52771@gmail.com:My4Teenagers!", 
"james_masters@aol.com:My4Teenagers!", "denissimo56@gmail.com:Disney2023", "valenlopezubaque@gmail.com:Valen3464.", 
"ventas@bambubazar.com.ar:sarmiento2290", "ventas@bambubazar.com.ar:Sarmiento2290", "lopesgil.lucas@gmail.com:Luc@s5541", 
"lopesgil.lucas@gmail.com:Lucas5541", "winefashioneurope@gmail.com:None", "winefashioneurope@gmail.com:mammaziapapa", 
"macutozeva12@hotmail.com:maximozeus20", "abcconstruction@hotmail.com:ramazanlea76", "construction@hotmail.com:Haticeberateslem76620", 
"seusucesso.brandorizzo@gmail.com:d3F7R@HKQ2E;pdN", "tui17_@hotmail.com:Siedo171003$.", "cote.corinne@gmail.com:petitPapaNoel1980", 
"bettyguerreropena@gmail.com:mad:Peru_2143", "5@gmail.com:cc3833paola@", "seriesplus535@gmail.com:qwertsdfx12@", 
"enyce1910@gmail.com:edsongomez1910", "eduardo.grashof@hotmail.com:Vilumvre23", "tamarasolange19@gmail.com:Solange**", 
"nadinefeve72@gmail.com:Matheo23inaya01..", "fred_pied@hotmail.fr:Matheo2303Inaya", "fred_pied@hotmail.fr:Matheo2303", 
"giorgiorigamonti89@gmail.com:Lazzamonti2024$!", "deliphine.coupelon@gmail.com:Ro16bi12@18051996", "fabcastjuv@outlook.com:Juveral099", 
"fabjuvcast@gmail.com:CastJuv099#", "aston1001207@gmail.com:goodday5269", "a0956667869@yahoo.com.tw:abd610412590929", 
"ejjylove88@naver.com:qawsedrf1029@^^!!!", "joli2138@gmail.com:hong2239513!", "dldkwls7@naver.com:dkdK!985860", 
"sean@brookfordlodge.com:Epsilon1", "d94973876@juanpa.mx:Vip202205", "d.dobsas@gmail.com:Sanyi-1122", 
"kylefrancis899@gmail.com:Francis17", "ar.store.shop004@gmail.com:shop2022", "arshop.009@outlook.com:shop2024", 
"analiarome@gmail.com:SantosRomero14", "simonabranchinelli21@gmail.com:pabloBranchinelli08", "cfcasmach95@gmail.com:Cuarentena2020", 
"fcasmach95@gmail.com:Encasa2021", "bosse.saf@gmail.com:Hagmarksgatan7a"
];
"""

if "let disneyPlusAccounts" not in js_content:
    js_content = disney_array + js_content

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
        if (itemName === '1 Adet CCS Card' || itemName === 'RTX Hotmail 1 Adet' || itemName === 'RTX Disney Plus 1 Adet') {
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
