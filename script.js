
document.addEventListener("DOMContentLoaded", () => {
  const loginForm = document.getElementById("loginForm");
  const registerForm = document.getElementById("registerForm");
  const toggleLink = document.getElementById("toggleLink");
  const formTitle = document.getElementById("formTitle");
  const toggleText = document.getElementById("toggleText");

  const feedback = document.getElementById("feedback");
  const feedbackMsg = document.getElementById("feedbackMsg");

  let isLogin = true;

  // váltás login <-> regisztráció
  toggleLink.addEventListener("click", (e) => {
    e.preventDefault();
    isLogin = !isLogin;

    if (isLogin) {
      loginForm.classList.remove("hidden");
      registerForm.classList.add("hidden");
      formTitle.textContent = "Bejelentkezés";
      toggleText.innerHTML = `Nincs fiókod? <a href="#" id="toggleLink">Regisztrálj itt</a>`;
    } else {
      loginForm.classList.add("hidden");
      registerForm.classList.remove("hidden");
      formTitle.textContent = "Regisztráció";
      toggleText.innerHTML = `Van már fiókod? <a href="#" id="toggleLink">Jelentkezz be</a>`;
    }
  });

  // pipa + üzenet
  function showFeedback(message, redirect = null) {
    loginForm.classList.add("hidden");
    registerForm.classList.add("hidden");
    feedback.classList.remove("hidden");
    feedbackMsg.textContent = message;

    if (redirect) {
      setTimeout(() => {
        window.location.href = redirect;
      }, 1500);
    }
  }

  // login
  loginForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = document.getElementById("loginEmail").value;
    const password = document.getElementById("loginPassword").value;

    const res = await fetch("/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });

    const data = await res.json();
    if (data.success) {
      showFeedback("Sikeres bejelentkezés!", "/dashboard.html");
    } else {
      alert("Hiba: " + data.error);
    }
  });

  // regisztráció
  registerForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const username = document.getElementById("regUsername").value;
    const email = document.getElementById("regEmail").value;
    const password = document.getElementById("regPassword").value;

    const res = await fetch("/register", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ username, email, password }),
    });

    const data = await res.json();
    if (data.success) {
      showFeedback("Sikeres regisztráció!", "/dashboard.html");
    } else {
      alert("Hiba: " + data.error);
    }
  });
});
