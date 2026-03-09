
// ======= YENİ OYUNLAR =======

// 1. SOHW PAGE FONKSIYONLARI
function hideAllGames() {
    ['mainContent', 'matchPage', 'betHistoryPage', 'aviatorPage', 'spinWheelPage', 'minesPage', 'blackjackPage', 'dicePage', 'coinFlipPage', 'invitePage', 'rtxSoftwarePage', 'supportPage', 'roulettePage', 'slotPage', 'plinkoPage', 'highLowPage', 'chestPage'].forEach(id => {
        const el = document.getElementById(id);
        if (el) el.style.display = 'none';
    });
}

function showRoulettePage() {
    hideAllGames();
    document.getElementById('roulettePage').style.display = 'block';

    const menu = document.getElementById('sideMenu');
    const overlay = document.getElementById('menuOverlay');
    if (menu) menu.classList.remove('active');
    if (overlay) overlay.classList.remove('active');
}

function showSlotPage() {
    hideAllGames();
    document.getElementById('slotPage').style.display = 'block';

    const menu = document.getElementById('sideMenu');
    const overlay = document.getElementById('menuOverlay');
    if (menu) menu.classList.remove('active');
    if (overlay) overlay.classList.remove('active');
}

function showPlinkoPage() {
    hideAllGames();
    document.getElementById('plinkoPage').style.display = 'block';

    const menu = document.getElementById('sideMenu');
    const overlay = document.getElementById('menuOverlay');
    if (menu) menu.classList.remove('active');
    if (overlay) overlay.classList.remove('active');
}

function showHighLowPage() {
    hideAllGames();
    document.getElementById('highLowPage').style.display = 'block';

    const menu = document.getElementById('sideMenu');
    const overlay = document.getElementById('menuOverlay');
    if (menu) menu.classList.remove('active');
    if (overlay) overlay.classList.remove('active');
}

function showChestPage() {
    hideAllGames();
    document.getElementById('chestPage').style.display = 'block';

    const menu = document.getElementById('sideMenu');
    const overlay = document.getElementById('menuOverlay');
    if (menu) menu.classList.remove('active');
    if (overlay) overlay.classList.remove('active');
}

// Global Bakiye Güncelleme ve Firebase Kayıt Helper
function updateBalance(amount, isWin, winAmount = 0, gameName = "") {
    let currentBalance = currentUser.balance || 0;
    if (!isWin) {
        currentUser.balance = parseInt(currentBalance) - parseInt(amount);
    } else {
        currentUser.balance = parseInt(currentBalance) + parseInt(winAmount);
    }

    localStorage.setItem('currentUser', JSON.stringify(currentUser));

    let users = JSON.parse(localStorage.getItem('users')) || [];
    const userIndex = users.findIndex(u => u.name === currentUser.name);
    if (userIndex !== -1) {
        users[userIndex].balance = currentUser.balance;
        localStorage.setItem('users', JSON.stringify(users));
    }

    if (firebaseInitialized && currentUser.id) {
        db.collection('users').doc(currentUser.id).update({
            balance: currentUser.balance
        });

        // Bahis geçmişi
        let historyData = {
            team: gameName,
            amount: amount,
            potentialWin: winAmount,
            date: new Date().toLocaleString('tr-TR')
        };
        db.collection('bets').add({
            userId: currentUser.id,
            userName: currentUser.name,
            ...historyData,
            timestamp: new Date()
        });
    }

    // Local History
    let historyData = {
        team: gameName,
        amount: amount,
        potentialWin: winAmount,
        date: new Date().toLocaleString('tr-TR')
    };
    let betHistory = JSON.parse(localStorage.getItem('betHistory_' + currentUser.name)) || [];
    betHistory.push(historyData);
    localStorage.setItem('betHistory_' + currentUser.name, JSON.stringify(betHistory));

    const balanceEl = document.getElementById('userBalance');
    if (balanceEl) balanceEl.textContent = currentUser.balance;
}

// 2. OYUN MANTIKLARI

