with open('c:/Users/Ereng/Desktop/maç/script.js', 'a', encoding='utf-8') as f:
    f.write("""

function showOrdersPage() {
    document.getElementById('mainContent').style.display = 'none';
    if(document.getElementById('aviatorPage')) document.getElementById('aviatorPage').style.display = 'none';
    if (document.getElementById('shopPage')) document.getElementById('shopPage').style.display = 'none';
    if (document.getElementById('ordersPage')) document.getElementById('ordersPage').style.display = 'none';
    if(document.getElementById('betHistoryPage')) document.getElementById('betHistoryPage').style.display = 'none';
    if(document.getElementById('spinWheelPage')) document.getElementById('spinWheelPage').style.display = 'none';
    if (document.getElementById('roulettePage')) document.getElementById('roulettePage').style.display = 'none';
    if (document.getElementById('slotPage')) document.getElementById('slotPage').style.display = 'none';
    if (document.getElementById('highLowPage')) document.getElementById('highLowPage').style.display = 'none';
    if (document.getElementById('chestPage')) document.getElementById('chestPage').style.display = 'none';
    if(document.getElementById('minesPage')) document.getElementById('minesPage').style.display = 'none';
    if(document.getElementById('blackjackPage')) document.getElementById('blackjackPage').style.display = 'none';
    if(document.getElementById('matchPage')) document.getElementById('matchPage').style.display = 'none';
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
    if(!ordersList) return;
    ordersList.innerHTML = '';
    
    if (!currentUser) return;

    let betHistory = JSON.parse(localStorage.getItem('betHistory_' + currentUser.name)) || [];
    let orders = betHistory.filter(b => b.type === 'shop_purchase');

    if (orders.length === 0) {
        ordersList.innerHTML = '<p style="color: #888; text-align: center;">Henüz geçmiş bir siparişiniz bulunmuyor.</p>';
        return;
    }

    orders.reverse().forEach(order => {
        let det = order.productDetails || 'Teslimat için destek talebi açınız.';
        let cardStr = `
            <div style="background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 8px; padding: 15px; margin-bottom: 10px;">
                <h3 style="color: #10b981; margin-bottom: 10px;">🛒 ${order.item}</h3>
                <p style="margin-bottom: 5px;"><strong>Fiyat:</strong> ${order.price} TL</p>
                <p style="margin-bottom: 15px;"><strong>Tarih:</strong> ${order.date}</p>
                <div style="background: rgba(0, 0, 0, 0.3); padding: 10px; border-radius: 5px; font-family: monospace; color: #FFD700; user-select: all;">
                    ${det}
                </div>
            </div>
        `;
        ordersList.innerHTML += cardStr;
    });
}
""")
