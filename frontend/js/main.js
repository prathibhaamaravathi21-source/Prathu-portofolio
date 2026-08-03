document.addEventListener('DOMContentLoaded', () => {
    // Contact Form handling
    const contactForm = document.getElementById('contact-form');
    if (contactForm) {
        const submitBtn = contactForm.querySelector('.btn-submit');
        const alertSuccess = document.getElementById('alert-success');
        const alertError = document.getElementById('alert-error');

        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();

            // Hide alert messages
            alertSuccess.style.display = 'none';
            alertError.style.display = 'none';

            // Get form values
            const name = document.getElementById('name').value.trim();
            const email = document.getElementById('email').value.trim();
            const subject = document.getElementById('subject').value.trim();
            const message = document.getElementById('message').value.trim();

            // Simple validation validation
            if (!name || !email || !subject || !message) {
                showError('All fields are required.');
                return;
            }

            if (!validateEmail(email)) {
                showError('Please enter a valid email address.');
                return;
            }

            // Disable submit button and inputs during loading
            setFormState(true);

            try {
                const response = await fetch('/api/contact', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ name, email, subject, message })
                });

                const data = await response.json();

                if (response.ok) {
                    // Success submission
                    alertSuccess.textContent = data.success || 'Thank you! Your message has been received.';
                    alertSuccess.style.display = 'block';
                    contactForm.reset();
                } else {
                    // Server validation error
                    showError(data.error || 'An error occurred. Please try again.');
                }
            } catch (err) {
                console.error('Submission error:', err);
                showError('Could not connect to the server. Please try again later.');
            } finally {
                setFormState(false);
            }
        });

        function showError(msg) {
            alertError.textContent = msg;
            alertError.style.display = 'block';
        }

        function validateEmail(email) {
            const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            return re.test(email);
        }

        function setFormState(disabled) {
            submitBtn.disabled = disabled;
            if (disabled) {
                submitBtn.textContent = 'Sending Message...';
            } else {
                submitBtn.textContent = 'Send Message';
            }
            const inputs = contactForm.querySelectorAll('.form-control');
            inputs.forEach(input => input.disabled = disabled);
        }
    }
});
