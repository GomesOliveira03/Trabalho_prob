
const form = document.getElementById("prediction-form");
const result = document.getElementById("result");

form.addEventListener("submit", function(event) {
    event.preventDefault();

    const idade = document.getElementById("age").value;
    const imc = document.getElementById("bmi").value;

    result.classList.remove("hidden");

    result.innerHTML = `
        <h3>✅ Formulário enviado!</h3>
        <p>Idade informada: ${idade}</p>
        <p>IMC informado: ${imc}</p>
        <p>Interface em desenvolvimento.</p>
        <p>Em breve, o modelo Machine Learning realizará a previsão.</p>
    `;
});
