
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Merry Christmas Sharon ❤️</title>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  min-height: 100vh;
  background: linear-gradient(145deg, #310509, #790d19, #210306);
  color: white;
  font-family: Georgia, serif;
  display: flex;
  justify-content: center;
  align-items: center;
  overflow-x: hidden;
  text-align: center;
}

.snow {
  position: fixed;
  top: -10px;
  color: white;
  animation: fall linear infinite;
  pointer-events: none;
}

@keyframes fall {
  to {
    transform: translateY(110vh);
  }
}

.card {
  width: 90%;
  max-width: 430px;
  padding: 35px 25px;
  border: 1px solid #d9b45b;
  border-radius: 20px;
  background: rgba(30, 0, 0, 0.65);
  box-shadow: 0 0 35px rgba(218, 165, 32, 0.2);
  z-index: 2;
}

.tree {
  font-size: 65px;
  margin-bottom: 15px;
}

h1 {
  color: #f5d47c;
  font-size: 34px;
  margin-bottom: 12px;
}

.name {
  font-size: 27px;
  color: #fff0bd;
  margin-bottom: 20px;
  font-style: italic;
}

p {
  font-size: 17px;
  line-height: 1.8;
  color: #f5e5df;
}

button {
  margin-top: 25px;
  padding: 14px 25px;
  border: none;
  border-radius: 30px;
  background: linear-gradient(90deg, #c69a38, #ffe4a0);
  color: #40050a;
  font-size: 16px;
  font-weight: bold;
  cursor: pointer;
}

button:hover {
  transform: scale(1.05);
}

#surprise {
  display: none;
  margin-top: 25px;
  color: #ffe3a0;
  line-height: 1.8;
  font-size: 18px;
}

.footer {
  margin-top: 25px;
  color: #d7b87b;
  font-size: 12px;
}
</style>
</head>

<body>

<div class="card">

  <div class="tree">🎄</div>

  <h1>Merry Christmas</h1>

  <div class="name">Sharon ❤️</div>

  <p>
    May this beautiful Christmas bring you
    endless happiness, peace, love and
    countless reasons to smile.
  </p>

  <button onclick="openSurprise()">
    Open Your Christmas Surprise
  </button>

  <div id="surprise">
    <p>
      To my special Sharon,

      You deserve all the beautiful things
      life has to offer.

      Thank you for being someone worth
      appreciating. May your days always
      be filled with happiness and your
      heart with peace.

      Merry Christmas once again.

      With love ❤️
    </p>
  </div>

  <div class="footer">
    MADE WITH LOVE • CHRISTMAS 2026
  </div>

</div>

<script>
function openSurprise() {
  document.getElementById("surprise").style.display = "block";
}

// Falling snow
for (let i = 0; i < 45; i++) {
  let snow = document.createElement("div");

  snow.className = "snow";
  snow.innerHTML = "❄";
  snow.style.left = Math.random() * 100 + "vw";
  snow.style.animationDuration =
    (Math.random() * 5 + 4) + "s";
  snow.style.animationDelay =
    Math.random() * 5 + "s";
  snow.style.fontSize =
    (Math.random() * 12 + 8) + "px";

  document.body.appendChild(snow);
}
</script>

</body>
</html>