// ROULETTE
let isSpinningRoulette = false;
function startRoulette(color) {
    if (isSpinningRoulette) return;
    const betInput = document.getElementById('rouletteBetAmount');
    const betAmount = parseInt(betInput.value);

    if (!betAmount || betAmount <= 0) return alert('Geçerli bir bahis giriniz.');
    if (betAmount > currentUser.balance) return alert('Yetersiz bakiye!');

    isSpinningRoulette = true;
    updateBalance(betAmount, false, 0, "Rulet Bahsi");

    const resBox = document.getElementById('rouletteResultBox');
    let spins = 0;
    resBox.textContent = "Dönüyor...";
    resBox.style.color = "#fff";

    let spinInt = setInterval(() => {
        let r = Math.random();
        resBox.textContent = r < 0.48 ? "🔴 Kırmızı" : (r < 0.96 ? "⚫ Siyah" : "🟢 Yeşil");
        spins++;
        if (spins > 20) {
            clearInterval(spinInt);
            let finalRand = Math.random();
            let resultColor = finalRand < 0.48 ? 'red' : (finalRand < 0.96 ? 'black' : 'green');

            if (resultColor === 'red') { resBox.textContent = "🔴 KIRMIZI GELDİ!"; resBox.style.color = "#ef4444"; }
            else if (resultColor === 'black') { resBox.textContent = "⚫ SİYAH GELDİ!"; resBox.style.color = "#ccc"; }
            else { resBox.textContent = "🟢 YEŞİL GELDİ!"; resBox.style.color = "#10b981"; }

            setTimeout(() => {
                if (color === resultColor) {
                    let win = resultColor === 'green' ? betAmount * 14 : betAmount * 2;
                    alert('Tebrikler Kazandınız: ' + win);
                    updateBalance(betAmount, true, win, "Rulet Kazancı");
                } else {
                    alert('Kaybettiniz.');
                }
                isSpinningRoulette = false;
            }, 500);
        }
    }, 100);
}

// SLOT MAKİNESİ
let isSpinningSlot = false;
function startSlotMachine() {
    if (isSpinningSlot) return;
    const betInput = document.getElementById('slotBetAmount');
    const betAmount = parseInt(betInput.value);

    if (!betAmount || betAmount <= 0) return alert('Geçerli bir bahis giriniz.');
    if (betAmount > currentUser.balance) return alert('Yetersiz bakiye!');

    isSpinningSlot = true;
    updateBalance(betAmount, false, 0, "Slot Bahsi");

    const symbols = ['🍒', '🍋', '🔔', '💎', '7️⃣'];
    const idList = ['reel1', 'reel2', 'reel3'];
    let spins = 0;

    let spinInt = setInterval(() => {
        idList.forEach(id => {
            document.getElementById(id).textContent = symbols[Math.floor(Math.random() * symbols.length)];
        });
        spins++;
        if (spins > 20) {
            clearInterval(spinInt);
            let final1 = symbols[Math.floor(Math.random() * symbols.length)];
            let final2 = symbols[Math.floor(Math.random() * symbols.length)];

            // Give 30% chance to force a win
            let forceWin = Math.random() < 0.3;
            let final3;
            if (forceWin) {
                final2 = final1;
                final3 = final1;
            } else {
                final3 = symbols[Math.floor(Math.random() * symbols.length)];
            }

            document.getElementById('reel1').textContent = final1;
            document.getElementById('reel2').textContent = final2;
            document.getElementById('reel3').textContent = final3;

            setTimeout(() => {
                if (final1 === final2 && final2 === final3) {
                    let mp = 5;
                    if (final1 === '7️⃣') mp = 20;
                    if (final1 === '💎') mp = 10;
                    let win = betAmount * mp;
                    alert('BÜYÜK İKRAMİYE! Kazandınız: ' + win);
                    updateBalance(betAmount, true, win, "Slot Kazancı");
                } else {
                    document.getElementById('slotMessage').textContent = 'Kaybettiniz!';
                }
                isSpinningSlot = false;
            }, 500);
        }
    }, 100);
}

// PLINKO
let isPlinkoDropping = false;
function startPlinko() {
    if (isPlinkoDropping) return;
    const betInput = document.getElementById('plinkoBetAmount');
    const betAmount = parseInt(betInput.value);

    if (!betAmount || betAmount <= 0) return alert('Geçerli bir bahis giriniz.');
    if (betAmount > currentUser.balance) return alert('Yetersiz bakiye!');

    isPlinkoDropping = true;
    updateBalance(betAmount, false, 0, "Plinko Bahsi");

    const ball = document.getElementById('plinkoBall');
    ball.style.display = 'block';
    ball.style.top = '0px';
    ball.style.left = '50%';

    let currentTop = 0;
    let currentLeft = 50;

    let dropInt = setInterval(() => {
        currentTop += 15; // fall speed
        // random left/right bump
        if (Math.random() > 0.5) currentLeft += Math.random() * 5;
        else currentLeft -= Math.random() * 5;

        // keep within bounds
        if (currentLeft < 5) currentLeft = 5;
        if (currentLeft > 95) currentLeft = 95;

        ball.style.top = currentTop + 'px';
        ball.style.left = currentLeft + '%';

        if (currentTop >= 280) {
            clearInterval(dropInt);
            ball.style.display = 'none';
            // Determine multiplier based on drop position
            let mp = 0.5;
            if (currentLeft < 15 || currentLeft > 85) mp = 10;
            else if (currentLeft < 33 || currentLeft > 66) mp = 2;

            setTimeout(() => {
                let win = betAmount * mp;
                if (mp >= 2) {
                    document.getElementById('plinkoMessage').textContent = 'Kazandın! ' + mp + 'x (' + win + ')';
                    updateBalance(betAmount, true, win, "Plinko Kazancı");
                } else {
                    document.getElementById('plinkoMessage').textContent = 'Maalesef: ' + mp + 'x (' + win + ')';
                    updateBalance(betAmount, true, win, "Plinko Kayıp Dönüşü");
                }
                isPlinkoDropping = false;
            }, 300);
        }
    }, 50);
}

