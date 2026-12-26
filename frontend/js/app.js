const form = document.getElementById('request-form');
const message = document.getElementById('form-message');
form.addEventListener('submit', (event) => {
  event.preventDefault();
  message.textContent = 'ثبت درخواست در نسخه فعلی فعال نیست. لطفاً فعلاً اطلاعات حساس ارسال نکنید.';
});
