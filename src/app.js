const expressionInput = document.getElementById("expression");
const output = document.getElementById("result");
const clearButton = document.getElementById("clear-button");

function setOutputText(text) {
  output.textContent = text;
}

clearButton.addEventListener("click", () => {
  expressionInput.value = "";
  setOutputText("");
});
