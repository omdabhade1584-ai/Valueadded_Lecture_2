async function calculate(operation) {
    const num1Raw = document.getElementById("num1").value;
    const num2Raw = document.getElementById("num2").value;
    const resultEl = document.getElementById("result");

    if (num1Raw === "" || num2Raw === "") {
        resultEl.innerText = "Please enter both numbers";
        return;
    }

    const num1 = Number(num1Raw);
    const num2 = Number(num2Raw);

    if (Number.isNaN(num1) || Number.isNaN(num2)) {
        resultEl.innerText = "Please enter valid numbers";
        return;
    }

    try {
        const response = await fetch(`http://127.0.0.1:8000/${operation}`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ num1, num2 })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Request failed");
        }

        resultEl.innerText = "Result: " + data.result;
    } catch (error) {
        resultEl.innerText = "Error: " + error.message;
    }
}