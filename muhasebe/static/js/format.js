document.addEventListener("DOMContentLoaded", function () {
    const input = document.querySelector("#id_tutar");

    if (!input) return;

    input.addEventListener("input", function (e) {
        let value = this.value.replace(/\D/g, "");

        if (value === "") {
            this.value = "";
            return;
        }

        // Görsel format
        this.value = new Intl.NumberFormat("tr-TR").format(value);
    });

    // 🔥 FORM SUBMIT OLURKEN TEMİZLE
    input.closest("form").addEventListener("submit", function () {
        input.value = input.value.replace(/\./g, "");
    });
});