function goToPage(pageNumber) {
  document.querySelectorAll(".page").forEach(p => p.classList.remove("active"));
  document.getElementById("page" + pageNumber).classList.add("active");
}

// ❌ NO button logic
function noClick() {
  document.getElementById("noMessage").innerHTML =
    "<h3>No option is not allowed 😤💖</h3><button onclick='startLove()'>YESSSSS ❤️</button>";
}

// 💖 Start music + go to message
function startLove() {
  goToPage(1);

  let music = document.getElementById("bg-music");
  music.play();
}