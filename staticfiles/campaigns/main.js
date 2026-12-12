function togglePayment(id) {
    const section = document.getElementById(`payment-section-${id}`);
    if (section.style.display === "none") {
        section.style.display = "block";
    } else {
        section.style.display = "none";
    }
}

function proceedToPay() {
    // Show fake success UI
    document.getElementById('invoice').style.display = 'block';
    document.getElementById('txn-id').innerText = 'TXN' + Math.floor(Math.random() * 1000000);
    document.getElementById('txn-date').innerText = new Date().toLocaleString();

    // Submit the form after short delay
    setTimeout(() => {
        document.querySelector('.payment-form').submit();
    }, 1500);  // 1.5 second delay to show invoice
}
