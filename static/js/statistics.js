function calculateBMI() {
    const weight = parseFloat(document.getElementById('weightInput').value);
    const height = parseFloat(document.getElementById('heightInput').value);
    
    if (!weight || !height || weight <= 0 || height <= 0) {
        alert('Por favor ingresa valores válidos');
        return;
    }
    const heightInMeters = height / 100;
    const bmi = weight / (heightInMeters * heightInMeters);
    const bmiRounded = bmi.toFixed(1);
    let category = '';
    let description = '';
    let categoryColor = '';
    
    if (bmi < 18.5) {
        category = 'Peso Bajo';
        description = 'Tu IMC indica que estás por debajo del peso recomendado.';
        categoryColor = '#ffc107';
    } else if (bmi >= 18.5 && bmi < 25) {
        category = 'Peso Normal';
        description = 'Tu IMC está dentro del rango saludable.';
        categoryColor = '#28a745';
    } else if (bmi >= 25 && bmi < 30) {
        category = 'Sobrepeso';
        description = 'Tu IMC indica sobrepeso. Considera consultar con un profesional.';
        categoryColor = '#fd7e14';
    } else {
        category = 'Obesidad';
        description = 'Tu IMC indica obesidad. Se recomienda consultar con un profesional.';
        categoryColor = '#dc3545';
    }
    
    // Display results
    document.getElementById('bmiValue').textContent = bmiRounded;
    document.getElementById('bmiValue').style.color = categoryColor;
    document.getElementById('bmiCategory').textContent = category;
    document.getElementById('bmiCategory').style.color = categoryColor;
    document.getElementById('bmiDescription').textContent = description;
    document.getElementById('bmiResult').classList.add('show');
}

// Reset modal when closed
document.getElementById('bmiModal').addEventListener('hidden.bs.modal', function () {
    document.getElementById('weightInput').value = '';
    document.getElementById('heightInput').value = '';
    document.getElementById('bmiResult').classList.remove('show');
});