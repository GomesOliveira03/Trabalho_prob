const form = document.getElementById("prediction-form");
const result = document.getElementById("result");
const submit = form.querySelector('button[type="submit"]');

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    const data = Object.fromEntries(
        Array.from(new FormData(form), ([field, value]) => [field, Number(value)])
    );

    submit.disabled = true;
    result.classList.remove("hidden");
    result.textContent = "Calculando a previsão…";

    try {
        const response = await fetch("/predict", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data),
        });
        const prediction = await response.json();
        if (response.ok) {
            const label = document.createElement("p");
            label.className = "result-label";
            label.textContent = prediction.label;

            const probability = document.createElement("p");
            probability.className = "result-probability";
            probability.textContent = `Probabilidade estimada: ${(prediction.probability * 100).toFixed(1).replace(".", ",")}%`;
            result.replaceChildren(label, probability);
        } else {
            result.textContent = prediction.error;
        }
    } catch {
        result.textContent = "Não foi possível obter a previsão. Tente novamente.";
    } finally {
        submit.disabled = false;
    }
});
