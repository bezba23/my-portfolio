console.log("Привет, мир!");

let userName = prompt("Как вас зовут?");
if (userName && userName.trim() !== "") {
    alert("Привет, " + userName.trim() + "!");
}

const myButton = document.getElementById("myBtn");
myButton.addEventListener("click", function () {
    alert("Кнопка нажата!");
});

let count = 0;
const counterButton = document.getElementById("counterBtn");
const counterValue = document.getElementById("counterValue");

counterButton.addEventListener("click", function () {
    count += 1;
    console.log(count);
    counterValue.textContent = "Количество кликов: " + count;
});
