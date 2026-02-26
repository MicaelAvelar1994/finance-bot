// ===============================
// WEBSOCKET FINTECH REALTIME
// ===============================

const userId = window.USER_ID;

// auto ws / wss
const protocol = window.location.protocol === "https:" ? "wss" : "ws";

const socket = new WebSocket(
    `${protocol}://${window.location.host}/ws/${userId}`
);

socket.onopen = () => {
    console.log("🟢 Realtime conectado");
};

socket.onmessage = async (event) => {

    const data = JSON.parse(event.data);

    if (data.type === "update") {

        console.log("🔄 Atualizando dashboard...");

        await atualizarSaldo();
        await atualizarExtrato();

        mostrarToast("💜 Nova transação registrada");
    }
};

socket.onclose = () => {
    console.log("🔴 Websocket desconectado");
};

// ===============================
// ATUALIZA SALDO
// ===============================
async function atualizarSaldo() {

    const res = await fetch(`/api/saldo?user_id=${userId}`);
    const data = await res.json();

    const saldoEl = document.getElementById("saldo");
    if (!saldoEl) return;

    animarNumero(saldoEl, data.saldo);
}

// ===============================
// ATUALIZA EXTRATO
// ===============================
async function atualizarExtrato() {

    const res = await fetch(`/api/extrato?user_id=${userId}`);
    const lista = await res.json();

    const container = document.getElementById("extrato");
    if (!container) return;

    container.innerHTML = "";

    lista.forEach(item => {
        container.innerHTML += `
            <div class="item">
                <b>${item.descricao}</b>
                <span>R$ ${item.valor.toFixed(2)}</span>
            </div>
        `;
    });
}

// ===============================
// ANIMAÇÃO FINTECH
// ===============================
function animarNumero(elemento, novoValor) {

    let atual = parseFloat(
        elemento.innerText.replace("R$", "").replace(",", ".")
    ) || 0;

    let incremento = (novoValor - atual) / 20;
    let i = 0;

    const anim = setInterval(() => {
        atual += incremento;
        elemento.innerText = "R$ " + atual.toFixed(2);
        i++;

        if (i >= 20) {
            elemento.innerText = "R$ " + novoValor.toFixed(2);
            clearInterval(anim);
        }
    }, 20);
}

// ===============================
// TOAST FINTECH
// ===============================
function mostrarToast(msg) {

    const toast = document.createElement("div");
    toast.className = "toast";
    toast.innerText = msg;

    document.body.appendChild(toast);

    setTimeout(() => toast.remove(), 3000);
}