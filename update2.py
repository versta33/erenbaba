import re

try:
    with open('c:/Users/Ereng/Desktop/maç/index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    menu_item_html = """
                <div class="menu-item" onclick="showShopPage(); toggleMenu();">🛒 Mağaza (Shop)</div>
                <div class="menu-item" onclick="showOrdersPage(); toggleMenu();">📦 Siparişlerim</div>
    """
    html = html.replace('<div class="menu-item" onclick="showShopPage(); toggleMenu();">🛒 Mağaza (Shop)</div>', menu_item_html.strip())

    orders_page_html = """
            <!-- Siparişlerim Sayfası -->
            <div id="ordersPage" style="display: none;">
                <div class="bet-history-header">
                    <h2>📦 Siparişlerim</h2>
                    <button onclick="showMainPage()" class="back-button">🏠 Ana Sayfa</button>
                </div>
                <div class="shop-container" style="padding: 20px;">
                    <div id="ordersList" style="display: grid; gap: 15px;">
                        <!-- Siparişler buraya yüklenecek -->
                    </div>
                </div>
            </div>
    """

    if 'id="ordersPage"' not in html:
        html = html.replace('<!-- Yeni Ana Sayfa İçeriği -->', orders_page_html + '\n        <!-- Yeni Ana Sayfa İçeriği -->')

    with open('c:/Users/Ereng/Desktop/maç/index.html', 'w', encoding='utf-8') as f:
        f.write(html)
except Exception as e:
    print(e)


# Update script.js
with open('c:/Users/Ereng/Desktop/maç/script.js', 'r', encoding='utf-8') as f:
    js = f.read()

ccs_array = """
let ccsCards = [
"5538902276156368|03|2029|275","5538902447704203|07|2030|566","5538902433642482|11|2026|339","5538902671437520|11|2029|363",
"5538902276253223|02|2029|375","5538902807010258|02|2026|334","5538902573882708|01|2029|800","5538902603568434|04|2030|405",
"5538902337871708|03|2027|924","5538902043014833|06|2026|605","5538902508662670|12|2029|132","5538902021455511|07|2029|116",
"5538902350006760|11|2029|256","5538902158887734|06|2030|408","5538902301332414|08|2029|257","5538902100030888|06|2028|344",
"5538902118270237|10|2026|276","5538902602620012|11|2027|943","5538902173684645|10|2029|610","5538902038033137|05|2027|801",
"5538902785338655|09|2028|487","5538902065386838|04|2026|890","5538902755318182|03|2026|424","5538902332675567|05|2026|589",
"5538902386171117|11|2029|566","5538902683334384|08|2027|277","5538902228207111|07|2029|337","5538902352588443|09|2026|951",
"5538902511175827|10|2030|804","5538902313836766|11|2027|577","5538902421874345|05|2030|506","5538902287085325|07|2029|208",
"5538902624545312|02|2029|626","5538902038712771|10|2028|201","5538902172141266|05|2029|686","5538902664247381|05|2028|237",
"5538902805677264|10|2030|970","5538902020362361|04|2028|568","5538902836075116|12|2028|193","5538902351833717|07|2029|518",
"5538902861888045|02|2026|495","5538902213348276|06|2030|911","5538902722313175|11|2029|979","5538902276540447|09|2027|295",
"5538902802574084|05|2028|833","5538902488856151|12|2028|944","5538902732658072|02|2027|776","5538902426040785|07|2027|399",
"5538902060053003|06|2026|462","5538902663457643|08|2029|128","5538902056777763|08|2026|315","5538902241247326|09|2029|245",
"5538902766005638|09|2026|464","5538902484468712|03|2030|572","5538902620761681|08|2027|720","5538902801145001|03|2027|178",
"5538902551237156|11|2028|788","5538902626024720|05|2028|414","5538902858486381|07|2029|548","5538902431671566|12|2026|945",
"5538902160400625|01|2030|223","5538902146678286|09|2026|165","5538902070135337|01|2026|162","5538902370210780|06|2029|708",
"5538902174266681|02|2029|418","5538902515864814|10|2027|671","5538902871220684|10|2026|830","5538902565572606|11|2026|916",
"5538902263471218|12|2026|185","5538902840588583|09|2028|491","5538902577044081|01|2029|242","5538902486776351|01|2027|593",
"5538902640434152|05|2027|479","5538902110607105|03|2030|566","5538902525477318|03|2030|706","5538902340050563|11|2026|857",
"5538902684612333|10|2026|629","5538902645363570|04|2029|454","5538902426044217|05|2029|976","5538902404467463|05|2029|132",
"5538902105543570|10|2027|450","5538902377566473|06|2030|442","5538902875140268|05|2027|402","5538902856136301|09|2028|404",
"5538902265017134|09|2027|298","5538902446287028|03|2027|557","5538902733460817|06|2027|683","5538902004060262|07|2029|967"
];
"""

# Insert array
if "let ccsCards" not in js:
    js = ccs_array + '\n' + js

# Replace `buyItem` content to handle ccsCards logic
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
        if (itemName === '1 Adet CCS Card') {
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

js = re.sub(r'function buyItem\(itemName, price\) \{[\s\S]*?(?=\n\}\n(?:function |\Z))', new_buy_item_fn.strip()[:-1], js)

orders_page_js = """
function showOrdersPage() {
    document.getElementById('mainContent').style.display = 'none';
    document.getElementById('aviatorPage').style.display = 'none';
    if (document.getElementById('shopPage')) document.getElementById('shopPage').style.display = 'none';
    document.getElementById('betHistoryPage').style.display = 'none';
    document.getElementById('spinWheelPage').style.display = 'none';
    if (document.getElementById('roulettePage')) document.getElementById('roulettePage').style.display = 'none';
    if (document.getElementById('slotPage')) document.getElementById('slotPage').style.display = 'none';
    if (document.getElementById('highLowPage')) document.getElementById('highLowPage').style.display = 'none';
    if (document.getElementById('chestPage')) document.getElementById('chestPage').style.display = 'none';
    document.getElementById('minesPage').style.display = 'none';
    document.getElementById('blackjackPage').style.display = 'none';
    document.getElementById('matchPage').style.display = 'none';
    if (document.getElementById('dicePage')) document.getElementById('dicePage').style.display = 'none';
    if (document.getElementById('coinFlipPage')) document.getElementById('coinFlipPage').style.display = 'none';

    if (document.getElementById('ordersPage')) document.getElementById('ordersPage').style.display = 'block';

    const menu = document.getElementById('sideMenu');
    const overlay = document.getElementById('menuOverlay');
    if (menu) menu.classList.remove('active');
    if (overlay) overlay.classList.remove('active');

    loadOrders();
}

function loadOrders() {
    const ordersList = document.getElementById('ordersList');
    ordersList.innerHTML = '';
    
    if (!currentUser) return;

    let betHistory = JSON.parse(localStorage.getItem('betHistory_' + currentUser.name)) || [];
    let orders = betHistory.filter(b => b.type === 'shop_purchase');

    if (orders.length === 0) {
        ordersList.innerHTML = '<p style="color: #888; text-align: center;">Henüz geçmiş bir siparişiniz bulunmuyor.</p>';
        return;
    }

    orders.reverse().forEach(order => {
        let cardStr = `
            <div style="background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 8px; padding: 15px; margin-bottom: 10px;">
                <h3 style="color: #10b981; margin-bottom: 10px;">🛒 ${order.item}</h3>
                <p style="margin-bottom: 5px;"><strong>Fiyat:</strong> ${order.price} TL</p>
                <p style="margin-bottom: 15px;"><strong>Tarih:</strong> ${order.date}</p>
                <div style="background: rgba(0, 0, 0, 0.3); padding: 10px; border-radius: 5px; font-family: monospace; color: #FFD700; user-select: all;">
                    ${order.productDetails || 'Teslimat için destek talebi açınız.'}
                </div>
            </div>
        `;
        ordersList.innerHTML += cardStr;
    });
}
"""

if 'showOrdersPage' not in js:
    js += '\n' + orders_page_js

# update other page hide logic
js = re.sub(
    r"(document\.getElementById\('shopPage'\)\.style\.display = 'none';)",
    r"\1\n    if (document.getElementById('ordersPage')) document.getElementById('ordersPage').style.display = 'none';",
    js
)

with open('c:/Users/Ereng/Desktop/maç/script.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("Updated script.js and index.html")
