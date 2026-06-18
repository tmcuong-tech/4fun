// Toggle password visibility
function togglePassword() {
    const passwordInput = document.querySelector('input[name="password"]');
    const toggleBtn = document.querySelector('.toggle-password');
    
    if (passwordInput.type === 'password') {
        passwordInput.type = 'text';
        toggleBtn.textContent = '🙈';
    } else {
        passwordInput.type = 'password';
        toggleBtn.textContent = '👁️';
    }
}

// Form validation
document.querySelector('.login-form').addEventListener('submit', function(e) {
    const email = this.querySelector('input[name="email"]');
    const password = this.querySelector('input[name="password"]');
    
    if (!email.value.trim() || !password.value.trim()) {
        e.preventDefault();
        alert('Vui lòng nhập đầy đủ thông tin!');
        return false;
    }
});

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Press Escape to clear form
    if (e.key === 'Escape') {
        const inputs = document.querySelectorAll('input');
        inputs.forEach(input => {
            if (input.type !== 'submit') {
                input.value = '';
            }
        });
    }
});

// Auto-focus on page load
document.addEventListener('DOMContentLoaded', function() {
    document.querySelector('input[name="email"]').focus();
});

// Console warning
console.warn('⚠️  Đây là trang đăng nhập giả mạo dành cho mục đích giáo dục!');
console.warn('⚠️  Không nhập thông tin thật vào trang này!');