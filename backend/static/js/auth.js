const API = "/api/auth";

// REGISTER
async function register() {
  try {
    const username = document.getElementById("username").value.trim();
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;

    const res = await fetch(`${API}/register`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, email, password })
    });

    const data = await res.json();

    const errorMsg = document.getElementById("error-msg");

    if (res.ok) {
      errorMsg.style.color = "green";
      errorMsg.innerText = data.message || "Registered successfully!";
      
      // redirect after 1.5 sec
      setTimeout(() => {
        window.location.href = "/";
      }, 1500);

    } else {
      errorMsg.style.color = "red";
      errorMsg.innerText = data.error || "Registration failed!";
    }

  } catch (err) {
    console.error(err);
    document.getElementById("error-msg").innerText = "Server error!";
  }
}

// LOGIN
async function login() {
  try {
    const email = document.getElementById("email").value.trim();
    const password = document.getElementById("password").value;
    const errorBox = document.getElementById("login-error");

    errorBox.innerText = "";

    // FRONTEND VALIDATION
    if (!email || !password) {
      errorBox.innerText = "Please enter email and password";
      return;
    }

    const res = await fetch(`${API}/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password })
    });

    const data = await res.json();

    if (res.ok && data.token) {
      localStorage.setItem("token", data.token);
      localStorage.setItem("username", data.username);

      window.location.href = "/dashboard";

    } else {
      // 🔥 Show backend error properly
      errorBox.innerText = data.error || "Invalid email or password";
    }

  } catch (err) {
    console.error(err);
    document.getElementById("login-error").innerText = "Server error!";
  }
}

// TOGGLE PASSWORD
function togglePassword(id) {
  const input = document.getElementById(id);
  input.type = input.type === "password" ? "text" : "password";
}

// VALIDATION BEFORE REGISTER
function validateRegister() {
  const username = document.getElementById("username").value.trim();
  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value;
  const confirmPassword = document.getElementById("confirmPassword").value;
  const errorMsg = document.getElementById("error-msg");

  errorMsg.style.color = "red";

  if (!username || !email || !password || !confirmPassword) {
    errorMsg.innerText = "All fields are required!";
    return;
  }

  if (!email.includes("@")) {
    errorMsg.innerText = "Enter a valid email!";
    return;
  }

  if (password.length < 6) {
    errorMsg.innerText = "Password must be at least 6 characters!";
    return;
  }

  if (password !== confirmPassword) {
    errorMsg.innerText = "Passwords do not match!";
    return;
  }

  // success → call register
  register();
}

const passwordInput = document.getElementById("password");

if (passwordInput) {
  passwordInput.addEventListener("input", () => {
    const val = passwordInput.value;
    const strengthText = document.getElementById("password-strength");

    let strength = "Weak";
    let color = "red";

    if (val.length >= 6 && /[A-Z]/.test(val) && /[0-9]/.test(val)) {
      strength = "Medium";
      color = "orange";
    }

    if (val.length >= 8 && /[A-Z]/.test(val) && /[0-9]/.test(val) && /[@$!%*?&]/.test(val)) {
      strength = "Strong";
      color = "green";
    }

    strengthText.innerText = `Strength: ${strength}`;
    strengthText.style.color = color;
  });
}

async function sendResetOTP() {
  const email = document.getElementById("email").value;

  const res = await fetch(`${API}/forgot-password`, {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({ email })
  });

  const data = await res.json();
  document.getElementById("msg").innerText = data.message;
}

async function resetPassword() {
  const email = document.getElementById("email").value;
  const otp = document.getElementById("otp").value;
  const newPassword = document.getElementById("newPassword").value;

  const msg = document.getElementById("msg");

  try {
    const res = await fetch(`${API}/reset-password`, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ email, otp, newPassword })
    });

    const data = await res.json();

    if (res.ok) {
      msg.style.color = "green";
      msg.innerText = data.message || "Password reset successful!";

        window.location.href = "/";

    } else {
      msg.style.color = "red";
      msg.innerText = data.message || "Failed to reset password";
    }

  } catch (err) {
    console.error(err);
    msg.style.color = "red";
    msg.innerText = "Server error!";
  }
}

