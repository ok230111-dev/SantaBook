

const arrow = document.getElementById('arrow');
const textContent = document.getElementById('text-content');

arrow.addEventListener('click', function() {
    textContent.classList.toggle('hidden');
    arrow.classList.toggle('arrow-rotated');
});

document.addEventListener('DOMContentLoaded', function() {
    const button1 = document.getElementById('requestButton1');
    const responseText = document.getElementById('responseText');

    button1.addEventListener('click', function(e) {
        e.preventDefault();

        const nameField = document.getElementById('name');
        const textField = document.getElementById('text');
        const emailField = document.getElementById('email');

        const name = nameField.value.trim();
        const text = textField.value.trim();
        const email = emailField.value.trim();

        if (name.length <= 5) {
            nameField.classList.add('input-error');
            responseText.textContent = "Ім'я має бути більше 5 літер!";
            responseText.classList.add('response-error');
            return;
        } else { nameField.classList.remove('input-error'); }

        if (text.length <= 10) {
            textField.classList.add('input-error');
            responseText.textContent = "Лист має містити більше 10 літер!";
            responseText.classList.add('response-error');
            return;
        } else { textField.classList.remove('input-error'); }

        if (!email) {
            emailField.classList.add('input-error');
            responseText.textContent = "Email має бути заповненим!";
            responseText.classList.add('response-error');
            return;
        } else { emailField.classList.remove('input-error'); }

        const formData = new FormData();
        formData.append('name', name);
        formData.append('text', text);
        formData.append('email', email);

        fetch("/upload", {
            method: 'POST',
            body: formData
        })
        .then(response => {
            if (response.ok) {
                window.location.href = '/thanks';
            } else {
                responseText.textContent = 'Помилка відправки листа!';
            }
        })
        .catch(error => {
            console.error('Помилка:', error);
            responseText.textContent = 'Помилка відправки листа!';
        });
    });
});
