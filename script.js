const myButton = document.getElementById("myBtn");
if (myButton) {
    myButton.addEventListener("click", function () {
        const userName = prompt("Как вас зовут?");
        if (userName && userName.trim() !== "") {
            alert("Привет, " + userName.trim() + "!");
        }
    });
}

let count = 0;
const counterButton = document.getElementById("counterBtn");
const counterValue = document.getElementById("counterValue");

if (counterButton && counterValue) {
    counterButton.addEventListener("click", function () {
        count += 1;
        console.log(count);
        counterValue.textContent = "Количество кликов: " + count;
    });
}