// HIGH LOW
let hlDeck = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]; // 11=J, 12=Q, 13=K, 14=A
let currentCardValue = 0;
let hlBetAmountGlobal = 0;

function getCardFace(val) {
    if (val <= 10) return val;
    if (val === 11) return 'J';
    if (val === 12) return 'Q';
    if (val === 13) return 'K';
    return 'A';
}

function startHighLow() {
    const betInput = document.getElementById('hlBetAmount');
    hlBetAmountGlobal = parseInt(betInput.value);

    if (!hlBetAmountGlobal || hlBetAmountGlobal <= 0) return alert('Geçerli bir bahis giriniz.');
    if (hlBetAmountGlobal > currentUser.balance) return alert('Yetersiz bakiye!');

    updateBalance(hlBetAmountGlobal, false, 0, "Alt Üst Bahsi");
    currentCardValue = hlDeck[Math.floor(Math.random() * hlDeck.length)];

    document.getElementById('hlCurrentCard').textContent = getCardFace(currentCardValue);
    document.getElementById('hlMessage').textContent = "Tahmin et: Daha büyük mü, daha küçük mü?";

    document.getElementById('hlStartBtn').style.display = 'none';
    document.getElementById('hlControls').style.display = 'flex';
}

function guessHighLow(guess) {
    let nextCardValue = hlDeck[Math.floor(Math.random() * hlDeck.length)];
    document.getElementById('hlCurrentCard').textContent = getCardFace(nextCardValue);

    let win = false;
    if (guess === 'high' && nextCardValue > currentCardValue) win = true;
    if (guess === 'low' && nextCardValue < currentCardValue) win = true;
    if (nextCardValue === currentCardValue) win = true; // Tie is a win for simplicity

    if (win) {
        let winAmount = Math.floor(hlBetAmountGlobal * 1.95);
        document.getElementById('hlMessage').textContent = "Tebrikler Bildiniz! +" + winAmount;
        updateBalance(0, true, winAmount, "Alt Üst Kazancı");
    } else {
        document.getElementById('hlMessage').textContent = "Bilemediniz! Kaybettiniz.";
    }

    document.getElementById('hlStartBtn').style.display = 'inline-block';
    document.getElementById('hlControls').style.display = 'none';
}

// CHEST GAME
let isChestPlaying = false;
let chestBetGlobal = 0;

function startChestGame() {
    if (isChestPlaying) return;
    const betInput = document.getElementById('chestBetAmount');
    chestBetGlobal = parseInt(betInput.value);

    if (!chestBetGlobal || chestBetGlobal <= 0) return alert('Geçerli bir bahis giriniz.');
    if (chestBetGlobal > currentUser.balance) return alert('Yetersiz bakiye!');

    isChestPlaying = true;
    updateBalance(chestBetGlobal, false, 0, "Kutu Açmaca Bahsi");

    document.getElementById('chestStartBtn').style.display = 'none';
    document.getElementById('chestGrid').style.display = 'flex';
    document.getElementById('chestMessage').textContent = "Bir kutu seçin!";

    // Reset chests
    let chests = document.querySelectorAll('.chest');
    chests.forEach(c => {
        c.textContent = '📦';
        c.style.pointerEvents = 'auto';
    });
}

function openChest(index) {
    if (!isChestPlaying) return;

    let multipliers = [0, 0.5, 3];
    // Shuffle multipliers
    for (let i = multipliers.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [multipliers[i], multipliers[j]] = [multipliers[j], multipliers[i]];
    }

    let chosenMp = multipliers[index];
    let winAmount = Math.floor(chestBetGlobal * chosenMp);

    // Show all
    let chests = document.querySelectorAll('.chest');
    chests.forEach((c, i) => {
        c.style.pointerEvents = 'none'; // disable clicks
        c.textContent = multipliers[i] + 'x';
    });

    if (chosenMp > 1) {
        updateBalance(0, true, winAmount, "Kutu Kazancı");
        document.getElementById('chestMessage').textContent = `Tebrikler! ${chosenMp}x buldunuz! (+${winAmount})`;
    } else if (chosenMp > 0) {
        updateBalance(0, true, winAmount, "Kutu Tesellisi");
        document.getElementById('chestMessage').textContent = `Teselli ödülü: ${chosenMp}x buldunuz.`;
    } else {
        document.getElementById('chestMessage').textContent = `Maalesef boş kutu!`;
    }

    setTimeout(() => {
        isChestPlaying = false;
        document.getElementById('chestStartBtn').style.display = 'inline-block';
        document.getElementById('chestGrid').style.display = 'none';
    }, 3000);
}
