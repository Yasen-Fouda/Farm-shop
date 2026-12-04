let cartCount = 0;
let oxygenSaved = 0;

function buy() {
    cartCount++;
    oxygenSaved += 5;

    document.getElementById("cart").innerText = "🛒 " + cartCount;

    let percentage = (oxygenSaved / 100) * 100;
    document.getElementById("progress").style.width = percentage + "%";

    alert(
        "Thanks for choosing our flowers 🌸\n" +
        "You helped produce 5g of Oxygen 🌿\n" +
        "Total Oxygen Saved: " + oxygenSaved + "g"
    );
}

function toggleMode() {
    document.body.classList.toggle("dark");
}
