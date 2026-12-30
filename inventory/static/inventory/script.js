const inventoryForm = document.getElementById("inventoryForm");
const itemNameInput = document.getElementById("itemName");
const quantityInput = document.getElementById("quantity");
const message = document.getElementById("message");
const submitBtn = document.getElementById("submitBtn");


inventoryForm.addEventListener("submit", async function (event) {
    event.preventDefault();
    message.textContent = "";
    message.className = "";
    const itemName = itemNameInput.value.trim();
    const quantityValue = quantityInput.value;
    
    if (itemName === "") {
        showMessage("Item name cannot be empty.", "error");
        itemNameInput.focus();
        return;
    }

    if (!/^\d+$/.test(quantityValue)) {
        showMessage(
            "Quantity must be a positive whole number.",
            "error"
        );
        quantityInput.focus();
        return;
    }

    const quantity = Number(quantityValue);

    if (!Number.isSafeInteger(quantity) || quantity <= 0) {
        showMessage(
            "Quantity must be a positive whole number.",
            "error"
        );
        quantityInput.focus();
        return;
    }

    const csrfToken = document.querySelector(
        '[name=csrfmiddlewaretoken]'
    ).value;

    submitBtn.disabled = true;
    submitBtn.textContent = "Saving...";

    try {

        const response = await fetch("/api/items/", {

            method: "POST",

            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": csrfToken
            },

            body: JSON.stringify({
                name: itemName,
                quantity: quantity
            })

        });

        const result = await response.json();

        if (!response.ok) {
            showMessage(result.message, "error");
            return;
        }

        showMessage(result.message, "success");

        console.log("Saved Item:", result.item);

        inventoryForm.reset();

    } catch (error) {

        showMessage(
            "Something went wrong. Please try again.",
            "error"
        );

        console.error(error);

    } finally {

        submitBtn.disabled = false;

        submitBtn.innerHTML = `
            <span class="material-symbols-outlined button-icon">
                add
            </span>
            Add Inventory Item
        `;

    }

});

function showMessage(text, type) {

    message.textContent = text;
    message.className = type;

}