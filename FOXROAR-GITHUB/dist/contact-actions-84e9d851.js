// The email is always visible; copy support is optional and never sends a message.
(() => {
  const email = document.getElementById('studio-email-address');
  const button = document.getElementById('copy-studio-email');
  const feedback = document.getElementById('studio-contact-feedback');
  if (!email || !button || !feedback) return;
  button.hidden = false;
  button.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(email.textContent.trim());
      feedback.textContent = 'Email address copied.';
    } catch {
      feedback.textContent = 'Copy the email address shown above into your email app.';
    }
  });
})();
