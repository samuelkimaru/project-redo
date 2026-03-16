async function detectDisease() {
    const imageInput = document.getElementById('imageInput');
    const formData = new FormData();
    formData.append('image', imageInput.files[0]);

    const response = await fetch('/detect', {
        method: 'POST',
        body: formData,
    });
    const result = await response.json();
    document.getElementById('result').innerText = `Disease Detected: ${result.disease}`;
}

async function predictYield() {
    const farmData = document.getElementById('farmData').value.split(',').map(Number);
    
    const response = await fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(farmData),
    });
    const result = await response.json();
    document.getElementById('result').innerText = `Predicted Yield: ${result.predicted_yield}`;
}