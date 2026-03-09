import pathlib, re

js_file = pathlib.Path(r"c:\Users\Ereng\Desktop\maç\script.js")
content = js_file.read_text(encoding="utf-8")

if "showShopPage" not in content:
    append_str = """
function showShopPage() {
    document.getElementById('mainContent').style.display = 'none';
    document.getElementById('aviatorPage').style.display = 'none';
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

    if(document.getElementById('shopPage')) document.getElementById('shopPage').style.display = 'block';

    const menu = document.getElementById('sideMenu');
    const overlay = document.getElementById('menuOverlay');
    if (menu) menu.classList.remove('active');
    if (overlay) overlay.classList.remove('active');
}

function buyItem(itemName, price) {
    if (!currentUser) {
        alert('Lütfen önce giriş yapın!');
        return;
    }
    
    if (currentUser.balance < price) {
        alert('❌ Yetersiz bakiye! Bu ürünü almak için ' + price + ' TL gerekiyor.');
        return;
    }
    
    if (confirm(itemName + ' ürününü ' + price + ' TL karşılığında almak istiyor musunuz?')) {
        currentUser.balance -= price;
        
        let users = JSON.parse(localStorage.getItem('users')) || [];
        const userIndex = users.findIndex(u => u.name === currentUser.name);
        if (userIndex !== -1) {
            users[userIndex].balance = currentUser.balance;
            localStorage.setItem('users', JSON.stringify(users));
        }
        localStorage.setItem('currentUser', JSON.stringify(currentUser));
        
        if (typeof firebaseInitialized !== 'undefined' && firebaseInitialized && currentUser.id) {
            if(typeof db !== 'undefined') {
                db.collection('users').doc(currentUser.id).update({
                    balance: currentUser.balance
                }).catch(error => console.error('Firebase bakiye güncelleme hatası:', error));
            }
        }
        
        if(document.getElementById('userBalance')) document.getElementById('userBalance').textContent = currentUser.balance;
        
        alert('✅ Satın alma başarılı! ' + itemName + ' satın aldınız. Kodu/Ürünü almak için destek talebi oluşturabilirsiniz.');
        
        const transactionData = {
            item: itemName,
            price: price,
            date: new Date().toLocaleString('tr-TR'),
            type: 'shop_purchase'
        };
        let betHistory = JSON.parse(localStorage.getItem('betHistory_' + currentUser.name)) || [];
        betHistory.push(transactionData);
        localStorage.setItem('betHistory_' + currentUser.name, JSON.stringify(betHistory));
        
        if (typeof firebaseInitialized !== 'undefined' && firebaseInitialized && currentUser.id) {
            if(typeof db !== 'undefined') {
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
    content += append_str

content = re.sub(
    r"(document\.getElementById\('matchPage'\)\.style\.display = 'none';)",
    r"\1\n    if (document.getElementById('shopPage')) document.getElementById('shopPage').style.display = 'none';",
    content
)

content = re.sub(
    r"(document\.getElementById\('aviatorPage'\)\.style\.display = 'none';)",
    r"\1\n    if (document.getElementById('shopPage')) document.getElementById('shopPage').style.display = 'none';",
    content
)

js_file.write_text(content, encoding="utf-8")
print("Successfully updated script.js")
